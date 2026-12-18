# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../LICENSE.md

"""✨ The homepage's "Stay in touch" form (ticket 74, ADR 0023): what a press of its button stores and what the form
shows after it. Since ticket 111 (ADR 0027) it asks what the visitor wants: their church on the waitlist, news by
email, or to be contacted, at least one. Since 1 Dec, the waitlist also asks what best describes the visitor, and since
ticket 129 offers to take their church's website and its size, neither required."""

from typing import NamedTuple

from django.db import transaction
from django.db.models import Value
from django.db.models.functions import Lower

from engine.document.contacts import is_email_address
from engine.models import CHURCH_WEBSITE_MAX_LENGTH, SignUp, SignUpChoice

# ✨ The version of the form's wording, in templates/engine/stay_in_touch.html, kept with each sign-up and each choice.
# Raise it whenever a change alters what a visitor signs up to (not for a typo). Version 1 was the one sentence with no
# choices (ticket 74); version 2 asks for at least one of the three (ticket 111); version 3 also asks anyone joining the
# waitlist what best describes them (1 Dec); version 4 offers them the church's website and size too (ticket 129).
WORDING_VERSION = 4

# ✨ The field no person sees or fills: a bot that fills every field is turned away by it.
TRAP = "website"  # ✨ so the church's own website is sent as `church_website`, never under this name

# ✨ The query a link to the form names a choice by, to open it with the focus on that one's box, unticked (ticket 139):
# "Join the waitlist" and "Contact us" (ticket 111; the address since sprint-3d-r1-fix-4), with or without JavaScript.
OPENS_WITH = "stay"

NO_ADDRESS = "Add your email address."
NOT_AN_ADDRESS = "Check your email address."
NO_CHOICE = "Tick what you’d like."
NO_ROLE = "Choose what best describes you."


class StayInTouch(NamedTuple):
    """✨ What the form shows: the thanks in its place, for what was ticked, or the form again with each refusal, what
    was typed, ticked and chosen. `focus_email` is for a form a link opened with a choice, whose address takes the
    focus; a plain visit leaves it where it was, and so does a refusal, beside the button that was pressed."""

    subscribed: bool = False
    address_refusal: str = ""
    choice_refusal: str = ""
    role_refusal: str = ""
    typed: str = ""
    chosen: tuple = ()
    role: str = ""
    church_website: str = ""
    church_size: str = ""
    focus_email: bool = False
    # ✨ The choice a link opened the form for, whose box takes the focus unticked (ticket 139), or "".
    focus_choice: str = ""

    @property
    def refused(self):
        return bool(self.address_refusal or self.choice_refusal or self.role_refusal)

    @property
    def roles(self):
        """✨ Each role the form offers, as (value, label)."""
        return SignUp.Role.choices

    @property
    def sizes(self):
        """✨ Each size the form offers, as (value, label)."""
        return SignUp.Size.choices

    @property
    def website_max_length(self):
        return CHURCH_WEBSITE_MAX_LENGTH


def _chosen(values):
    """✨ The choices among `values` that are one of the three, in the form's order; anything else is dropped."""
    return tuple(choice for choice in SignUpChoice.Choice.values if choice in values)


def _role(posted, chosen):
    """✨ The role sent with the waitlist, or "" if it is none of those offered. Without the waitlist it was not asked
    for, so one left picked under an unticked box is dropped."""
    role = posted.get("role")
    return role if SignUpChoice.Choice.WAITLIST in chosen and role in SignUp.Role.values else ""


def _church(posted, chosen):
    """✨ The church's website, trimmed and no longer than is kept, and its size, "" if none of those offered, as sent
    with the waitlist. Neither is required. Without the waitlist neither was asked for, so both are dropped."""
    if SignUpChoice.Choice.WAITLIST not in chosen:
        return "", ""
    website = (posted.get("church_website") or "").strip()[:CHURCH_WEBSITE_MAX_LENGTH]
    size = posted.get("church_size")
    return website, size if size in SignUp.Size.values else ""


def opened_with(query):
    """✨ The form as a link opens it: nothing ticked and nothing refused, with the focus on the box of the choice the
    link names, for the visitor to tick themselves. A link ticked it for them until ticket 139 (the developer, 18
    Dec): each choice is a consent, and a box that arrives ticked is not one. A visit that names none, or none of the
    three, is a plain one."""
    named = _chosen(query.getlist(OPENS_WITH))
    return StayInTouch(focus_choice=named[0] if named else "")


def subscribe(posted):
    """✨ Keep the address a press sent, with each choice ticked, the time and the wording's version. A repeat
    address, in any case, adds the choices it had not made, each with its own time and version, and never loses one;
    it is thanked as a new one is, so the form tells nobody who has signed up. So is a press that filled the trap,
    which stores nothing at all. The role is kept with the waitlist: a repeat address gives one where none was kept and
    never replaces one, and so for the church's website and size, which are never required. An empty or impossible
    address, a press with none of the three ticked, or the waitlist with no role, is refused, storing nothing, and
    each refusal says what is missing."""
    chosen = _chosen(posted.getlist("choice"))
    if posted.get(TRAP):
        return StayInTouch(subscribed=True, chosen=chosen)
    email = (posted.get("email") or "").strip()
    role = _role(posted, chosen)
    website, size = _church(posted, chosen)
    refused = StayInTouch(
        address_refusal=NO_ADDRESS if not email else "" if is_email_address(email) else NOT_AN_ADDRESS,
        choice_refusal="" if chosen else NO_CHOICE,
        role_refusal=NO_ROLE if SignUpChoice.Choice.WAITLIST in chosen and not role else "",
        typed=email,
        chosen=chosen,
        role=role,
        church_website=website,
        church_size=size,
    )
    if refused.refused:
        return refused
    with transaction.atomic():
        # ✨ ON CONFLICT DO NOTHING: an address kept already, perhaps by a press sent at the same moment, stays as it
        # was left; and so does a choice it made already, with its first time and version.
        SignUp.objects.bulk_create([SignUp(email=email, wording_version=WORDING_VERSION)], ignore_conflicts=True)
        sign_up = SignUp.objects.alias(address=Lower("email")).get(address=Lower(Value(email)))
        SignUpChoice.objects.bulk_create(
            [SignUpChoice(sign_up=sign_up, choice=choice, wording_version=WORDING_VERSION) for choice in chosen],
            ignore_conflicts=True,
        )
        # ✨ Each only where none was kept, in an UPDATE of its own, so a press at the same moment can't replace one.
        for field, given in (("role", role), ("church_website", website), ("church_size", size)):
            if given:
                SignUp.objects.filter(pk=sign_up.pk, **{field: ""}).update(**{field: given})
    return StayInTouch(subscribed=True, chosen=chosen)
