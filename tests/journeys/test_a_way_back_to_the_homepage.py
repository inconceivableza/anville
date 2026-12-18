# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ A way back to the homepage for the people asked (ticket 134; the content owner, 24–26 Nov, images 63 and 65):
someone asked to rate a participant ended on "Thank you" with nowhere to go, and a coach's page had "no obvious link
to Whatever You Do itself".

Both never signed up, so the homepage is their context. The link opens in a new tab, so their own link stays open,
and sends no referrer: the address they are on holds their link's token, which the homepage must not be handed."""

import re

import pytest
from django.test import Client

from tests.journeys.test_coach_link import answer_as_coach, issue_coach_link
from tests.journeys.test_coach_link import participant as coached  # noqa: F401  (a fixture, used by name)
from tests.journeys.test_havent_seen_this import A_CARD_NOT_SEEN, NOTHING_SEEN, participant  # noqa: F401
from tests.journeys.test_hub import signed_in_client  # noqa: F401  (a fixture, used by name)
from tests.journeys.test_invitations import issue_link
from tests.journeys.test_observer_assessment import send
from tests.journeys.test_observer_landing import claim, the_observers_page


def homepage_links(page):
    """✨ Each link on the page that leads to the homepage, as its whole opening tag."""
    return [tag for tag in re.findall(r"<a\b[^>]*>", page) if re.search(r'href="/"', tag)]


def opens_apart_and_tells_nothing(tag):
    """✨ Whether the link opens in a new tab and sends the homepage no referrer."""
    return 'target="_blank"' in tag and re.search(r'rel="[^"]*\bnoreferrer\b[^"]*"', tag) is not None


@pytest.mark.django_db
@pytest.mark.parametrize("sort", [A_CARD_NOT_SEEN, NOTHING_SEEN], ids=["sent", "couldn't answer"])
def test_an_observers_thanks_leads_to_the_homepage_in_a_new_tab_sending_no_referrer(participant, sort):  # noqa: F811
    browser = Client()
    claim(browser, issue_link(participant, "Jo"))
    assert send(browser, sort, relationship="friend").status_code == 303

    links = homepage_links(the_observers_page(browser).content.decode())

    assert len(links) == 1
    assert opens_apart_and_tells_nothing(links[0])


@pytest.mark.django_db
def test_an_observer_still_to_answer_is_offered_no_way_off_to_the_homepage(participant):  # noqa: F811
    browser = Client()
    claim(browser, issue_link(participant, "Jo"))

    page = the_observers_page(browser).content.decode()

    assert "data-sort" in page
    assert homepage_links(page) == []


@pytest.mark.django_db
@pytest.mark.parametrize("answer", [None, "accept", "decline"], ids=["before answering", "accepted", "declined"])
def test_a_coachs_page_leads_to_the_homepage_in_a_new_tab_sending_no_referrer(coached, answer):  # noqa: F811
    coach = Client()
    link = issue_coach_link(coached)
    if answer:
        assert answer_as_coach(coach, link, answer).status_code == 303

    links = homepage_links(coach.get(link).content.decode())

    assert len(links) == 1
    assert opens_apart_and_tells_nothing(links[0])
