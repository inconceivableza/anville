# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../LICENSE.md

import hashlib
import secrets
from typing import NamedTuple

from django.conf import settings
from django.db import models, transaction
from django.db.models import F, Func, Value
from django.db.models.functions import Lower
from django.utils import timezone

from access.consent import paused_participants
from engine.document.blocks import with_current_names
from engine.document.contacts import EMAIL_MAX_LENGTH
from engine.document.gates import (
    coach_answer_key,
    comparison_viewed_key,
    comparison_visit_key,
    links_issued_key,
    observers_answered,
    observers_counts,
    opened_key,
)
from engine.document.observers import counts, minimum_observers


class CollectionFrozen(Exception):
    """✨ An observer assessment sent while the participant's answer collection is frozen (ticket 55)."""


class StoredDocumentField(models.JSONField):
    """✨ A pathway version's document, read with any renamed block type under its new name (`with_current_names`,
    ticket 75). Only what is read changes: the stored row keeps the names it was loaded with."""

    def from_db_value(self, value, expression, connection):
        document = super().from_db_value(value, expression, connection)
        return with_current_names(document) if isinstance(document, dict) else document


class PathwayVersion(models.Model):
    """✨ An immutable snapshot of a pathway document. The database refuses any update to a stored row."""

    document = StoredDocumentField()
    content_hash = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pathway version {self.pk} ({self.content_hash[:12]})"


class Publication(models.Model):
    """✨ A record that a pathway version became the published one. The latest publication is current.

    Publishing is appended rather than flagged, because a pathway version can never be updated.
    """

    version = models.ForeignKey(PathwayVersion, on_delete=models.PROTECT, related_name="publications")
    published_at = models.DateTimeField(auto_now_add=True)

    @classmethod
    def current_version(cls):
        latest = cls.objects.select_related("version").order_by("-pk").first()
        return latest.version if latest else None


class Response(models.Model):
    """✨ A participant's answers to one pathway version, keyed by block identifier.

    A participant stays on the version their response was started against, even after a later one is
    published. Whether a response is test or seed data is decided here on the server, never by a client.
    """

    participant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="responses")
    version = models.ForeignKey(PathwayVersion, on_delete=models.PROTECT, related_name="responses")
    answers = models.JSONField(default=dict)
    # ✨ When the participant said each section was finished. Completing is their own act, so it is recorded
    # rather than derived: an answer changed afterwards does not quietly undo it.
    completed_sections = models.JSONField(default=dict)
    # ✨ When each answer an author marked `fixed_once_complete` became fixed. Recorded, like completion, so that
    # reopening the section afterwards does not quietly make it changeable again.
    fixed_answers = models.JSONField(default=dict)
    # ✨ When the participant moved past each page of a section with "Continue →", keyed "<section>/<page>". Recorded
    # rather than worked out from the answers, since a page that needs nothing (the coach page) would otherwise hold
    # nobody back.
    pages_moved_past = models.JSONField(default=dict)
    # ✨ When the participant first visited each sort's comparison with their observers, keyed by the sort's block, in
    # either state. Recorded, since a visit leaves no answer behind, and Section 1's gate waits on it (ticket 16c).
    comparisons_visited = models.JSONField(default=dict)
    # ✨ When the participant first viewed each sort's comparison, keyed by the sort's block: visited it with at least the
    # minimum number of observer assessments in (ticket 67a). Kept once withdrawals leave fewer, as a fixed answer is.
    comparisons_viewed = models.JSONField(default=dict)
    # ✨ When answer collection froze: the participant confirmed "Compare with how others see you →" with at least the
    # minimum number of observer assessments in (ticket 55). Empty while it is open, and again once withdrawals leave
    # fewer than the minimum.
    collection_frozen_at = models.DateTimeField(null=True, blank=True)
    # ✨ When each section with opening conditions first opened, keyed by section (ADR 0019). Recorded, as a hub side
    # card's completion is, so a section once open stays open whatever later happens to its conditions, such as the
    # coach's link revoked. Empty on a response from before opening conditions, whose sections carry none.
    sections_opened = models.JSONField(default=dict)
    # ✨ Whether the ratings a section ends in may be analysed, by section: {section: {"shared": bool, "at": when}}
    # (ticket 144). Set by which of the two presses finished the section; "Save my answers" is the participant's
    # consent, and anything else, or nothing, is not. Stopped from "Your consent", which sets every one to false.
    ratings_shared = models.JSONField(default=dict)
    # ✨ That the participant's coach withdrew their acceptance (ADR 0024), and nothing about that coach: they are
    # deleted as they withdraw. Kept so the participant is told, until they choose a coach again.
    coach_withdrew = models.BooleanField(default=False)
    # ✨ How many observers withdrew what they sent, and nothing about which (29 Oct): the participant never sees who
    # answered, so is told only a count, which says why fewer answers are in.
    observers_withdrew = models.PositiveIntegerField(default=0)
    is_test_data = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["participant", "version"], name="one_response_per_participant_per_version"),
        ]

    @classmethod
    def in_progress(cls, participant):
        return cls.objects.select_related("version").filter(participant=participant).order_by("-pk").first()

    def save_answer(self, block_id, value):
        """✨ Store one block's answer in a single UPDATE that merges it into the stored answers.

        The rest of the response is never re-serialised, so a save from a stale copy of this object
        cannot undo an answer saved to another block since. Nor can it change an answer fixed since: the
        same UPDATE skips a fixed answer, so a save that raced a completion writes nothing. Returns whether
        the answer was stored.
        """
        stored = (
            Response.objects.filter(pk=self.pk)
            .exclude(fixed_answers__has_key=block_id)
            .update(
                answers=_MergeJson(F("answers"), Value({block_id: value}, output_field=models.JSONField())),
                updated_at=timezone.now(),
            )
        )
        return stored == 1

    def submit_sort(self, block_id, sort, scores):
        """✨ Store a sort and the result scored from it together, or neither.

        A second sort for the same block raises IntegrityError from the database and changes nothing: to
        sort again, the participant retakes it (`clear_sort`) first.
        """
        with transaction.atomic():
            Result.objects.create(response=self, block_id=block_id, scores=scores)
            self.save_answer(block_id, sort)

    def share_ratings(self, section_id, shared):
        """✨ Record whether the ratings `section_id` ends in may be analysed, and when that was said, in one UPDATE."""
        said = {section_id: {"shared": bool(shared), "at": timezone.now().isoformat()}}
        Response.objects.filter(pk=self.pk).update(
            ratings_shared=_MergeJson(F("ratings_shared"), Value(said, output_field=models.JSONField()))
        )

    def stop_sharing_ratings(self):
        """✨ Take back the consent to analysis for every section's ratings (ticket 144), keeping when."""
        stopped = {section: {"shared": False, "at": timezone.now().isoformat()} for section in self.ratings_shared}
        Response.objects.filter(pk=self.pk).update(ratings_shared=stopped)

    @property
    def shares_any_ratings(self):
        return any(said.get("shared") for said in self.ratings_shared.values())

    def complete_section(self, section_id, fixed_block_ids=()):
        """✨ Record that the participant completed a section, and fix the answers to `fixed_block_ids`, in one UPDATE.

        The caller has already re-checked the section's gate. Completing twice is harmless: the second
        time replaces the completion timestamp and nothing else. An answer fixed before keeps the time it
        was first fixed, since the stored entries are kept over the new ones.
        """
        now = timezone.now()
        stamp = now.isoformat()
        Response.objects.filter(pk=self.pk).update(
            completed_sections=_MergeJson(
                F("completed_sections"), Value({section_id: stamp}, output_field=models.JSONField())
            ),
            fixed_answers=_MergeJson(
                Value({block_id: stamp for block_id in fixed_block_ids}, output_field=models.JSONField()), F("fixed_answers")
            ),
            updated_at=now,
        )

    def move_past_page(self, section_id, page):
        """✨ Record that the participant moved past one page of a section, in one UPDATE that merges it in.

        The caller has already re-checked that the page may be moved past. Pages already moved past are kept, so a tab left
        open on an earlier page never takes back the pages gone through since.
        """
        now = timezone.now()
        moved_past = Value({f"{section_id}/{page}": now.isoformat()}, output_field=models.JSONField())
        Response.objects.filter(pk=self.pk).update(
            pages_moved_past=_MergeJson(F("pages_moved_past"), moved_past),
            updated_at=now,
        )

    def visit_comparison(self, block_id, viewed=False):
        """✨ Record that the participant visited a sort's comparison, and if `viewed`, with the minimum in, that they
        viewed it, each in one UPDATE that merges it in. The first of each keeps its time, as a fixed answer does, and a
        later one writes nothing."""
        now = timezone.now()
        self._stamp_once("comparisons_visited", block_id, now)
        if viewed:
            self._stamp_once("comparisons_viewed", block_id, now)

    def look_at_comparison(self, block_id):
        """✨ The look at a sort's comparison, as its press records it once nothing is left to ask (ticket 55, ticket
        106): with at least the minimum number of observer assessments that count in, answer collection frozen, counted
        again under the freeze's lock, since a withdrawal may have left fewer meanwhile; then the visit, and the view
        when the minimum is in (`visit_comparison`). The participant's press and the hub's demo shortcut (ticket 113)
        both look through here."""
        viewed = ObserverResponse.counted(self) >= minimum_observers(self.version.document)
        if self.collection_frozen_at is None and viewed:
            viewed = self.freeze_collection()
        self.visit_comparison(block_id, viewed=viewed)

    def open_section(self, section_id):
        """✨ Record that a section with opening conditions has opened, in one UPDATE that merges it in. The first time
        is kept, and a later one writes nothing."""
        self._stamp_once("sections_opened", section_id, timezone.now())

    def _stamp_once(self, field, key, now):
        """✨ Stamp `key` with `now` in the JSON `field`, in one UPDATE that merges it in, unless it is there already:
        the first time is kept, and a later one writes nothing."""
        stamp = Value({key: now.isoformat()}, output_field=models.JSONField())
        Response.objects.filter(pk=self.pk).exclude(**{f"{field}__has_key": key}).update(
            **{field: _MergeJson(stamp, F(field))},
            updated_at=now,
        )

    def freeze_collection(self):
        """✨ Freeze answer collection, if at least the minimum number of observer assessments that count
        (`ObserverResponse.counted`) are in, counted under a lock on this response, which a send takes too, so no send
        lands between the count and the freeze. Freezing again keeps the first time. Returns whether collection is
        frozen."""
        minimum = minimum_observers(self.version.document)
        with transaction.atomic():
            locked = Response.objects.select_for_update().get(pk=self.pk)
            if locked.collection_frozen_at is None and ObserverResponse.counted(self) >= minimum:
                locked.collection_frozen_at = timezone.now()
                locked.save(update_fields=["collection_frozen_at"])
        self.collection_frozen_at = locked.collection_frozen_at
        return self.collection_frozen_at is not None

    def unfreeze_below_minimum(self):
        """✨ Open answer collection again if fewer than the minimum number of observer assessments that count are in,
        as after a withdrawal (ticket 55). Counted under the same lock as freezing."""
        minimum = minimum_observers(self.version.document)
        with transaction.atomic():
            Response.objects.select_for_update().filter(pk=self.pk).first()
            if ObserverResponse.counted(self) < minimum:
                Response.objects.filter(pk=self.pk).update(collection_frozen_at=None)

    def clear_sort(self, block_id):
        """✨ The retake (29 Oct): take back the participant's sort for `block_id` and all
        worked out from it, so they can sort again from the start. Its answer and result go, and the tie-break's answers
        and re-weighted result with it. What observers sent goes too, and collection opens again, so the people they
        invited, whose links keep working, can send afresh and are reminded as before they sent (ADR 0016); nobody
        withdrew, so the count of withdrawals starts again too. Declines go with them (ticket 120), so those people are
        asked again. The coach no longer sees the results until the participant chooses to show them again (ADR 0011).

        The sections they finished stay finished, and the visit to the comparison and the view of it stay, so nothing
        already opened locks again (ADR 0019). The coach's link and every other answer stay. Done together or not at
        all."""
        with transaction.atomic():
            Result.objects.filter(response=self, block_id=block_id).delete()
            ObserverResponse.objects.filter(response=self).delete()
            self.contacts.filter(role=Contact.Role.CONTACT).update(sent_at=None)
            Response.objects.filter(pk=self.pk).update(
                answers=_WithoutKey(F("answers"), Value(block_id)),
                fixed_answers=_WithoutKey(F("fixed_answers"), Value(block_id)),
                collection_frozen_at=None,
                observers_withdrew=0,
                updated_at=timezone.now(),
            )
            Invitation.objects.filter(contact__response=self, contact__role=Contact.Role.COACH).update(
                results_shared_at=None
            )

    def moved_past_by_section(self):
        """✨ The pages moved past, as {section identifier: set of page numbers}, as the hub reads them."""
        moved_past = {}
        for key in self.pages_moved_past:
            section_id, _, page = key.rpartition("/")
            moved_past.setdefault(section_id, set()).add(int(page))
        return moved_past

    def reopen_section(self, section_id):
        """✨ Take back the participant's own act of completing a section, leaving every answer as it is.

        Only this section's record goes: what they completed before or after it is theirs, and reopening
        one section never discards another. Reopening one that was never complete does nothing.
        """
        Response.objects.filter(pk=self.pk).update(
            completed_sections=_WithoutKey(F("completed_sections"), Value(section_id)),
            updated_at=timezone.now(),
        )


    def replace_contacts(self, block_id, contacts, role):
        """✨ Keep exactly these people for one block, in order, in place of whoever it held before, and return them
        as kept, in that order.

        A person carrying the `id` of one this block already holds is that contact, edited in place, so their
        observer's link keeps working; any other id (someone else's, or one since deleted) is taken as a new
        person. Done together or not at all, so a list is never kept half-replaced. Someone taken off the list is
        deleted, not merely hidden: they are another person's details, kept only while the participant wants them,
        and their link goes with them. Keeping a coach ends the telling that the last one withdrew (ADR 0024).
        """
        coach_chosen = {"coach_withdrew": False} if role == Contact.Role.COACH and contacts else {}
        with transaction.atomic():
            held = {str(contact.pk): contact for contact in self.contacts.filter(block_id=block_id)}
            # ✨ Out of the way of the positions about to be taken, which one_contact_per_row keeps one to a row.
            # Postgres checks that row by row as it updates, so the rows move past every position now held too.
            out_of_the_way = max([len(contacts), *(contact.position + 1 for contact in held.values())])
            kept = [held.pop(str(person.get("id") or ""), None) for person in contacts]
            Contact.objects.filter(pk__in=[contact.pk for contact in held.values()]).delete()
            self.contacts.filter(block_id=block_id).update(position=F("position") + out_of_the_way)
            for position, (person, contact) in enumerate(zip(contacts, kept)):
                if contact is None:
                    contact = Contact(response=self, block_id=block_id, role=role)
                contact.position, contact.name, contact.email = position, person["name"], person["email"]
                contact.save()
                kept[position] = contact
            Response.objects.filter(pk=self.pk).update(updated_at=timezone.now(), **coach_chosen)
        return kept

    def add_contact(self, block_id, person, lifetime, most):
        """✨ Add one person to the end of a block's list, with their observer's link lasting `lifetime`, together or
        not at all, so nobody is ever listed without having had a link (ticket 51a). Returns the contact and the link's
        token, shown once; None if the list already holds `most`. Nobody else on the list is touched. The response's
        row is locked first, so two people added at once take the next two places rather than the same one."""
        with transaction.atomic():
            Response.objects.select_for_update().filter(pk=self.pk).first()
            held = self.contacts.filter(block_id=block_id)
            if held.count() >= most:
                return None
            last = held.aggregate(last=models.Max("position"))["last"]
            contact = Contact.objects.create(
                response=self,
                block_id=block_id,
                role=Contact.Role.CONTACT,
                position=0 if last is None else last + 1,
                name=person["name"],
                email=person["email"],
            )
            token = Invitation.issue(contact, lifetime)
        Response.objects.filter(pk=self.pk).update(updated_at=timezone.now())
        return contact, token

    def answers_with_contacts_and_visits(self):
        """✨ The stored answers, with each block's contacts read in as its answer, as the gate and progress read it.
        Each contact carries its id, which a contact list's rows send back so a save can tell them apart. Each visit to
        a sort's comparison is read in too, under a key no block can have, for a `comparison_visited` clause, and so is
        each view of one, for a block waiting on the comparison (ticket 68), how many of each block's people have a
        working link, for a `links_issued` clause, the coach's answer on their current link, expired or not, for a
        `coach_accepted` clause, whether the minimum number of observers have answered, for an `observers_answered`
        clause (ticket 106), and when each section with opening conditions first opened, for the hub."""
        kept, links, coach_answers = {}, {}, {}
        now = timezone.now()
        for contact in self.contacts.select_related("invitation").order_by("block_id", "position"):
            person = {"name": contact.name, "email": contact.email, "id": contact.pk}
            kept.setdefault(contact.block_id, []).append(person)
            if contact.live_invitation(now) is not None:
                key = links_issued_key(contact.block_id)
                links[key] = links.get(key, 0) + 1
            invitation = getattr(contact, "invitation", None)
            if contact.role == Contact.Role.COACH and invitation is not None:
                # ✨ Expired or not, as the coach card shows it; a revoked link has no record, and a reissued one
                # starts unanswered (ADR 0019).
                coach_answers[coach_answer_key(contact.block_id)] = invitation.coach_answer
        visits = {comparison_visit_key(block_id): at for block_id, at in self.comparisons_visited.items()}
        viewed = {comparison_viewed_key(block_id): at for block_id, at in self.comparisons_viewed.items()}
        opened = {opened_key(section_id): at for section_id, at in self.sections_opened.items()}
        counted = ObserverResponse.counted(self)
        answered = {
            **observers_answered(self.version.document, counted),
            # ✨ And how many, for the hub's next step once every row has an answer (ticket 131).
            **observers_counts(self.version.document, counted),
        }
        return {**self.answers, **kept, **visits, **viewed, **links, **coach_answers, **answered, **opened}


class Contact(models.Model):
    """✨ Someone the participant named: a coach, or a person who knows them well. Kept apart from the answers,
    since these are other people's details, and later each becomes an invitation (ticket 13)."""

    class Role(models.TextChoices):
        COACH = "coach"
        CONTACT = "contact"

    response = models.ForeignKey(Response, on_delete=models.CASCADE, related_name="contacts")
    block_id = models.CharField(max_length=64)
    role = models.CharField(max_length=16, choices=Role.choices)
    position = models.PositiveSmallIntegerField()
    name = models.CharField(max_length=150)
    email = models.EmailField(max_length=254, blank=True)  # ✨ a coach's is optional (ticket 51b); an observer's never is
    # ✨ When this person first sent an observer assessment, and when they asked for no more reminders (ADR 0016). Kept
    # here, not on the invitation, so both survive a reissue; nothing clears either, a withdrawal or an edit included,
    # and both go with the contact. The participant never sees them.
    sent_at = models.DateTimeField(null=True, blank=True)
    reminders_stopped_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["response", "block_id", "position"], name="one_contact_per_row"),
        ]

    def live_invitation(self, now=None):
        """✨ This contact's invitation while its link still works, or None: never issued, revoked (which deletes it) or
        expired."""
        try:
            invitation = self.invitation
        except Invitation.DoesNotExist:
            return None
        return invitation if invitation.works(now) else None


class Invitation(models.Model):
    """✨ The one live link a contact has to act as an observer (ADR 0005).

    The link's token is 32 random bytes, and only its hash is kept, so the link itself exists only in the page that
    issued it. Revoking deletes the record, so a revoked link is refused exactly as one that never existed.
    Reissuing replaces the record, which stops the previous link and whatever was claimed through it. Taking the
    contact off the list deletes it too.

    The participant holds a copy of the link, so the observer claims it on first use: claiming exchanges it for a
    secret of 32 random bytes of its own, again kept only as a hash, and the participant's copy is used up. The claimed
    secret lasts as long as the link would have.

    A coach's link is of the same kind, but asks them to accept or decline the coach's commitments instead (ticket 13c).
    It is never claimed: the participant holding a copy could claim it as easily as use it. Only the answer is kept, on
    the link, so revoking or reissuing asks again. Each kind of link works only at its own address. Once the coach has
    accepted, the participant's consent for them to see the results and comparison is kept on the link too (ticket 27).
    The acceptance is the coach's consent, which they can withdraw while the link works: that deletes the coach, name,
    link, answer and sharing, leaving on the participant's response only that their coach withdrew (ADR 0024).

    While the participant's consent is withdrawn, every link they gave out is refused as a dead one is, and works again,
    as it was, once they agree again (ticket 45). Nothing about the link changes meanwhile, its expiry included.
    """

    class CoachAnswer(models.TextChoices):
        ACCEPTED = "accepted"
        DECLINED = "declined"

    contact = models.OneToOneField(Contact, on_delete=models.CASCADE, related_name="invitation")
    token_hash = models.CharField(max_length=64, unique=True)
    secret_hash = models.CharField(max_length=64, unique=True, null=True, blank=True)
    issued_at = models.DateTimeField()
    expires_at = models.DateTimeField()
    claimed_at = models.DateTimeField(null=True, blank=True)
    # ✨ A coach's answer, never which commitments were ticked: one affirms the coach's faith (spec, Coach). Nor when
    # they answered, which nothing needs.
    coach_answer = models.CharField(max_length=16, choices=CoachAnswer.choices, null=True, blank=True)
    # ✨ When the participant ticked "Give my coach access to my results and this comparison" (ticket 27), while it stands. Kept on the link,
    # as the answer is, so revoking or reissuing it, or choosing another coach, takes the consent with it (ADR 0011).
    results_shared_at = models.DateTimeField(null=True, blank=True)
    # ✨ The week of this link's own clock, counted from when it was issued, that its observer was last reminded for; 0
    # before any reminder (ticket 43a). A reissue makes a new record, so the clock starts again.
    reminded_week = models.PositiveSmallIntegerField(default=0)
    # ✨ When the observer last had their own link emailed to them, at their asking (ticket 135), so a press repeated
    # at once sends nothing more.
    own_link_emailed_at = models.DateTimeField(null=True, blank=True)

    def works(self, now=None):
        """✨ Whether this link still works: it has not expired. A revoked link has no record to ask."""
        return self.expires_at > (now or timezone.now())

    @classmethod
    def issue(cls, contact, lifetime):
        """✨ Give the contact a new link, lasting `lifetime`, in place of any they had. Returns the token, once.

        A new record, not the old one with a new hash, so nothing bound to the old one (a claim, and later the answers
        written through it) is reachable through the new link.
        """
        token = secrets.token_urlsafe(32)
        now = timezone.now()
        with transaction.atomic():
            cls.objects.filter(contact=contact).delete()
            cls.objects.create(contact=contact, token_hash=_hash_of(token), issued_at=now, expires_at=now + lifetime)
        return token

    @classmethod
    def live(cls, token, role=Contact.Role.CONTACT):
        """✨ The invitation a token belongs to, claimed or not, or None if it is wrong, expired, revoked or a link for
        someone in another role (an observer's link is no coach's, and the reverse), or while the participant's consent
        is withdrawn. None says which."""
        return (
            cls._while_consent_stands()
            .select_related("contact__response__participant", "contact__response__version")
            .filter(token_hash=_hash_of(token), expires_at__gt=timezone.now(), contact__role=role)
            .first()
        )

    @classmethod
    def _while_consent_stands(cls):
        """✨ Every link but those of a participant whose consent is withdrawn."""
        return cls.objects.exclude(contact__response__participant__in=paused_participants())

    @classmethod
    def claim(cls, token):
        """✨ Exchange an unclaimed, live observer's token for the observer's own secret, returned once; None if the
        token is dead, already claimed or a coach's, or the participant's consent is withdrawn. One UPDATE, so of two
        claims at once exactly one wins."""
        secret = secrets.token_urlsafe(32)
        now = timezone.now()
        claimed = cls._while_consent_stands().filter(
            token_hash=_hash_of(token), expires_at__gt=now, claimed_at__isnull=True, contact__role=Contact.Role.CONTACT
        ).update(secret_hash=_hash_of(secret), claimed_at=now)
        return secret if claimed else None

    @classmethod
    def answerable(cls, pk):
        """✨ The observer's link with this id while a reminder's button may give them a fresh one (ticket 43b), or
        None, saying nothing of why: the link is dead or a coach's, its person has sent, answer collection is frozen or
        the participant's consent is withdrawn. A stop to reminders does not matter."""
        return (
            cls._answerable(pk)
            .select_related("contact__response__participant", "contact__response__version")
            .first()
        )

    @classmethod
    def claim_afresh(cls, pk):
        """✨ Give the observer of an `answerable` link a fresh link of their own, already claimed, and return its
        secret, once; None if it is not answerable now. The same record with new hashes, not a reissue (ADR 0016), so
        its expiry and reminders' week are kept, while the participant's copy and any earlier claim stop working. One
        UPDATE, as a claim is."""
        secret = secrets.token_urlsafe(32)
        unseen = secrets.token_urlsafe(32)  # ✨ the participant's copy's replacement, which nobody is ever shown
        refreshed = cls._answerable(pk).update(
            token_hash=_hash_of(unseen), secret_hash=_hash_of(secret), claimed_at=timezone.now()
        )
        return secret if refreshed else None

    @classmethod
    def _answerable(cls, pk):
        return cls._while_consent_stands().filter(
            pk=pk,
            expires_at__gt=timezone.now(),
            contact__role=Contact.Role.CONTACT,
            contact__sent_at__isnull=True,
            contact__response__collection_frozen_at__isnull=True,
        )

    @classmethod
    def answer_as_coach(cls, token, answer):
        """✨ Keep a coach's answer, given through their live link, and nothing else; False if the link is dead or has
        been answered already, or the participant's consent is withdrawn. One UPDATE, so of two answers at once exactly
        one is kept."""
        answered = cls._while_consent_stands().filter(
            token_hash=_hash_of(token),
            expires_at__gt=timezone.now(),
            contact__role=Contact.Role.COACH,
            coach_answer__isnull=True,
        ).update(coach_answer=answer)
        return answered == 1

    @classmethod
    def withdrawable_by_coach(cls, token):
        """✨ The coach's link a token belongs to while its acceptance can be withdrawn (ADR 0024): accepted, and the
        link still working; otherwise None, saying nothing of why. Also while the participant's consent is withdrawn,
        since closing a link never stops its coach taking back their consent, as it never stops an observer."""
        return (
            cls._withdrawable_by_coach(token)
            .filter(expires_at__gt=timezone.now())
            .select_related("contact__response__participant", "contact__response__version")
            .first()
        )

    @classmethod
    def expired_acceptance(cls, token):
        """✨ The coach's link a token belongs to once it has expired, if it accepted, or None: the acceptance can still
        be withdrawn through it, as easily as it was given (GDPR Article 7(3), 29 Oct)."""
        return cls._withdrawable_by_coach(token).filter(expires_at__lte=timezone.now()).first()

    @classmethod
    def withdraw_as_coach(cls, token):
        """✨ Delete the coach whose link this is, name, link and acceptance, with the participant's consent to share
        with them that rests on it, and mark the participant's response with only that their coach withdrew (ADR 0024):
        anything kept of the coach would still say they once accepted, which implies their faith (ADR 0010). Together or
        not at all, the link's row locked first, so of two withdrawals at once exactly one is made; False if the link
        never accepted. Expired or not, since an expired link still withdraws (`expired_acceptance`)."""
        with transaction.atomic():
            invitation = cls._withdrawable_by_coach(token).select_for_update().first()
            if invitation is None:
                return False
            response_id = invitation.contact.response_id
            Contact.objects.filter(pk=invitation.contact_id).delete()
            Response.objects.filter(pk=response_id).update(coach_withdrew=True, updated_at=timezone.now())
        return True

    @classmethod
    def _withdrawable_by_coach(cls, token):
        return cls.objects.filter(
            token_hash=_hash_of(token),
            contact__role=Contact.Role.COACH,
            coach_answer=cls.CoachAnswer.ACCEPTED,
        )

    @classmethod
    def accepted_coach_of(cls, response):
        """✨ The live link through which the participant's coach accepted, or None."""
        return cls._accepted_by_coach(response).first()

    @classmethod
    def share_results_with_coach(cls, response):
        """✨ Keep the participant's consent for their coach to see their results and comparison, on the live link
        through which the coach accepted; False if there is none. One UPDATE, so a link revoked meanwhile takes none."""
        return cls._accepted_by_coach(response).update(results_shared_at=timezone.now()) == 1

    @classmethod
    def withdraw_results_from_coach(cls, participant):
        """✨ Take back the participant's consent for their coach to see their results, on whatever link and response
        of theirs it was given."""
        cls.objects.filter(contact__response__participant=participant, contact__role=Contact.Role.COACH).update(
            results_shared_at=None
        )

    @classmethod
    def _accepted_by_coach(cls, response):
        return cls.objects.filter(
            contact__response=response,
            contact__role=Contact.Role.COACH,
            coach_answer=cls.CoachAnswer.ACCEPTED,
            expires_at__gt=timezone.now(),
        )

    @classmethod
    def claimed_by(cls, secret, *, for_withdrawal=False):
        """✨ The live invitation an observer's secret claimed, with its contact, or None, saying nothing of why: also
        while the participant's consent is withdrawn, unless it is `for_withdrawal`, since closing a link never stops an
        observer taking back what they sent (spec, Participants, access and consent)."""
        if not secret:
            return None
        return (
            (cls.objects if for_withdrawal else cls._while_consent_stands())
            .select_related("contact__response__participant", "contact__response__version")
            .filter(secret_hash=_hash_of(secret), expires_at__gt=timezone.now())
            .first()
        )

    @classmethod
    def expired_claim(cls, secret):
        """✨ The observer's link an own secret claimed once it has expired, if they sent answers through it, or None:
        what they sent can still be withdrawn through it, as easily as it was given (GDPR Article 7(3), 29 Oct). With
        nothing sent there is nothing of theirs to withdraw, so it is refused as any dead link is; and so it is after a
        decline, which kept nothing about the participant and is never offered withdrawal (ticket 120; code review of
        23 Nov)."""
        if not secret:
            return None
        expired = cls.objects.filter(
            secret_hash=_hash_of(secret), expires_at__lte=timezone.now(), contact__role=Contact.Role.CONTACT
        ).first()
        return expired if expired is not None and ObserverResponse.answered_with(secret) else None


def _hash_of(token):
    # ✨ A plain SHA-256 is enough: 32 random bytes cannot be guessed, so a slow password hash would add nothing.
    return hashlib.sha256(token.encode()).hexdigest()


class Result(models.Model):
    """✨ The scores computed from one sort answer, kept against its response and so its pathway version.

    Computed once, when the sort is submitted, and never recomputed: a later version with different scoring
    leaves it alone. The scores carry the name of the method that produced them.
    """

    response = models.ForeignKey(Response, on_delete=models.CASCADE, related_name="results")
    block_id = models.CharField(max_length=64)
    scores = models.JSONField()
    # ✨ The participant's answers to the tie-break's pairs (ticket 30b), in the order asked, each
    # `{"framework", "constructs": [a, b], "round", "chosen"}`, `chosen` None where neither was chosen, and then
    # `"both": true` where the answer was "Both are right" (ticket 108). An answer without it was "Neither is more true
    # of me", as every one stored before ticket 108 was, the skip being the only such answer then. Kept beside the
    # scores, which they never change.
    tie_break_answers = models.JSONField(default=list)
    # ✨ The scores re-weighted by those answers (ticket 30c), by their own named method, once every pair is answered or
    # skipped; None until then, and for anyone with no tie-break. Kept beside the scores, never in their place.
    reweighted = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["response", "block_id"], name="one_result_per_sort_per_response"),
        ]

    def answer_pair(self, place, pair, chosen, both=False):
        """✨ Store the answer to the tie-break's pair at `place` in the plan, `chosen` one of its constructs or None to
        skip, or None and `both` for "Both are right" (ticket 108). Only the next unanswered pair takes one, checked
        under a lock, so a form sent twice or from a stale tab stores nothing. Returns whether it was stored."""
        with transaction.atomic():
            locked = Result.objects.select_for_update().get(pk=self.pk)
            if len(locked.tie_break_answers) != place:
                return False
            answer = {key: pair[key] for key in ("framework", "constructs", "round")}
            given = {"chosen": chosen, **({"both": True} if both else {})}
            locked.tie_break_answers = [*locked.tie_break_answers, {**answer, **given}]
            locked.save(update_fields=["tie_break_answers"])
        self.tie_break_answers = locked.tie_break_answers
        return True

    def keep_reweighted(self, reweighted):
        """✨ Store the re-weighted result beside the scores (ticket 30c). Worked out from the stored scores and answers
        alone, so storing it twice stores the same."""
        self.reweighted = reweighted
        self.save(update_fields=["reweighted"])

    @property
    def shown(self):
        """✨ The result the participant's results page and comparison show: the re-weighted one once there is one,
        otherwise the sort's as scored."""
        return self.reweighted or self.scores


class ObserverAssessments(NamedTuple):
    """✨ The observer assessments of one participant, as the observer average reads them, and whether every one is test
    data (the comparison then says it is illustrative)."""

    assessments: list
    all_test_data: bool


class ObserverResponse(models.Model):
    """✨ One observer's answers about a participant: an observer assessment and written answers (ADR 0005).

    Kept apart from who the observer is: nothing here points at a contact or an invitation, so identity and answers
    can each go without the other, and answers outlive the link (ADR 0007). What ties them to the observer is
    `sent_by`, a hash of the secret they claimed, made so it never equals the invitation's own hash of it (ADR 0009).
    Only someone holding the secret can find them again. Whether it is test or seed data is decided here on the server,
    never by a client.
    """

    response = models.ForeignKey(Response, on_delete=models.CASCADE, related_name="observer_responses")
    assessment = models.JSONField(null=True, blank=True)
    written_answers = models.JSONField(default=dict)
    submitted_at = models.DateTimeField(null=True, blank=True)
    # ✨ When the observer declined, by sending a sort with every card in "Haven't seen this" (ticket 120): then this
    # is all that is kept of what they sent, with no assessment, and it is never submitted, so it counts toward nothing.
    declined_at = models.DateTimeField(null=True, blank=True)
    # ✨ How the observer knows the participant, by the id of a choice the document offers, or empty if they chose none.
    # Stored only: nothing reads it to slice or filter results (ticket 15b).
    relationship = models.CharField(max_length=64, null=True, blank=True)
    # ✨ Empty for seeded observers, who claimed nothing. Unique, so each claim sends one observer response.
    sent_by = models.CharField(max_length=64, unique=True, null=True, blank=True)
    is_test_data = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            # ✨ A submitted response without an assessment would count towards the minimum and have nothing to score.
            models.CheckConstraint(
                condition=models.Q(submitted_at__isnull=True) | models.Q(assessment__isnull=False),
                name="a_submitted_observer_response_holds_an_assessment",
            ),
            # ✨ A decline keeps only that the observer declined (ticket 120).
            models.CheckConstraint(
                condition=models.Q(declined_at__isnull=True)
                | models.Q(assessment__isnull=True, submitted_at__isnull=True, relationship__isnull=True),
                name="a_declined_observer_response_holds_nothing_else",
            ),
        ]

    @classmethod
    def send(cls, response, secret, assessment, is_test_data=False, relationship=None):
        """✨ Store the observer assessment sent with a claimed secret, about the participant whose response it is, with
        the relationship the observer chose, if any. It counts at once. A second from the same secret raises
        IntegrityError from the database and changes nothing. `is_test_data` is set only by a seeding command, never
        from a request.

        An assessment with no card seen, every one in "Haven't seen this" (`counts`), is the observer declining (ticket
        120): only that is kept, as `declined_at`, and neither the assessment nor the relationship, which say nothing
        of the participant. Either way the observer has answered, and is never reminded again.

        The claimed link's row is locked first, as a withdrawal's ending of the claim locks it, so a send and a
        withdrawal at once take turns: a send that finds the claim ended meanwhile stores nothing and returns None, and
        one that went first is deleted by the withdrawal.

        Under the same lock, the participant's response is locked too, as freezing locks it, and a send while answer
        collection is frozen raises CollectionFrozen and stores nothing (ticket 55)."""
        with transaction.atomic():
            claimed = (
                Invitation.objects.select_for_update()
                .filter(secret_hash=_hash_of(secret), expires_at__gt=timezone.now())
                .first()
            )
            if claimed is None:
                return None
            open_to_answers = (
                Response.objects.select_for_update().filter(pk=response.pk, collection_frozen_at__isnull=True).first()
            )
            if open_to_answers is None:
                raise CollectionFrozen
            now = timezone.now()
            seen = counts(assessment)
            sent = cls.objects.create(
                response=response,
                assessment=assessment if seen else None,
                relationship=relationship if seen else None,
                submitted_at=now if seen else None,
                declined_at=None if seen else now,
                sent_by=_sent_by(secret),
                is_test_data=is_test_data,
            )
            # ✨ The person is marked as having sent, so they are never reminded again (ADR 0016).
            Contact.objects.filter(pk=claimed.contact_id, sent_at__isnull=True).update(sent_at=now)
            return sent

    @classmethod
    def sent_with(cls, secret):
        """✨ Whether an observer assessment has been sent with this secret, a decline included."""
        return cls.objects.filter(sent_by=_sent_by(secret)).exists()

    @classmethod
    def answered_with(cls, secret):
        """✨ Whether an observer assessment has been sent with this secret that is not a decline (ticket 120): answers
        about the participant, which can be withdrawn."""
        return cls.objects.filter(sent_by=_sent_by(secret), declined_at__isnull=True).exists()

    @classmethod
    def declined_with(cls, secret):
        """✨ Whether what was sent with this secret was a decline (ticket 120)."""
        return cls.objects.filter(sent_by=_sent_by(secret), declined_at__isnull=False).exists()

    @classmethod
    def withdraw(cls, secret):
        """✨ Delete whatever the observer sent with their claimed secret, found by its hash alone, and end the claim, so
        their own link stops working and asks nothing again; False, changing nothing, if the secret claims no link.
        Expired or not, since an expired link still withdraws (`Invitation.expired_claim`, 29 Oct).

        The participant's copy of the link stays used up, as it was, so nothing they can see changes. Ending the claim
        and deleting happen together or not at all. Withdrawing works while answer collection is frozen too, and if it
        leaves fewer than the minimum, collection opens again (ticket 55). A decline is never offered withdrawal, as a
        coach's is not, but reached anyway it goes as answers do, without counting as answers withdrawn (ticket 120).
        """
        if not secret:
            return False
        with transaction.atomic():
            claimed = (
                Invitation.objects.select_for_update(of=("self",))
                .select_related("contact__response__version")
                .filter(secret_hash=_hash_of(secret))
                .first()
            )
            if claimed is None:
                return False
            Invitation.objects.filter(pk=claimed.pk).update(secret_hash=None)
            sent = cls.objects.filter(sent_by=_sent_by(secret))
            answered = sent.filter(declined_at__isnull=True).exists()
            sent.delete()
            if answered:
                Response.objects.filter(pk=claimed.contact.response_id).update(
                    observers_withdrew=F("observers_withdrew") + 1
                )
            claimed.contact.response.unfreeze_below_minimum()
        return True

    @classmethod
    def assessments_for(cls, response):
        """✨ The submitted observer assessments of one participant's response that count, and whether every one is
        test data. This is the one read of them: the comparison averages these, and the minimum, wherever it is
        checked, counts these (`counted`).

        Drafts never count, and neither does an assessment with no card in a scored bucket (`counts`), which has nothing
        to add (sprint-3d-r1-fix-1). Nothing else of an observer travels with their assessment: not their written
        answers, and not which record it came from. With no observers there is nothing to call illustrative, so that is
        False.
        """
        submitted = cls.objects.filter(response=response, submitted_at__isnull=False).order_by("pk")
        rows = [row for row in submitted.values_list("assessment", "is_test_data") if counts(row[0])]
        return ObserverAssessments(
            assessments=[assessment for assessment, _ in rows],
            all_test_data=bool(rows) and all(is_test_data for _, is_test_data in rows),
        )

    @classmethod
    def counted(cls, response):
        """✨ How many observer assessments of a participant's response count toward the minimum, as
        `assessments_for` reads them."""
        return len(cls.assessments_for(response).assessments)

    @classmethod
    def declined(cls, response):
        """✨ How many observers declined to answer about a participant's response (ticket 120): replies, but no
        assessments, said to the participant only as a count, as withdrawals are."""
        return cls.objects.filter(response=response, declined_at__isnull=False).count()

    @classmethod
    def sent_count(cls, response):
        """✨ How many observer assessments of a participant's response have been sent, counting toward the minimum or
        not. A retake deletes these and the declines (`declined`), which are no assessment and so are not among them."""
        return cls.objects.filter(response=response, submitted_at__isnull=False).count()


def _sent_by(secret):
    # ✨ Prefixed, so it never equals `Invitation.secret_hash`: the database alone cannot join answers to a contact.
    return _hash_of(f"observer-response:{secret}")


class SealedLetter(models.Model):
    """✨ That a participant's letter to their future self is sealed until a date they picked (ticket 104), when it was
    first opened on or after it, and when the email saying it is ready went. The letter itself stays among the answers,
    as written and not encrypted: sealed means only that the app holds it back until then.

    Kept apart from completion, as a fixed answer is, so marking the section not complete leaves it sealed with the same
    date and the same email; finishing again keeps the first."""

    response = models.ForeignKey(Response, on_delete=models.CASCADE, related_name="sealed_letters")
    block_id = models.CharField(max_length=64)
    sealed_at = models.DateTimeField()
    opens_on = models.DateField()
    opened_at = models.DateTimeField(null=True, blank=True)
    ready_email_sent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["response", "block_id"], name="one_seal_per_letter"),
        ]

    @classmethod
    def seal(cls, response, block_id, opens_on):
        """✨ Seal the letter until `opens_on`, unless it is sealed already, when the first seal stands."""
        cls.objects.get_or_create(
            response=response, block_id=block_id, defaults={"sealed_at": timezone.now(), "opens_on": opens_on}
        )

    def is_open(self, today=None):
        return (today or timezone.localdate()) >= self.opens_on

    def open(self):
        """✨ Record the first time the letter is opened on or after its date, in one UPDATE; a later one writes
        nothing."""
        SealedLetter.objects.filter(pk=self.pk, opened_at__isnull=True).update(opened_at=timezone.now())


CHURCH_WEBSITE_MAX_LENGTH = 200


class SignUp(models.Model):
    """✨ An email address left under "Stay in touch" on the homepage (ticket 74, ADR 0023): one list for the
    newsletter, contact and the churches' waitlist, kept here for the operator to export from the admin, and nothing
    sent from the app. Kept with when it was first left and the version of the form's wording it was left under, and
    since ticket 111 with what it asked for (`SignUpChoice`, ADR 0027). Belongs to no account. One row per address,
    whatever its case, so a repeat address adds only the choices it had not made. Since 1 Dec, joining the waitlist
    also asks what best describes the person in their church (`role`); blank for anyone not asked. Since ticket 129 it
    also offers, and never requires, the church's website and its size by Sunday attendance; blank where not given."""

    class Role(models.TextChoices):
        # ✨ In the form's order and words, which the admin and its export use too.
        MEMBER = "member", "A member"
        LEADER = "leader", "A group or ministry leader"
        SENIOR = "senior", "A senior leader"

    email = models.EmailField(max_length=EMAIL_MAX_LENGTH)
    signed_up_at = models.DateTimeField(default=timezone.now)
    wording_version = models.PositiveSmallIntegerField()
    class Size(models.TextChoices):
        # ✨ Bands of Sunday attendance (the developer, 18 Dec), in the form's order and words.
        UNDER_50 = "under50", "Fewer than 50"
        FROM_50 = "50to99", "50 to 99"
        FROM_100 = "100to249", "100 to 249"
        FROM_250 = "250to499", "250 to 499"
        FROM_500 = "500plus", "500 or more"

    role = models.CharField(max_length=6, choices=Role.choices, blank=True, default="")
    # ✨ As typed, trimmed: it is for a person to read and follow, so nothing checks that it is an address.
    church_website = models.CharField(max_length=CHURCH_WEBSITE_MAX_LENGTH, blank=True, default="")
    church_size = models.CharField(max_length=8, choices=Size.choices, blank=True, default="")

    class Meta:
        ordering = ["-signed_up_at"]
        constraints = [models.UniqueConstraint(Lower("email"), name="one_sign_up_per_address")]

    def __str__(self):
        return self.email

    def choices_made(self):
        """✨ Each choice this sign-up has made, by its value. Empty for one left before there were choices (wording
        version 1), which agreed only to that version's one sentence."""
        return {made.choice: made for made in self.choices.all()}


class SignUpChoice(models.Model):
    """✨ One thing a sign-up asked for under "Stay in touch" (ticket 111, ADR 0027): their church on the waitlist,
    news by email, or to be contacted. Kept with when it was ticked and the version of the form's wording it was ticked
    under, so a choice added by a later press keeps its own. The form only ever adds one; the operator deleting the
    sign-up in the admin takes its choices with it."""

    class Choice(models.TextChoices):
        # ✨ In the form's order, which the admin's list and export keep.
        WAITLIST = "waitlist", "Church on the waitlist"
        NEWS = "news", "News by email"
        CONTACT = "contact", "To be contacted"

    sign_up = models.ForeignKey(SignUp, on_delete=models.CASCADE, related_name="choices")
    choice = models.CharField(max_length=8, choices=Choice.choices)
    chosen_at = models.DateTimeField(default=timezone.now)
    wording_version = models.PositiveSmallIntegerField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=["sign_up", "choice"], name="one_of_each_choice_per_sign_up")]

    def __str__(self):
        return self.get_choice_display()


class _MergeJson(Func):
    """✨ PostgreSQL's jsonb `||`: the right-hand object's keys replace the left's, and every other key is kept."""

    arg_joiner = " || "
    template = "%(expressions)s"
    output_field = models.JSONField()


class _WithoutKey(Func):
    """✨ PostgreSQL's jsonb `-`: one key removed in a single UPDATE, every other key left as it was."""

    arg_joiner = " - "
    template = "%(expressions)s"
    output_field = models.JSONField()
