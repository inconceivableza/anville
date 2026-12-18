# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ The hub once every section is complete (ticket 137; the content owner, 24–26 Nov, image 71: "Nothing is waiting
for you right now" "feels a bit off as a final screen"). The pathway words its own ending: a congratulation, the day a
sealed letter opens, what the authors hope comes next, a way to send feedback, and a way to share the course."""

import re
from datetime import timedelta
from urllib.parse import unquote

import pytest
from django.contrib.auth import get_user_model
from django.utils import dateformat, timezone

from engine.models import Publication, Response, SealedLetter
from tests.documents import pathway_document
from tests.journeys.test_hub import signed_in_client  # noqa: F401  (a fixture, used by name)

FINISHED = {
    "heading": "You’ve finished the Test Pathway.",
    "sentence": "Well done.",
    "letter": "Your letter opens on {date}.",
    "after": "We hope it goes on.",
    "feedback": "Tell us what you thought",
    "share": {
        "heading": "Share it",
        "invitation": "I’ve just finished the Test Pathway: {link}",
        "email_subject": "Something you might like",
    },
}


def with_an_ending():
    """✨ The test pathway with two sections that take nothing to finish, and its own words for the finished hub."""
    document = pathway_document()
    for section in document["content"]["sections"]:
        section["blocks"] = [{"id": f"{section['id']}-words", "type": "rich_text", "body": "Read this."}]
        section.pop("gate", None)
    document["presentation"]["finished"] = FINISHED
    return document


@pytest.fixture
def participant(signed_in_client, load_pathway):  # noqa: F811
    load_pathway(with_an_ending())
    return signed_in_client


def finish(client, *sections):
    for section in sections:
        assert client.post(f"/sections/{section}/complete/").status_code in (200, 302, 303)


def next_panel(client):
    page = client.get("/hub/", follow=True).content.decode()
    return re.search(r'<(?:section|div) class="panel next[^"]*"[^>]*>.*?</(?:section|div)>\s*<ol class="slist">', page, re.S).group(0)


@pytest.mark.django_db
def test_with_every_section_complete_the_hub_congratulates_and_says_the_day_a_sealed_letter_opens(participant):
    finish(participant, "onboarding", "calling")
    opens_on = timezone.localdate() + timedelta(days=200)
    SealedLetter.seal(Response.objects.get(), "a-letter", opens_on)

    panel = next_panel(participant)

    assert FINISHED["heading"] in panel and FINISHED["sentence"] in panel and FINISHED["after"] in panel
    assert f"Your letter opens on {dateformat.format(opens_on, 'j F Y')}." in panel
    assert "Nothing is waiting for you right now" not in panel


@pytest.mark.django_db
def test_with_no_letter_sealed_the_finished_hub_says_nothing_of_one(participant):
    finish(participant, "onboarding", "calling")

    assert "Your letter opens" not in next_panel(participant)


@pytest.mark.django_db
def test_while_a_section_remains_the_hub_does_not_congratulate(participant):
    finish(participant, "onboarding")

    assert FINISHED["heading"] not in participant.get("/hub/", follow=True).content.decode()


@pytest.mark.django_db
def test_sharing_and_feedback_carry_nothing_of_the_participant_and_feedback_goes_to_the_address_set(
    participant, settings
):
    """✨ Sharing is the participant's own act, from their own email or clipboard: the link is the homepage's, the same
    for everyone, and nothing the page offers to send names them or holds their address."""
    settings.ANVILLE_FEEDBACK_EMAIL = "feedback@example.org"
    settings.ANVILLE_SITE_URL = "https://course.example.org"
    get_user_model().objects.update(email="sam.private@example.com")
    finish(participant, "onboarding", "calling")

    panel = unquote(next_panel(participant))

    assert "mailto:feedback@example.org" in panel
    assert "https://course.example.org/" in panel
    assert "I’ve just finished the Test Pathway: https://course.example.org/" in panel
    assert "sam.private" not in panel and "participant" not in panel.lower()


@pytest.mark.django_db
def test_with_no_feedback_address_set_feedback_goes_to_the_address_the_sites_email_comes_from(participant, settings):
    settings.ANVILLE_FEEDBACK_EMAIL = ""
    settings.DEFAULT_FROM_EMAIL = "Anville <hello@example.org>"
    finish(participant, "onboarding", "calling")

    assert "mailto:hello@example.org" in next_panel(participant)


# The starting and closing ratings side by side (ticket 56)

RATINGS = "/ratings/"
STARTED = {"id": "start-bible", "type": "agreement_scale", "prompt": "I understand what the Bible teaches about work.",
           "min_label": "Strongly disagree", "max_label": "Strongly agree"}
ONLY_AT_THE_START = {**STARTED, "id": "start-other", "prompt": "Asked only at the start."}


def with_both_sets_of_ratings():
    """✨ The pathway with an ending, the same question asked in its first section and its last, and one asked once."""
    document = with_an_ending()
    first, last = document["content"]["sections"][0], document["content"]["sections"][-1]
    first["blocks"] += [STARTED, ONLY_AT_THE_START]
    last["blocks"].append({**STARTED, "id": "end-bible"})
    document["presentation"]["finished"]["ratings"] = {
        "link": "See how your answers changed", "heading": "Then and now", "start": "At the start", "end": "At the end",
    }
    return document


@pytest.fixture
def rated(signed_in_client, load_pathway):  # noqa: F811
    load_pathway(with_both_sets_of_ratings())
    version = Publication.current_version()
    for block, value in (("start-bible", 3), ("start-other", 5)):
        assert signed_in_client.post(f"/answers/{block}/", {"value": value, "version": version.pk}).status_code in (200, 303)
    finish(signed_in_client, "onboarding")
    assert signed_in_client.post("/answers/end-bible/", {"value": 8, "version": version.pk}).status_code in (200, 303)
    return signed_in_client


@pytest.mark.django_db
def test_once_finished_the_hub_links_to_each_starting_rating_beside_its_closing_one(rated):
    """✨ Paired by the question itself, so a pathway's five are five and the prototype's four are four; a question
    asked only once has no pair and is left out."""
    finish(rated, "calling")

    assert f'href="{RATINGS}"' in next_panel(rated)
    page = rated.get(RATINGS).content.decode()
    row = re.search(r"<tr>(?:(?!</tr>).)*I understand what the Bible teaches about work\.(?:(?!</tr>).)*</tr>", page, re.S)
    assert row and re.findall(r"<td[^>]*>\s*(\d+)\s*</td>", row.group(0)) == ["3", "8"]
    assert "Asked only at the start." not in page


@pytest.mark.django_db
def test_the_ratings_are_not_shown_side_by_side_until_everything_is_finished(rated):
    """✨ So the first set can never anchor the second (the content owner, 24–26 Nov): before then the page leads
    back to the hub, and nothing links to it."""
    assert f'href="{RATINGS}"' not in rated.get("/hub/", follow=True).content.decode()

    early = rated.get(RATINGS)

    assert early.status_code == 302 and early.url == "/hub/"
