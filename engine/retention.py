# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../LICENSE.md

"""✨ How long a participant's data is kept (ticket 145, ADR 0030; the developer, 18 Dec): for 12 months after they
finish, then removed, unless they choose to keep it, and they are told by email beforehand.

Finishing is completing every section the hub counts. Removing is what withdrawing consent does (ADR 0028): the
account and everything kept because of it. The `remove_old_data` command runs `send_removal_notices`, then
`remove_what_is_due`, once a day. Nobody is removed without a notice sent at least `NOTICE` before, so a day the job
missed delays a removal and never skips its warning."""

import logging
from datetime import timedelta

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.urls import reverse
from django.utils import dateformat, timezone
from django.utils.http import urlencode

from access.consent import withdraw
from access.models import Account, name_shown_for
from engine.document.letter import SHOWN_DATE
from engine.document.text import text_for
from engine.hub import counted_sections, track_sections
from engine.models import Response
from engine.reminders import at_example_domain

logger = logging.getLogger(__name__)

KEPT_FOR_MONTHS = 12
NOTICE = timedelta(days=30)


def finished_on(response):
    """✨ The day the participant completed the last of the sections the hub counts, or None while any remains."""
    completed = response.completed_sections
    counted = [section["id"] for section in counted_sections(track_sections(response.version.document), completed)]
    if not counted or any(section not in completed for section in counted):
        return None
    last = max(timezone.datetime.fromisoformat(completed[section]) for section in counted)
    return timezone.localtime(last).date()


def _months_after(day, months):
    year, month = divmod(day.month - 1 + months, 12)
    year, month = day.year + year, month + 1
    for last in (day.day, 30, 29, 28):  # ✨ the 31st, or 29 February, lands on that month's last day
        try:
            return day.replace(year=year, month=month, day=last)
        except ValueError:
            continue


def removal_date(response):
    """✨ The day a finished participant's data is due to be removed: 12 months after they finished. A letter they
    sealed to open later than that holds it back until `NOTICE` after the letter opens, since they asked for it to be
    kept until that day and it would otherwise be deleted unread. None while they have not finished."""
    finished = finished_on(response)
    if finished is None:
        return None
    due = _months_after(finished, KEPT_FOR_MONTHS)
    letters = [letter.opens_on + NOTICE for letter in response.sealed_letters.all()]
    return max([due, *letters])


def standing(participant):
    """✨ Where a participant stands with the rule, for "Your consent": {"finished", "removal", "kept_since"}, each
    None where it does not apply."""
    response = Response.in_progress(participant)
    account = getattr(participant, "account", None)
    return {
        "finished": finished_on(response) if response else None,
        "removal": removal_date(response) if response else None,
        "kept_since": account.keeps_data_since if account else None,
        "months": KEPT_FOR_MONTHS,
    }


def keep(participant):
    """✨ The participant's choice to have their data kept past the 12 months, until they say otherwise."""
    Account.objects.filter(participant=participant, keeps_data_since__isnull=True).update(
        keeps_data_since=timezone.now()
    )


def stop_keeping(participant):
    """✨ Taking that choice back. Any notice sent before no longer counts, so a fresh one goes out, and nothing is
    removed until `NOTICE` after it."""
    Account.objects.filter(participant=participant).update(keeps_data_since=None, removal_notice_sent_at=None)


def _finished_and_not_kept():
    """✨ Each finished participant who has not chosen to keep their data and does not run the service, with their
    response and the day their data is due to go."""
    responses = (
        Response.objects.filter(
            participant__account__keeps_data_since__isnull=True, participant__is_staff=False
        )
        .select_related("participant__account", "version")
        .prefetch_related("sealed_letters")
        .order_by("pk")
    )
    for response in responses:
        due = removal_date(response)
        if due is not None and Response.in_progress(response.participant).pk == response.pk:
            yield response, due


def send_removal_notices():
    """✨ Email each participant whose data is due to be removed within `NOTICE`, once, and return how many were sent.
    Each is claimed by one UPDATE before it is sent, so two runs at once send one, and released if sending fails.
    Addresses at reserved example domains are passed over, so a demo's made-up people are never told, and so never
    removed."""
    today = timezone.localdate()
    sent = 0
    for response, due in _finished_and_not_kept():
        account, address = response.participant.account, response.participant.email
        if account.removal_notice_sent_at or due - NOTICE > today or not address or at_example_domain(address):
            continue
        claimed_at = timezone.now()
        claimed = Account.objects.filter(
            pk=account.pk, removal_notice_sent_at__isnull=True, keeps_data_since__isnull=True
        ).update(removal_notice_sent_at=claimed_at)
        if claimed != 1:
            continue
        try:
            _notice(response, address, max(due, today + NOTICE)).send()
        except Exception as failure:  # ✨ any failure to send: released, and tried again next run
            Account.objects.filter(pk=account.pk, removal_notice_sent_at=claimed_at).update(removal_notice_sent_at=None)
            logger.error("A removal notice could not be sent and will be tried again: %s", type(failure).__name__)
            continue
        sent += 1
    return sent


def remove_what_is_due():
    """✨ Remove each participant whose data is due, who was told at least `NOTICE` ago and has not chosen to keep it,
    and return how many were removed. Removing is withdrawing for them (ADR 0028): the account and all with it."""
    now, today = timezone.now(), timezone.localdate()
    removed = 0
    for response, due in list(_finished_and_not_kept()):
        told = response.participant.account.removal_notice_sent_at
        if due > today or told is None or told > now - NOTICE:
            continue
        withdraw(response.participant)
        removed += 1
    return removed


def _notice(response, address, on):
    """✨ The notice, in plain text: what will be removed and when, and how to keep it instead. The engine's words, as
    the consent page's are, naming the pathway by its title."""
    title = text_for(response.version.document["title"], "participant")
    day = dateformat.format(on, SHOWN_DATE)
    finished = dateformat.format(finished_on(response), SHOWN_DATE)
    page = reverse("consent")
    link = f"{settings.ANVILLE_SITE_URL}{reverse('account_login')}?{urlencode({'next': page})}"
    return EmailMultiAlternatives(
        subject=f"Your {title} account will be removed on {day}",
        body=(
            f"Hello {name_shown_for(response.participant)},\n\n"
            f"You finished {title} on {finished}. We keep what you wrote for {KEPT_FOR_MONTHS} months after that, "
            f"so on {day} we will delete your account and everything in it: your answers and results, your letter to "
            "your future self, what the people you asked sent about you, and your sign-in.\n\n"
            "If you would like us to keep it, sign in and choose \"Keep my data\" on \"Your consent\":\n"
            f"{link}\n\n"
            f"If you do nothing, it will be deleted on {day} and can't be recovered. You don't need to reply.\n"
        ),
        to=[address],
    )
