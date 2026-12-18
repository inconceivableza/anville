# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../LICENSE.md

from functools import wraps

from django.contrib.sessions.models import Session
from django.db import transaction
from django.http import HttpResponse
from django.shortcuts import redirect
from django.urls import reverse
from django.utils import timezone

from access.models import Account, Consent

# ✨ The version of what a participant agrees to: the text in templates/access/consent_text.html, on the consent page,
# and the privacy notice, which says the same and which the entry page's tick agrees to (ADR 0021's note of 1 Dec).
# Raise it whenever a change to either alters what is agreed to (not for a typo), change the other to match, and
# everyone is asked again before they continue. Version 3 leaves out group admins while no organisation is set up
# (ADR 0021). Version 4 says that withdrawing deletes everything, the account included, and that pausing is a separate
# choice which keeps it (ticket 140, ADR 0028).
CONSENT_TEXT_VERSION = 4


def current_text_version():
    """✨ Read when asked rather than imported, so a raised version reaches every caller at once."""
    return CONSENT_TEXT_VERSION


def current_consents():
    """✨ Every consent to the current text whose pathway is not paused, whoever gave it."""
    return Consent.objects.filter(text_version=current_text_version(), paused_at__isnull=True)


def current_consent(participant):
    """✨ The participant's consent to the current text, or None if they have not given it."""
    return current_consents().filter(participant=participant).order_by("-given_at").first()


def latest_consent(participant):
    """✨ The participant's most recent consent, whatever has happened to it since, or None if they never gave one."""
    return Consent.objects.filter(participant=participant).order_by("-given_at").first()


def paused_participants():
    """✨ The participants whose pathway is paused: they paused and have not resumed since, as ids to filter by. A
    consent merely out of date, to a text that has since changed, is not paused (ticket 45). Until ticket 140 this was
    what withdrawing did; withdrawing now deletes the account, so nobody withdrawn is left to list (ADR 0028)."""
    standing = Consent.objects.filter(paused_at__isnull=True).values("participant")
    return Consent.objects.filter(paused_at__isnull=False).exclude(participant__in=standing).values("participant")


def text_changed(request):
    """✨ Whether a press agreed to a version of the text other than the current one, as when it changed while the page
    was open: consent is to the text that was read, so it is read again."""
    return request.method == "POST" and request.POST.get("version") != str(current_text_version())


@transaction.atomic
def pass_entry_page(participant, display_name):
    """✨ What passing the entry page keeps (ADR 0021), all at once: the first name given there, when "I am 18 or over"
    was ticked, and consent to the current text, as the consent page records it."""
    now = timezone.now()
    Account.objects.update_or_create(
        participant=participant, defaults={"display_name": display_name, "adult_confirmed_at": now}
    )
    Consent.objects.create(participant=participant, text_version=current_text_version(), given_at=now)


def pause(participant):
    """✨ Pause the participant's pathway (ticket 140, ADR 0028): every consent still standing is marked paused, so
    the pathway waits, the coach's and observers' links are closed and nothing is emailed, and everything stored is
    kept. It ends only when the participant resumes, by agreeing again on the consent page; nothing ends it for
    them."""
    Consent.objects.filter(participant=participant, paused_at__isnull=True).update(paused_at=timezone.now())


@transaction.atomic
def withdraw(participant):
    """✨ Withdraw the participant's consent, which deletes their account and everything kept because of it, at once
    (ticket 140, ADR 0028; the legal advice of 18 Dec: consent is the only basis for holding what people have written,
    so once it is withdrawn it is not kept).

    Deleting the account takes with it, by the database's own cascade, everything that hangs from it: the name and when
    18 or over was ticked, every consent, the responses with their answers and results, the sealed letters, the people
    asked to rate them with their addresses, links and what they sent, the coach with their link and answer, group
    memberships and permissions, and what sign-in keeps (email addresses, a Google account). The same person on another
    participant's list is another row, and stays. The "Stay in touch" list belongs to no account, and stays. Then
    every session signed in as them goes, wherever it was opened, as each could hold something they typed (ADR 0020).
    """
    key = str(participant.pk)
    participant.delete()
    for session in Session.objects.iterator():
        if session.get_decoded().get("_auth_user_id") == key:
            session.delete()


def has_passed_entry_page(participant):
    """✨ Whether the participant has passed the entry page, saying they are 18 or over and consenting (ADR 0021). An
    account made before it ticked 18 or over at sign-up, where the time was not kept, and then consented on the
    consent page, so any consent on record, even one withdrawn or out of date, counts as having passed it."""
    account = getattr(participant, "account", None)
    if account is not None and account.adult_confirmed_at is not None:
        return True
    return Consent.objects.filter(participant=participant).exists()


def where_consent_is_asked(participant):
    """✨ The name of the page that asks for the participant's consent: the entry page until they have passed it, and
    after that the consent page, which asks again after a withdrawal or a change to the text."""
    return "consent" if has_passed_entry_page(participant) else "entry_page"


def consent_required(view):
    """✨ Nothing of the pathway is shown or stored until the participant has consented to the current text.

    Goes beneath `login_required`, which decides who the participant is. htmx is told to go to the page that asks
    rather than swap it into the middle of a section, in the way a sort is sent on to its results.
    """

    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if current_consent(request.user) is not None:
            return view(request, *args, **kwargs)
        asked = where_consent_is_asked(request.user)
        if request.headers.get("HX-Request") == "true":
            return HttpResponse(headers={"HX-Redirect": reverse(asked)})
        return redirect(asked)

    return wrapped
