# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ Withdrawing consent deletes the account and everything kept because of it (ticket 140, ADR 0028; the legal advice
of 18 Dec: consent is the only basis for holding what people have written, so once it is withdrawn it is not kept).

It is three presses from the consent page: the page that says what is deleted, whose "Continue" needs its tick; then
DELETE typed (the developer, 18 Dec). The pause, which keeps everything, is offered beside it and is tested with the
consent page (test_consent)."""

import pytest
from django.apps import apps
from django.contrib.auth import get_user_model
from django.contrib.sessions.models import Session
from django.test import Client

from access.models import Consent
from engine.models import (
    Contact,
    Invitation,
    ObserverResponse,
    PathwayVersion,
    Publication,
    Response,
    SignUp,
    SignUpChoice,
)
from tests.documents import pathway_document
from tests.journeys.test_access import PASSWORD, require_the_code, sign_up
from tests.journeys.test_coach_link import issue_coach_link
from tests.journeys.test_coach_link import participant as coached  # noqa: F401  (a fixture, used by name)
from tests.journeys.test_consent import CONSENT, pause_consent
from tests.journeys.test_contact_list import JO, save_contacts
from tests.journeys.test_entry_page import pass_the_entry_page
from tests.journeys.test_havent_seen_this import A_CARD_NOT_SEEN, participant  # noqa: F401
from tests.journeys.test_hub import signed_in_client  # noqa: F401  (a fixture, used by name)
from tests.journeys.test_invitations import issue_link
from tests.journeys.test_observer_assessment import send
from tests.journeys.test_observer_landing import claim, start

WITHDRAW = "/consent/withdraw/"

# ✨ What no account owns, and so what a withdrawal leaves: the pathway itself, the "Stay in touch" list, and Django's
# own tables of what the code defines.
KEPT = {PathwayVersion, Publication, SignUp, SignUpChoice}
DJANGOS_OWN = {"contenttypes", "auth.permission", "auth.group", "sites", "admin", "socialaccount.socialapp"}


def withdraw(client, *, understood=True, typed="DELETE"):
    """✨ The presses that withdraw: "Continue" with its tick, then the last step with what was typed."""
    ticked = {"understood": "on"} if understood else {}
    continued = client.post(WITHDRAW, {"step": "understood", **ticked})
    if continued.status_code != 200:
        return continued
    return client.post(WITHDRAW, {"step": "delete", **ticked, "typed": typed})


def rows_left():
    """✨ Every row in the database but the pathway's, the sign-up list's and Django's own, as {model: how many}."""
    left = {}
    for model in apps.get_models():
        label = model._meta.label_lower
        if model in KEPT or model._meta.app_label in DJANGOS_OWN or label in DJANGOS_OWN:
            continue
        if model.objects.exists():
            left[label] = model.objects.count()
    return left


@pytest.mark.django_db
def test_withdrawing_deletes_the_account_and_everything_kept_because_of_it(participant):  # noqa: F811
    """✨ Answers, the people asked and what one of them sent, their links, the consent and the sign-in: nothing that
    hangs from the account is left, and the "Stay in touch" list, which belongs to no account, is."""
    observer = Client()
    claim(observer, issue_link(participant, "Jo"))
    assert send(observer, A_CARD_NOT_SEEN).status_code == 303
    participant.post("/", {"email": "participant@example.com", "choice": ["news"]})
    assert Response.objects.exists() and Contact.objects.exists() and ObserverResponse.objects.exists()
    assert Consent.objects.exists() and Invitation.objects.exists()

    done = withdraw(participant)

    assert done.status_code == 200
    assert "Your account has been deleted" in done.content.decode()
    assert not get_user_model().objects.exists()
    assert rows_left() == {}
    assert SignUp.objects.count() == 1


@pytest.mark.django_db
@pytest.mark.parametrize(
    "missing",
    [{"understood": False}, {"typed": ""}, {"typed": "delete"}, {"typed": "DELETE everything"}],
    ids=["not ticked", "nothing typed", "typed in small letters", "something else typed"],
)
def test_without_the_tick_or_delete_typed_nothing_is_deleted_and_the_page_says_so(participant, missing):  # noqa: F811
    before = rows_left()

    refused = withdraw(participant, **missing)

    assert refused.status_code == 400
    assert 'role="alert"' in refused.content.decode()
    assert rows_left() == before
    assert participant.get("/hub/").status_code == 200, "still signed in, the pathway still open"


@pytest.mark.django_db
def test_a_press_that_skips_the_tick_cannot_reach_the_deletion(participant):  # noqa: F811
    """✨ The last step is sent the tick again, so a press made by hand for it alone deletes nothing."""
    before = rows_left()

    refused = participant.post(WITHDRAW, {"step": "delete", "typed": "DELETE"})

    assert refused.status_code == 400
    assert rows_left() == before


@pytest.mark.django_db
def test_the_page_that_says_what_withdrawing_deletes_offers_the_pause_instead(participant):  # noqa: F811
    page = participant.get(WITHDRAW).content.decode()

    assert 'name="decision" value="pause"' in page
    assert f'action="{CONSENT}"' in page
    assert 'name="step" value="delete"' not in page, "deleting is a step further on"


@pytest.mark.django_db
def test_after_withdrawing_nobody_is_signed_in_as_them_anywhere_and_they_cannot_sign_in(participant):  # noqa: F811
    """✨ Another browser signed in as them is signed out too: its session could hold something they typed."""
    account = get_user_model().objects.get()
    account.set_password(PASSWORD)
    account.save()
    participant.force_login(account)  # ✨ a new password signs every browser out, so sign this one in again
    elsewhere = Client()
    assert elsewhere.login(username=account.get_username(), password=PASSWORD)
    assert Session.objects.count() == 2

    withdraw(participant)

    assert Session.objects.count() == 0
    for browser in (participant, elsewhere):
        assert browser.get("/hub/").url.startswith("/accounts/login/")
    assert not Client().login(username=account.get_username(), password=PASSWORD)


@pytest.mark.django_db
def test_after_withdrawing_the_coachs_and_the_observers_links_are_dead_ones(coached):  # noqa: F811
    save_contacts(coached, JO)
    coach_link = issue_coach_link(coached)
    observer_link = issue_link(coached, "Jo")

    withdraw(coached)

    assert Client().get(coach_link).status_code == 404
    assert start(Client(), observer_link).status_code == 404


@pytest.mark.django_db
def test_withdrawing_is_offered_whatever_the_participants_consent(signed_in_client, load_pathway):  # noqa: F811
    """✨ Agreed, paused, or asked again after a change to the text: each has an account to delete."""
    load_pathway(pathway_document())
    link = f'href="{WITHDRAW}"'

    assert link in signed_in_client.get(CONSENT).content.decode()
    pause_consent(signed_in_client)
    assert link in signed_in_client.get(CONSENT).content.decode()
    Consent.objects.update(text_version=1, paused_at=None)
    assert link in signed_in_client.get(CONSENT).content.decode()
    assert signed_in_client.get(WITHDRAW).status_code == 200


@pytest.mark.django_db
def test_the_same_person_on_another_participants_list_is_untouched(participant, settings):  # noqa: F811
    """✨ The developer, 18 Dec: whoever is connected to other participants is kept. A person asked is a row on one
    participant's own list, so the one on another's list, their link and what they sent there, stays."""
    require_the_code(settings)  # ✨ so signing up works whatever code, or none, the environment sets
    other = Client()
    assert sign_up(other, email="other@example.com", display_name="Ola").status_code == 302
    pass_the_entry_page(other)
    save_contacts(other, JO)
    jo = Client()
    claim(jo, issue_link(other, "Jo"))
    assert send(jo, A_CARD_NOT_SEEN).status_code == 303
    issue_link(participant, "Jo")

    withdraw(participant)

    assert [user.email for user in get_user_model().objects.all()] == ["other@example.com"]
    assert Contact.objects.count() == 1 and ObserverResponse.objects.count() == 1
    assert other.get("/hub/").status_code == 200


@pytest.mark.django_db
def test_an_account_that_runs_the_service_is_not_deleted_from_this_page(participant):  # noqa: F811
    """✨ So a slip cannot leave the service with nobody to run it: the page says to ask someone else who does."""
    get_user_model().objects.update(is_staff=True)
    before = rows_left()

    answered = withdraw(participant)

    assert 'name="step"' not in answered.content.decode()
    assert rows_left() == before
