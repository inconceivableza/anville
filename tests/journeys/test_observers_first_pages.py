# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ The first pages someone asked to rate a participant sees (ticket 135; the content owner, 24–26 Nov, images 61 and
62, and 18 Dec). The landing page opens with what is asked and a short word on confidentiality, the fuller notice
behind "More details"; and their own link, no longer a box above the sort, is a line under it, which can email it to
the address the participant gave for them."""

import json
import re
from datetime import timedelta
from pathlib import Path

import pytest
import time_machine
from django.core import mail
from django.test import Client
from django.utils import timezone

from engine.models import Contact
from tests.journeys.test_contact_list import JO, PRIYA, save_contacts
from tests.journeys.test_havent_seen_this import observed_pathway, offering_it
from tests.journeys.test_hub import signed_in_client  # noqa: F401  (a fixture, used by name)
from tests.journeys.test_invitations import issue_link
from tests.journeys.test_observer_landing import claim

WHATEVER_YOU_DO = Path(__file__).resolve().parents[2] / "pathways" / "whatever-you-do.json"
JOS_ADDRESS = "jo@friends.test.anville.dev"


def telling_observers_as_whatever_you_do_does():
    """✨ The observed test pathway with what Whatever You Do tells the people asked."""
    document = offering_it(observed_pathway())
    told = json.loads(WHATEVER_YOU_DO.read_text(encoding="utf-8"))["observers"]
    document.setdefault("observers", {}).update(
        {field: told[field] for field in ("invitation", "in_brief", "privacy_notice")}
    )
    return document


@pytest.fixture
def participant(signed_in_client, load_pathway):  # noqa: F811
    load_pathway(telling_observers_as_whatever_you_do_does())
    save_contacts(signed_in_client, JO, PRIYA)
    signed_in_client.post("/sections/onboarding/complete/")
    Contact.objects.filter(name="Jo").update(email=JOS_ADDRESS)
    return signed_in_client


def jo_on_their_page(participant):
    browser = Client()
    own_link = claim(browser, issue_link(participant, "Jo"))
    return browser, own_link


def email_the_link(browser, own_link):
    return browser.post(f"{own_link}email-link/", HTTP_HX_REQUEST="true")


@pytest.mark.django_db
def test_the_landing_page_says_what_is_asked_links_to_the_privacy_notice_and_keeps_the_details_on_the_page(participant):
    """✨ The fuller notice is in the page itself, so it is there to read with JavaScript off, and nothing an observer
    was told before is lost."""
    page = Client().get(issue_link(participant, "Jo")).content.decode()

    assert 'href="/privacy/"' in page
    details = re.search(r'<dialog id="more-details".*?</dialog>', page, re.S)
    assert details, "the fuller notice is not on the page"
    assert "What we keep" in details.group(0) and "withdraw" in details.group(0)
    assert re.search(r'<a\b[^>]*href="#more-details"', page), "nothing leads to the fuller notice"
    assert page.index("I'm answering for") < page.index('<dialog id="more-details"')


@pytest.mark.django_db
def test_the_observers_own_link_is_a_line_under_the_sort_and_not_a_box_above_it(participant):
    browser, own_link = jo_on_their_page(participant)

    page = browser.get(own_link).content.decode()

    assert "Bookmark this link" not in page
    assert page.index('id="assessment"') < page.index('class="own-link-line"')
    assert f'value="http://testserver{own_link}"' in page, "the link is still there to copy"


@pytest.mark.django_db
def test_the_link_is_emailed_only_to_the_address_the_participant_gave_which_no_page_shows(participant):
    browser, own_link = jo_on_their_page(participant)
    page = browser.get(own_link).content.decode()

    answered = email_the_link(browser, own_link)

    assert answered.status_code == 200
    assert [message.to for message in mail.outbox] == [[JOS_ADDRESS]]
    assert f"http://localhost:8000{own_link}" in mail.outbox[0].body or own_link in mail.outbox[0].body
    for shown in (page, answered.content.decode()):
        assert JOS_ADDRESS not in shown and "friends.test" not in shown


@pytest.mark.django_db
def test_a_link_just_emailed_is_not_emailed_again_until_a_while_has_passed(participant):
    browser, own_link = jo_on_their_page(participant)
    now = timezone.now()

    with time_machine.travel(now, tick=False):
        email_the_link(browser, own_link)
        again = email_the_link(browser, own_link)
    assert len(mail.outbox) == 1
    assert again.status_code == 200, "said as a plain answer, not an error"

    with time_machine.travel(now + timedelta(hours=1), tick=False):
        email_the_link(browser, own_link)
    assert len(mail.outbox) == 2


@pytest.mark.django_db
def test_no_email_is_offered_or_sent_for_someone_with_no_address_or_a_made_up_one(participant):
    """✨ As reminders: nothing is sent to a reserved example address, so the page doesn't offer it."""
    browser = Client()
    own_link = claim(browser, issue_link(participant, "Priya"))

    assert "email-link" not in browser.get(own_link).content.decode()
    assert email_the_link(browser, own_link).status_code == 404
    assert mail.outbox == []
