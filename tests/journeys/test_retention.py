# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ How long a participant's data is kept (ticket 145, ADR 0030; the developer, 18 Dec): removed 12 months after
they finish, unless they choose to keep it, and they are told by email a month beforehand. Removing is what
withdrawing consent does."""

from datetime import timedelta

import pytest
import time_machine
from django.contrib.auth import get_user_model
from django.core import mail
from django.utils import dateformat, timezone

from engine.models import Response, SealedLetter
from engine.retention import remove_what_is_due, send_removal_notices
from tests.journeys.test_consent import CONSENT
from tests.journeys.test_hub import signed_in_client  # noqa: F401  (a fixture, used by name)
from tests.journeys.test_the_finished_hub import finish, with_an_ending

ADDRESS = "sam@friends.test.anville.dev"
FINISHED = timezone.now().replace(year=2027, month=3, day=10, hour=12, minute=0, second=0, microsecond=0)
DUE = FINISHED.date().replace(year=2028)


@pytest.fixture
def finished(signed_in_client, load_pathway):  # noqa: F811
    """✨ A participant, at an address mail can reach, who finished everything on 10 March 2027."""
    load_pathway(with_an_ending())
    get_user_model().objects.update(email=ADDRESS)
    finish_on(FINISHED, signed_in_client, "onboarding", "calling")
    return signed_in_client


def finish_on(when, client, *sections):
    """✨ Finish the sections, then date each completion as `when`: travelling there would outlast the sign-in."""
    finish(client, *sections)
    response = Response.objects.get()
    response.completed_sections = {section: when.isoformat() for section in response.completed_sections}
    response.save(update_fields=["completed_sections"])


def daily_job_on(day):
    """✨ The day's run, as the command makes it: notices, then removals. Returns how many of each."""
    morning = timezone.make_aware(timezone.datetime.combine(day, timezone.datetime.min.time())) + timedelta(hours=9)
    with time_machine.travel(morning, tick=False):
        return send_removal_notices(), remove_what_is_due()


def still_here():
    return get_user_model().objects.exists()


@pytest.mark.django_db
def test_a_month_before_the_twelve_months_are_up_they_are_emailed_once_saying_the_day_and_how_to_keep_it(finished):
    assert daily_job_on(DUE - timedelta(days=31)) == (0, 0)

    assert daily_job_on(DUE - timedelta(days=30)) == (1, 0)
    assert daily_job_on(DUE - timedelta(days=29)) == (0, 0)

    [notice] = mail.outbox
    assert notice.to == [ADDRESS]
    assert dateformat.format(DUE, "j F Y") in notice.body and "Keep my data" in notice.body
    assert still_here()


@pytest.mark.django_db
def test_twelve_months_after_finishing_the_account_and_all_with_it_is_removed_and_not_a_day_before(finished):
    daily_job_on(DUE - timedelta(days=30))

    assert daily_job_on(DUE - timedelta(days=1)) == (0, 0) and still_here()
    assert daily_job_on(DUE) == (0, 1)

    assert not still_here() and not Response.objects.exists()


@pytest.mark.django_db
def test_nobody_is_removed_without_a_months_notice_however_late_the_job_runs(finished):
    """✨ If the job did not run until after the day, the notice goes then, and the removal a month after it."""
    late = DUE + timedelta(days=5)

    assert daily_job_on(late) == (1, 0)
    assert daily_job_on(late + timedelta(days=29)) == (0, 0) and still_here()
    assert daily_job_on(late + timedelta(days=30)) == (0, 1)
    assert dateformat.format(late + timedelta(days=30), "j F Y") in mail.outbox[0].body


@pytest.mark.django_db
def test_choosing_to_keep_it_on_your_consent_stops_the_notice_and_the_removal_and_can_be_taken_back(finished):
    page = finished.get(CONSENT).content.decode()
    assert dateformat.format(DUE, "j F Y") in page
    finished.post(CONSENT, {"decision": "keep"})

    assert daily_job_on(DUE + timedelta(days=400)) == (0, 0) and still_here()
    assert 'value="stop-keeping"' in finished.get(CONSENT).content.decode()

    finished.post(CONSENT, {"decision": "stop-keeping"})
    later = DUE + timedelta(days=500)
    assert daily_job_on(later) == (1, 0) and still_here()
    assert daily_job_on(later + timedelta(days=30)) == (0, 1)


@pytest.mark.django_db
def test_someone_who_chose_to_keep_it_after_being_told_is_not_removed(finished):
    daily_job_on(DUE - timedelta(days=30))
    finished.post(CONSENT, {"decision": "keep"})

    assert daily_job_on(DUE + timedelta(days=60)) == (0, 0) and still_here()


@pytest.mark.django_db
def test_someone_still_part_way_or_who_runs_the_service_or_at_a_made_up_address_is_neither_told_nor_removed(
    signed_in_client, load_pathway  # noqa: F811
):
    load_pathway(with_an_ending())
    finish_on(FINISHED, signed_in_client, "onboarding")
    assert daily_job_on(DUE + timedelta(days=900)) == (0, 0)

    finish_on(FINISHED, signed_in_client, "calling")
    assert daily_job_on(DUE + timedelta(days=900)) == (0, 0), "at example.com, so never told, so never removed"

    get_user_model().objects.update(email=ADDRESS, is_staff=True)
    assert daily_job_on(DUE + timedelta(days=900)) == (0, 0) and still_here()


@pytest.mark.django_db
def test_a_letter_sealed_to_open_later_holds_the_removal_until_a_month_after_it_opens(finished):
    """✨ They asked for it to be kept until that day; removing at 12 months would delete it unread."""
    opens_on = DUE + timedelta(days=200)
    SealedLetter.seal(Response.objects.get(), "a-letter", opens_on)

    assert daily_job_on(DUE) == (0, 0)
    assert daily_job_on(opens_on) == (1, 0)
    assert daily_job_on(opens_on + timedelta(days=30)) == (0, 1)
