# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ Sharing ratings for analysis, by the press that saves them (ticket 144; the developer, 18 Dec). A rating screen
ends with two presses: "Save my answers", which lets the ratings be analysed and is the participant's consent to
that, and "Save my answers privately", which keeps them out. Nothing is assumed: a press that says neither is private.
The consent can be taken back from "Your consent"."""

import pytest

from engine.models import Response
from tests.documents import pathway_document
from tests.journeys.test_consent import CONSENT
from tests.journeys.test_hub import signed_in_client  # noqa: F401  (a fixture, used by name)

SHARING = {
    "note": "Sharing these ratings is done anonymously.",
    "share_label": "Save my answers",
    "private_label": "Save my answers privately",
}


def sharing_its_ratings():
    """✨ The test pathway, its first section taking nothing to finish and ending in the two presses."""
    document = pathway_document()
    first = document["content"]["sections"][0]
    first["blocks"] = [{"id": "words", "type": "rich_text", "body": "Read this."}]
    first.pop("gate", None)
    first["shares_ratings"] = SHARING
    return document


@pytest.fixture
def participant(signed_in_client, load_pathway):  # noqa: F811
    load_pathway(sharing_its_ratings())
    return signed_in_client


def kept():
    return Response.objects.get().ratings_shared.get("onboarding", {}).get("shared")


@pytest.mark.django_db
def test_the_page_ends_with_both_presses_and_what_sharing_means_and_no_other_finish(participant):
    page = participant.get("/sections/onboarding/").content.decode()

    assert SHARING["note"] in page
    assert 'name="ratings" value="shared"' in page and 'name="ratings" value="private"' in page
    assert page.count('formaction="/sections/onboarding/complete/') == 2


@pytest.mark.django_db
@pytest.mark.parametrize(
    "pressed, shared",
    [({"ratings": "shared"}, True), ({"ratings": "private"}, False), ({}, False), ({"ratings": "yes please"}, False)],
    ids=["save my answers", "save privately", "a press that says neither", "a press that says something else"],
)
def test_only_save_my_answers_lets_the_ratings_be_analysed(participant, pressed, shared):
    participant.post("/sections/onboarding/complete/", pressed)

    assert kept() is shared
    assert "onboarding" in Response.objects.get().completed_sections


@pytest.mark.django_db
def test_sharing_can_be_stopped_from_your_consent_and_is_offered_only_while_something_is_shared(participant):
    assert 'value="stop-sharing"' not in participant.get(CONSENT).content.decode()
    participant.post("/sections/onboarding/complete/", {"ratings": "shared"})
    assert 'value="stop-sharing"' in participant.get(CONSENT).content.decode()

    participant.post(CONSENT, {"decision": "stop-sharing"})

    assert kept() is False
    assert 'value="stop-sharing"' not in participant.get(CONSENT).content.decode()
