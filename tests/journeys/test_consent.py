# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ Consent comes before the pathway (ADR 0004): it is its own act, never the enrolment code, and it
records the version of the text agreed to. Declining stores nothing beyond the account.
"""

import re

import pytest
from django.contrib.auth import get_user_model
from django.template.loader import render_to_string
from django.utils import dateformat, timezone

from access.consent import current_text_version
from access.models import Consent
from engine.models import Publication, Response
from tests.documents import pathway_document
from tests.journeys.pages import version_on
from tests.journeys.test_access import require_the_code, sign_up
from tests.journeys.test_entry_page import ENTRY_PAGE, pass_the_entry_page

CONSENT = "/consent/"


def give_consent(client):
    """✨ Agree to the consent text, sending the version of the text the page showed, as the browser does: on the
    entry page, which the consent page sends to until it is passed (ADR 0021), or else on the consent page."""
    page = client.get(CONSENT)
    if page.status_code == 303 and page.url.startswith(ENTRY_PAGE):
        return pass_the_entry_page(client)
    version = version_on(page.content.decode())
    return client.post(CONSENT, {"decision": "agree", **({"version": version} if version else {})})


def decline_consent(client):
    return client.post(CONSENT, {"decision": "decline"})


def pause_consent(client):
    return client.post(CONSENT, {"decision": "pause"})


def answer(client, block_id, value):
    return client.post(f"/answers/{block_id}/", {"value": value, "version": Publication.current_version().pk})


@pytest.fixture
def signed_up(client, settings, load_pathway):
    """✨ A participant who has just signed up with the enrolment code and done nothing else."""
    require_the_code(settings)
    load_pathway(pathway_document())
    sign_up(client)
    return client


@pytest.mark.django_db
def test_enrolment_alone_never_counts_as_consent(signed_up):
    hub = signed_up.get("/hub/")

    assert hub.status_code == 302
    assert hub.url == ENTRY_PAGE
    answer(signed_up, "baseline-bible", "7")
    assert not Response.objects.exists()


@pytest.mark.django_db
@pytest.mark.parametrize(
    "method, address",
    [
        ("get", "/hub/"),
        ("get", "/sections/onboarding/"),
        ("get", "/results/strengths-sort/"),
        ("post", "/sections/onboarding/complete/"),
        ("post", "/sections/onboarding/reopen/"),
        ("post", "/answers/baseline-bible/"),
    ],
)
def test_every_page_of_the_pathway_waits_for_consent(signed_up, method, address):
    """✨ Asked first on the entry page (ADR 0021)."""
    refused = getattr(signed_up, method)(address, {"value": "7", "version": Publication.current_version().pk})

    assert refused.status_code == 302
    assert refused.url == ENTRY_PAGE
    assert not Response.objects.exists()


@pytest.fixture
def paused(signed_up):
    """✨ A participant who passed the entry page and has since paused, so the pathway waits on the consent page."""
    give_consent(signed_up)
    pause_consent(signed_up)
    return signed_up


@pytest.mark.django_db
def test_the_consent_page_offers_agreeing_and_declining_as_separate_choices(signed_up):
    """✨ To someone asked again because the text has changed; someone paused is offered only to resume."""
    Consent.objects.create(participant=get_user_model().objects.get(), text_version=1)

    page = signed_up.get(CONSENT).content.decode()

    assert 'name="decision" value="agree"' in page
    assert 'name="decision" value="decline"' in page
    assert version_on(page) is not None


@pytest.mark.django_db
def test_the_consent_text_and_the_privacy_notice_the_entry_page_agrees_to_are_still_marked_as_drafts(signed_up):
    assert "Draft wording" in signed_up.get("/privacy/").content.decode()
    give_consent(signed_up)
    assert "Draft wording" in signed_up.get(CONSENT).content.decode()


@pytest.mark.django_db
def test_the_withdrawal_sentence_is_on_the_consent_page_and_the_text_is_version_4(signed_up):
    """✨ It names where to pause or withdraw (fix-3). Version 4 says withdrawing deletes everything and pausing keeps
    it (ticket 140), which alters what is agreed to, so anyone who agreed to version 3 is asked again."""
    shared = render_to_string("access/consent_text.html")
    sentence = re.search(r"You can pause or withdraw[^.]*\.", " ".join(shared.split())).group(0)

    give_consent(signed_up)
    assert sentence in " ".join(signed_up.get(CONSENT).content.decode().split())
    assert current_text_version() == 4


@pytest.mark.django_db
def test_agreeing_opens_the_pathway(signed_up):
    agreed = give_consent(signed_up)

    assert agreed.status_code == 303  # ✨ where it leads is pinned by the tests after this one
    assert "Test Pathway" in signed_up.get("/hub/").content.decode()
    answer(signed_up, "baseline-bible", "7")
    assert Response.objects.get().answers == {"baseline-bible": 7}


@pytest.mark.django_db
def test_consent_is_recorded_with_the_version_of_the_text_and_when_it_was_given(signed_up):
    version = version_on(signed_up.get(ENTRY_PAGE).content.decode())

    give_consent(signed_up)

    page = signed_up.get(CONSENT).content.decode()
    assert f"You agreed to version {version} of this text on {today()}." in page


@pytest.mark.django_db
def test_agreeing_to_a_version_of_the_text_that_is_no_longer_current_is_refused(paused):
    refused = paused.post(CONSENT, {"decision": "agree", "version": "0"})

    assert refused.status_code == 400
    assert "The text has changed since you opened this page. Please read it again." in refused.content.decode()
    assert paused.get("/hub/").url == CONSENT


@pytest.mark.django_db
def test_declining_stores_nothing_and_answering_stays_shut(paused):
    declined = decline_consent(paused)

    assert declined.status_code == 200
    assert "You have not given your consent, so nothing you write here will be stored." in declined.content.decode()
    answer(paused, "baseline-bible", "7")
    paused.post("/sections/onboarding/complete/")
    assert not Response.objects.exists()
    assert Consent.objects.count() == 1, "not even the decision to decline is recorded, beside the paused consent"
    assert paused.get("/hub/").url == CONSENT


@pytest.mark.django_db
def test_a_participant_who_declined_can_still_agree_later(paused):
    decline_consent(paused)

    give_consent(paused)

    assert "Test Pathway" in paused.get("/hub/").content.decode()


@pytest.fixture
def consented(signed_up):
    give_consent(signed_up)
    return signed_up


def today():
    return dateformat.format(timezone.localdate(), "j F Y")


def where_agreeing_leads(client):
    """✨ The page the browser ends up on after agreeing, following every redirect."""
    return client.get(give_consent(client).url, follow=True).request["PATH_INFO"]


@pytest.mark.django_db
def test_agreeing_for_the_first_time_leads_straight_to_the_first_step(signed_up):
    """✨ As the prototype goes from its account screen straight into onboarding, without the hub between."""
    assert where_agreeing_leads(signed_up) == "/sections/onboarding/"


@pytest.mark.django_db
def test_agreeing_again_once_started_leads_to_the_hub(consented):
    answer(consented, "baseline-bible", "7")
    pause_consent(consented)

    assert where_agreeing_leads(consented) == "/hub/"


@pytest.mark.django_db
def test_agreeing_with_nothing_to_begin_leads_to_the_hub(signed_up, load_pathway):
    document = pathway_document()
    for section in document["content"]["sections"]:
        section["blocks"] = []
        section.pop("gate", None)
    load_pathway(document)

    assert where_agreeing_leads(signed_up) == "/hub/"


@pytest.mark.django_db
def test_the_hub_leads_to_the_consent_page(consented):
    assert f'href="{CONSENT}"' in consented.get("/hub/").content.decode()


@pytest.mark.django_db
def test_pausing_is_offered_only_while_consent_stands(paused):
    assert 'value="pause"' not in paused.get(CONSENT).content.decode()

    give_consent(paused)

    assert 'name="decision" value="pause"' in paused.get(CONSENT).content.decode()


@pytest.mark.django_db
def test_pausing_shuts_the_pathway_and_stores_no_further_answer(consented):
    answer(consented, "baseline-bible", "7")

    paused = pause_consent(consented)

    assert paused.status_code == 303
    assert paused.url == CONSENT
    assert consented.get("/hub/").url == CONSENT
    answer(consented, "baseline-bible", "3")
    assert Response.objects.get().answers == {"baseline-bible": 7}


@pytest.mark.django_db
def test_a_pause_is_shown_with_its_date_and_resuming_opens_the_pathway_again(consented):
    pause_consent(consented)

    page = consented.get(CONSENT).content.decode()
    assert f"You paused your pathway on {today()}." in page
    assert 'name="decision" value="agree"' in page
    assert 'name="decision" value="decline"' not in page, "there is nothing to decline: resuming is the one press"
    give_consent(consented)
    assert "Test Pathway" in consented.get("/hub/").content.decode()


@pytest.mark.django_db
def test_pausing_keeps_the_answers_already_stored(consented):
    """✨ What withdrawing did until ticket 140, and pinned then as open; decided on 18 Dec (ADR 0028): this is the
    pause, which shuts the pathway and deletes nothing, so resuming finds every answer. Withdrawing deletes
    (test_withdrawing_consent)."""
    answer(consented, "baseline-bible", "7")
    pause_consent(consented)

    give_consent(consented)

    assert Response.objects.get().answers == {"baseline-bible": 7}


@pytest.mark.django_db
def test_a_participant_who_agreed_before_groups_were_described_is_asked_again(signed_up):
    """✨ Version 1 said nothing of what a group's admins see (spec, Consent v2)."""
    Consent.objects.create(participant=get_user_model().objects.get(), text_version=1)

    assert signed_up.get("/hub/").url == CONSENT
    page = signed_up.get(CONSENT).content.decode()
    assert "The text has changed since you agreed to version 1. Please read it again." in page
    assert version_on(page) == str(current_text_version())
    give_consent(signed_up)
    assert "Test Pathway" in signed_up.get("/hub/").content.decode()


@pytest.mark.django_db
def test_consent_needs_a_signed_in_participant(client):
    refused = client.get(CONSENT)

    assert refused.status_code == 302
    assert refused.url.startswith("/accounts/login/")
