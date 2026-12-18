# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ The coach's link: the coach the participant chose is asked, through a link of the observer kind, to accept or
decline the six commitments from the content owner's coach-selection mock-up.

The participant issues, copies, revokes and reissues it on the coach page, beside the coach it is for, and is told
there whether the coach accepted or declined, nothing more. Only that answer is kept, on the link: which boxes were
ticked would be special category data about the coach. The coach has no account, and claims nothing, since the
participant holding a copy could claim as easily as use it (spec, Coach).
"""

import re
from datetime import timedelta

import pytest
import time_machine
from django.utils import timezone

from access.models import name_shown_for
from engine.hub import COACH_ANSWER_LABELS, LABELS, NOT_STARTED
from engine.models import Contact, Invitation, ObserverResponse, Response
from tests.documents import pathway_document
from tests.journeys.test_answers import shown
from tests.journeys.test_coach_checklist import QUESTION_IDS, choose, step, text, the_coach_checklist
from tests.journeys.test_consent import withdraw_consent
from tests.journeys.test_contact_list import JO, ONBOARDING, save_contacts, with_a_contact_list
from tests.journeys.test_hub import (  # noqa: F401  (signed_in_client is a fixture, used by name)
    a_fresh_participant,
    side_card,
    signed_in_client,
)
from tests.journeys.test_invitations import (  # noqa: F401  (observer is a fixture, used by name)
    A_WRONG_TOKEN,
    ISSUED_AT,
    issue_link,
    observer,
    token_of,
)


def with_a_coach_and_contacts():
    """✨ The test pathway with a contact list and Whatever You Do's coach checklist, both on onboarding's one page."""
    document = with_a_contact_list()
    document["content"]["sections"][0]["blocks"].append(the_coach_checklist())
    return document


@pytest.fixture
def participant(signed_in_client, load_pathway):  # noqa: F811
    """✨ A participant who has chosen Sam as their coach."""
    load_pathway(with_a_coach_and_contacts())
    assert choose(signed_in_client).status_code == 200
    return signed_in_client


def coach_link_action(client, action, section=ONBOARDING):
    """✨ Where the coach page posts to issue or revoke the coach's link. Only issuing has a button there (fix-9: a new
    link, choosing someone else and removing already stop the old one); the revoke address is the same contact's."""
    found = re.search(r'formaction="(/invitations/\d+/)issue/"', shown(client, section))
    assert found, "no way to issue the coach's link on the coach page"
    return f"{found.group(1)}{action}/"


def issue_coach_link(client):
    """✨ Issue (or reissue) the coach's link as the participant does, and return its path as shown to copy."""
    issued = client.post(coach_link_action(client, "issue"), follow=True)
    assert issued.status_code == 200
    return re.search(r"http://testserver(/coaching/[A-Za-z0-9_-]+/)", issued.content.decode()).group(1)


def answer_as_coach(client, link, answer, ticked=QUESTION_IDS):
    """✨ The coach pressing accept or decline, with the boxes `ticked`."""
    return client.post(f"{link}answer/", {"answer": answer, "commitment": list(ticked)})


def told(client):
    """✨ What the coach page tells the participant of their coach's answer: waiting, accepted or declined."""
    found = re.search(r'data-coach-answer="(\w+)"', shown(client, ONBOARDING))
    return found.group(1) if found else None


def stored_besides_links():
    """✨ Every row the coach's answer must leave alone: the participant's response, their contacts, observers' answers."""
    return [list(model.objects.order_by("pk").values()) for model in (Response, Contact, ObserverResponse)]


def link_shown(page):
    """✨ The path of the coach's link shown to copy on a page, or None."""
    found = re.search(r'value="http://testserver(/coaching/[A-Za-z0-9_-]+/)"', page)
    return found.group(1) if found else None


# Inviting


@pytest.mark.django_db
@pytest.mark.parametrize("htmx", [True, False], ids=["htmx", "no javascript"])
def test_saving_the_coach_makes_their_link_in_the_same_act_and_shows_it(
    signed_in_client, load_pathway, observer, htmx  # noqa: F811
):
    """✨ Ticket 51b: nobody misses the step of making the link."""
    load_pathway(with_a_coach_and_contacts())

    saved = choose(signed_in_client, htmx=htmx)

    page = saved.content.decode() if htmx else shown(signed_in_client, ONBOARDING)
    link = link_shown(page)
    assert link, "the coach's link is not shown on saving"
    assert observer.get(link).status_code == 200
    assert link_shown(shown(signed_in_client, ONBOARDING)) is None  # ✨ shown once: only its hash is kept


@pytest.mark.django_db
def test_a_coach_kept_without_an_email_address_is_a_valid_contact(signed_in_client, load_pathway):  # noqa: F811
    """✨ A coach is a name alone (ADR 0022), so the model's own validation must allow their email blank (fix-2)."""
    load_pathway(with_a_coach_and_contacts())
    choose(signed_in_client)

    Contact.objects.get(role=Contact.Role.COACH).full_clean()


def with_a_coach_card():
    """✨ The test pathway with Whatever You Do's coach checklist in a section of its own after onboarding, which the hub
    draws as a side card, as Whatever You Do's Walk with a coach is (ticket 50)."""
    document = pathway_document()
    document["content"]["sections"].append(
        {
            "id": "walk-with-a-coach",
            "title": "Walk with a coach",
            "requires": [ONBOARDING],
            "side_card": {"sentence": "When you're ready, ask someone to walk this with you."},
            "blocks": [the_coach_checklist()],
            "gate": {"clauses": [{"type": "links_issued", "block": "coach", "min": 1, "message": "Invite a coach."}]},
        }
    )
    return document


def coach_card_tag(client):
    """✨ The tag on the hub's Walk with a coach card."""
    card = side_card(client.get("/hub/").content.decode(), "Walk with a coach")
    return re.search(r'<span class="tag[^"]*">([^<]*)</span>', card).group(1).strip()


@pytest.mark.django_db
def test_the_hub_cards_tag_follows_the_sections_status_then_the_coachs_answer(
    signed_in_client, load_pathway, observer  # noqa: F811
):
    load_pathway(with_a_coach_card())
    assert coach_card_tag(signed_in_client) == "Locked"
    signed_in_client.post(f"/sections/{ONBOARDING}/complete/")
    assert coach_card_tag(signed_in_client) == "Not started"

    first = link_shown(choose(signed_in_client).content.decode())
    assert coach_card_tag(signed_in_client) == "Link issued"
    answer_as_coach(observer, first, "accept")
    assert coach_card_tag(signed_in_client) == "Accepted"
    reissue = coach_link_action(signed_in_client, "issue", section="walk-with-a-coach")
    second = link_shown(signed_in_client.post(reissue, follow=True).content.decode())
    assert coach_card_tag(signed_in_client) == "Link issued"
    answer_as_coach(observer, second, "decline")
    assert coach_card_tag(signed_in_client) == "Declined"


@pytest.mark.django_db
def test_while_the_coachs_link_works_unanswered_the_card_says_a_link_is_issued(
    signed_in_client, load_pathway  # noqa: F811
):
    load_pathway(with_a_coach_card())
    signed_in_client.post(f"/sections/{ONBOARDING}/complete/")

    choose(signed_in_client)

    assert coach_card_tag(signed_in_client) == "Link issued"


@pytest.mark.django_db
def test_once_the_coachs_link_is_revoked_the_card_shows_what_it_did_before_any_link(
    signed_in_client, load_pathway  # noqa: F811
):
    """✨ The card is complete once a link is issued, and stays so (ticket 52); its tag says where the coach stands."""
    load_pathway(with_a_coach_card())
    signed_in_client.post(f"/sections/{ONBOARDING}/complete/")
    before = coach_card_tag(signed_in_client)
    choose(signed_in_client)

    signed_in_client.post(coach_link_action(signed_in_client, "revoke", section="walk-with-a-coach"))

    assert coach_card_tag(signed_in_client) != "Complete"
    assert coach_card_tag(signed_in_client) == before


@pytest.mark.django_db
def test_the_waiting_coach_card_offers_a_new_link_and_no_revoke_button(
    signed_in_client, load_pathway  # noqa: F811
):
    """✨ Fix-9: "Revoke link" had no job beside "Make a new link"; the card says what a new link does instead."""
    load_pathway(with_a_coach_card())
    signed_in_client.post(f"/sections/{ONBOARDING}/complete/")
    choose(signed_in_client)

    page = shown(signed_in_client, "walk-with-a-coach")

    assert "Make a new link" in page
    assert "Lost the link? Make a new one; the old one stops working." in page
    assert "Revoke link" not in page


@pytest.mark.django_db
def test_the_chosen_coach_card_has_one_button_row_and_no_back_to_the_hub(
    signed_in_client, load_pathway  # noqa: F811
):
    """✨ Fix-13: the page's top button leads to the hub, so the lower row holds the link's button beside "Choose
    someone else" and "Remove", with "Lost the link?" beneath it."""
    load_pathway(with_a_coach_card())
    signed_in_client.post(f"/sections/{ONBOARDING}/complete/")
    choose(signed_in_client)

    page = shown(signed_in_client, "walk-with-a-coach")
    row = re.search(r'<div class="coach-buttons">(?:(?!</div>).)*?Make a new link(?:(?!</div>).)*?</div>', page, re.S)

    assert row, "the link's button is not in a button row"
    assert "Choose someone else" in row.group(0)
    assert "Remove" in row.group(0)
    assert "Back to the hub" not in row.group(0)
    assert page.index("Lost the link?") > page.index(row.group(0))


def way_on(page):
    """✨ The line under the chosen coach's buttons that leads back to the hub (ticket 133), or None."""
    found = re.search(r'<p class="coach-way-on">.*?</p>', page, re.S)
    return found.group(0) if found else None


@pytest.mark.django_db
def test_while_the_coach_has_not_answered_their_card_leads_back_to_the_hub(participant):
    """✨ Ticket 133 (the content owner, 24–26 Nov, image 66): with the link sent there is nothing more to do here, and
    it wasn't clear that the hub is where to go. Below the button row, which fix-13 keeps to the link's own buttons."""
    page = shown(participant, ONBOARDING)

    assert told(participant) == "waiting"
    assert way_on(page) and 'href="/hub/"' in way_on(page)
    assert page.index(way_on(page)) > page.index("Lost the link?")


@pytest.mark.django_db
@pytest.mark.parametrize("answer", ["accept", "decline"])
def test_once_the_coach_has_answered_their_card_no_longer_says_to_wait_on_the_hub(participant, observer, answer):
    answer_as_coach(observer, issue_coach_link(participant), answer)

    assert way_on(shown(participant, ONBOARDING)) is None


@pytest.mark.django_db
def test_the_coach_can_be_invited_and_their_link_reissued_once_before_we_begin_is_complete(
    signed_in_client, load_pathway, observer  # noqa: F811
):
    load_pathway(with_a_coach_card())
    assert signed_in_client.post(f"/sections/{ONBOARDING}/complete/").status_code == 303

    first = link_shown(choose(signed_in_client).content.decode())
    reissue = coach_link_action(signed_in_client, "issue", section="walk-with-a-coach")
    second = link_shown(signed_in_client.post(reissue, follow=True).content.decode())

    assert first and second and first != second
    assert observer.get(first).status_code == 404
    assert observer.get(second).status_code == 200


# What is kept


@pytest.mark.django_db
def test_accepting_keeps_only_that_the_coach_accepted(participant, observer):
    link = issue_coach_link(participant)
    before = stored_besides_links()

    accepted = answer_as_coach(observer, link, "accept")

    assert accepted.status_code == 303
    assert stored_besides_links() == before
    kept = [str(value) for row in Invitation.objects.values() for value in row.values()]
    assert "accepted" in kept
    assert not any(question_id in value for value in kept for question_id in QUESTION_IDS)


@pytest.mark.django_db
@pytest.mark.parametrize("ticked", [[], QUESTION_IDS[:5]])
def test_accepting_needs_every_box_and_declining_needs_none(participant, observer, ticked):
    link = issue_coach_link(participant)

    refused = answer_as_coach(observer, link, "accept", ticked)

    assert refused.status_code == 400
    assert told(participant) == "waiting"
    assert answer_as_coach(observer, link, "decline", ticked).status_code == 303
    assert told(participant) == "declined"


# Refusals


@pytest.mark.django_db
@pytest.mark.parametrize("dead", ["wrong", "expired", "revoked"])
def test_wrong_expired_and_revoked_coach_links_are_refused_alike_saying_nothing_of_the_participant(
    participant, observer, dead
):
    with time_machine.travel(ISSUED_AT, tick=False):
        link = issue_coach_link(participant)
        if dead == "revoked":
            participant.post(coach_link_action(participant, "revoke"))
    refused_as_wrong = observer.get(f"/coaching/{A_WRONG_TOKEN}/")

    with time_machine.travel(ISSUED_AT + timedelta(days=31 if dead == "expired" else 1), tick=False):
        used = f"/coaching/{A_WRONG_TOKEN}/" if dead == "wrong" else link
        refused = observer.get(used)
        assert answer_as_coach(observer, used, "accept").status_code == 404

    page = refused.content.decode()
    assert refused.status_code == 404
    assert page == refused_as_wrong.content.decode()
    for detail in ("Sam", "sam@example.com", "participant"):
        assert detail not in page
    assert told(participant) != "accepted"


@pytest.mark.django_db
def test_while_the_participant_has_withdrawn_the_coachs_link_is_refused_as_a_dead_one_and_takes_no_answer(
    participant, observer
):
    """✨ Ticket 45."""
    link = issue_coach_link(participant)
    refused_as_wrong = observer.get(f"/coaching/{A_WRONG_TOKEN}/").content.decode()
    withdraw_consent(participant)

    refused = observer.get(link)

    assert refused.status_code == 404
    assert refused.content.decode() == refused_as_wrong
    assert answer_as_coach(observer, link, "accept").status_code == 404
    assert Invitation.objects.get().coach_answer is None


@pytest.mark.django_db
def test_an_observers_link_does_nothing_for_a_coach_and_the_coachs_link_nothing_for_an_observer(
    participant, observer
):
    save_contacts(participant, JO)
    jos = issue_link(participant, "Jo")
    coachs = issue_coach_link(participant)

    assert observer.get(f"/coaching/{token_of(jos)}/").status_code == 404
    assert answer_as_coach(observer, f"/coaching/{token_of(jos)}/", "accept").status_code == 404
    assert observer.get(f"/observe/{token_of(coachs)}/").status_code == 404
    assert observer.post(f"/observe/{token_of(coachs)}/start/").status_code == 404
    assert observer.post(f"/observe/{token_of(coachs)}/assessment/").status_code == 404
    assert observer.get(coachs).status_code == 200


@pytest.mark.django_db
@pytest.mark.parametrize("change", ["another coach saved", "coach removed"])
def test_saving_another_coach_or_removing_this_one_stops_the_coachs_link(participant, observer, change):
    link = issue_coach_link(participant)

    if change == "another coach saved":
        assert choose(participant, name="Alex").status_code == 200
    else:
        assert step(participant, "remove").status_code == 200

    assert observer.get(link).status_code == 404


@pytest.mark.django_db
def test_a_coach_answers_once_per_link_and_a_reissued_link_asks_again(participant, observer):
    first = issue_coach_link(participant)
    answer_as_coach(observer, first, "accept")

    again = answer_as_coach(observer, first, "decline")

    assert again.status_code == 409
    assert told(participant) == "accepted"
    second = issue_coach_link(participant)
    assert told(participant) == "waiting"
    assert observer.get(first).status_code == 404
    assert answer_as_coach(observer, second, "decline").status_code == 303
    assert told(participant) == "declined"


@pytest.mark.django_db
@pytest.mark.parametrize("answer, outcome", [("accept", "accepted"), ("decline", "declined")])
def test_the_participant_is_told_the_answer_and_nothing_of_the_boxes(participant, observer, answer, outcome):
    """✨ A decline with five boxes ticked is told as a decline, as one with none would be. The coach page keeps its
    way to choose someone else."""
    link = issue_coach_link(participant)

    answer_as_coach(observer, link, answer, QUESTION_IDS if answer == "accept" else QUESTION_IDS[:5])

    page = shown(participant, ONBOARDING)
    assert told(participant) == outcome
    assert not re.search(r"\b(5|five) of (6|six)\b", text(page), re.I)
    assert re.search(r'<button[^>]*name="step" value="restart"', page)


# Withdrawing an acceptance (ADR 0024)


def withdraw_as_coach(client, link):
    """✨ The coach pressing "Withdraw my data" on their link's withdrawal page."""
    return client.post(f"{link}withdraw/")


@pytest.mark.django_db
def test_withdrawing_an_acceptance_deletes_the_coach_at_once_leaving_only_that_they_withdrew(participant, observer):
    """✨ The acceptance implies the coach's faith, kept on their consent: withdrawn, nothing of the coach stays, name,
    answer, link or sharing; the participant's response keeps only that their coach withdrew (ADR 0024)."""
    link = issue_coach_link(participant)
    answer_as_coach(observer, link, "accept")
    Invitation.objects.update(results_shared_at=timezone.now())  # ✨ as the participant's tick leaves it
    refused_as_wrong = observer.get(f"/coaching/{A_WRONG_TOKEN}/").content.decode()

    assert withdraw_as_coach(observer, link).status_code == 200

    assert not Contact.objects.filter(role=Contact.Role.COACH).exists()
    assert not Invitation.objects.exists()
    assert Response.objects.get().coach_withdrew
    refused = observer.get(link)
    assert refused.status_code == 404
    assert refused.content.decode() == refused_as_wrong
    assert answer_as_coach(observer, link, "accept").status_code == 404
    assert withdraw_as_coach(observer, link).status_code == 404


@pytest.mark.django_db
def test_once_accepted_the_coachs_own_page_leads_to_withdrawing_and_its_press_deletes_the_coach(participant, observer):
    """✨ The way to withdraw, a quiet line below the page's message (ticket 109), leads to the page that asks first,
    whose press deletes the coach (ADR 0024)."""
    link = issue_coach_link(participant)
    answer_as_coach(observer, link, "accept")

    [withdrawal] = re.findall(r'<a href="(%swithdraw/)"' % re.escape(link), observer.get(link).content.decode())
    asked = observer.get(withdrawal)
    assert asked.status_code == 200
    action = re.search(r'<form method="post" action="([^"]+)"', asked.content.decode()).group(1)
    assert observer.post(action).status_code == 200

    assert not Contact.objects.filter(role=Contact.Role.COACH).exists()
    assert Response.objects.get().coach_withdrew


@pytest.mark.django_db
@pytest.mark.parametrize("answer", ["unanswered", "declined", "declined then expired"])
def test_only_an_acceptance_can_be_withdrawn(participant, observer, answer):
    with time_machine.travel(ISSUED_AT, tick=False):
        link = issue_coach_link(participant)
        if answer != "unanswered":
            answer_as_coach(observer, link, "decline")
    before = told(participant)

    with time_machine.travel(ISSUED_AT + timedelta(days=31 if "expired" in answer else 1), tick=False):
        assert observer.get(f"{link}withdraw/").status_code == 404
        assert withdraw_as_coach(observer, link).status_code == 404

    assert told(participant) == before


# Once an accepting coach's link has expired (29 Oct): withdrawing is as easy as consenting was (GDPR Article 7(3))


def withdraw_in_the_sentence(link):
    """✨ The expired page's paragraph inside the form that withdraws through `link`, with its button in a sentence."""
    return (
        r'<form method="post" action="%swithdraw/">.*?<p>[^<]*To withdraw everything linked to you: '
        r'<button type="submit" class="link-button">withdraw my data</button>' % re.escape(link)
    )


@pytest.mark.django_db
def test_an_expired_link_that_accepted_says_so_and_offers_only_withdrawal_from_that_page(participant, observer):
    """✨ As the observer's expired page does (the developer's 29 Oct hand check), naming the participant the coach
    agreed to coach, and giving the page's own address."""
    with time_machine.travel(ISSUED_AT, tick=False):
        link = issue_coach_link(participant)
        answer_as_coach(observer, link, "accept")

    with time_machine.travel(ISSUED_AT + timedelta(days=31), tick=False):
        opened = observer.get(link)

    page = opened.content.decode()
    assert opened.status_code == 410
    assert "This link has expired" in page
    assert f"including your agreement to be {name_shown_for(Response.objects.get().participant)}'s coach," in page
    assert f"from this page (http://testserver{link})" in page
    assert re.search(withdraw_in_the_sentence(link), page, re.S)
    assert re.search(r"can.t be undone, so only do it if you want your acceptance removed", page)
    assert "Withdraw my data" not in page
    assert 'name="commitment"' not in page
    assert "sam@example.com" not in page


@pytest.mark.django_db
def test_withdrawing_through_an_expired_link_deletes_the_coach_as_a_working_one_does(participant, observer):
    with time_machine.travel(ISSUED_AT, tick=False):
        link = issue_coach_link(participant)
        answer_as_coach(observer, link, "accept")

    with time_machine.travel(ISSUED_AT + timedelta(days=31), tick=False):
        assert withdraw_as_coach(observer, link).status_code == 200
        assert observer.get(link).status_code == 404

    assert not Contact.objects.filter(role=Contact.Role.COACH).exists()
    assert Response.objects.get().coach_withdrew


@pytest.mark.django_db
def test_the_coach_can_withdraw_while_the_participant_has_withdrawn_their_own_consent(participant, observer):
    """✨ Closing the coach's link never stops them taking back their consent, as it never stops an observer."""
    link = issue_coach_link(participant)
    answer_as_coach(observer, link, "accept")
    withdraw_consent(participant)

    assert withdraw_as_coach(observer, link).status_code == 200

    assert not Invitation.objects.exists()


def a_coach_who_withdrew(client, observer):  # noqa: F811
    """✨ The coach card's pathway, with Sam chosen, accepting on their link, then withdrawing."""
    client.post(f"/sections/{ONBOARDING}/complete/")
    link = link_shown(choose(client).content.decode())
    answer_as_coach(observer, link, "accept")
    assert withdraw_as_coach(observer, link).status_code == 200


def coach_checklist_shown(client):
    """✨ The coach checklist as the Walk with a coach page opens it."""
    return re.search(r'<form id="block-coach".*?</form>', shown(client, "walk-with-a-coach"), re.S).group(0)


@pytest.mark.django_db
def test_once_the_coach_withdraws_the_participant_is_told_on_every_visit_naming_nobody(
    signed_in_client, load_pathway, observer  # noqa: F811
):
    """✨ As after a decline: the coach page says the coach has withdrawn and leads with choosing someone else, and the
    hub's card tags it, however often they are opened; nothing names the coach, of whom nothing is kept (ADR 0024)."""
    load_pathway(with_a_coach_card())

    a_coach_who_withdrew(signed_in_client, observer)

    for _ in range(2):
        assert coach_card_tag(signed_in_client) == COACH_ANSWER_LABELS["withdrawn"]
        checklist = coach_checklist_shown(signed_in_client)
        assert 'data-coach-answer="withdrawn"' in checklist
        assert re.search(r'<button[^>]*name="step" value="restart" class="pill"', checklist)
        assert "Sam" not in checklist


@pytest.mark.django_db
def test_choosing_a_coach_after_a_withdrawal_ends_the_telling(signed_in_client, load_pathway, observer):  # noqa: F811
    """✨ The withdrawal is kept only until another coach is chosen: removing that one says nothing of it again."""
    load_pathway(with_a_coach_card())
    a_coach_who_withdrew(signed_in_client, observer)

    choose(signed_in_client, name="Jo")

    assert coach_card_tag(signed_in_client) == COACH_ANSWER_LABELS["waiting"]
    assert 'data-coach-answer="waiting"' in coach_checklist_shown(signed_in_client)
    signed_in_client.post("/coach/coach/", {"step": "remove"})
    assert "data-coach-answer" not in coach_checklist_shown(signed_in_client)
    assert coach_card_tag(signed_in_client) == LABELS[NOT_STARTED]


# Whose link


@pytest.mark.django_db
def test_another_participant_can_neither_issue_nor_revoke_the_coachs_link(participant, observer):
    link = issue_coach_link(participant)
    issue, revoke = coach_link_action(participant, "issue"), coach_link_action(participant, "revoke")

    someone_else = a_fresh_participant(participant, "someone@example.com")

    assert someone_else.post(issue).status_code == 404
    assert someone_else.post(revoke).status_code == 404
    assert observer.get(link).status_code == 200


# What the coach sees


@pytest.mark.django_db
def test_the_coachs_link_names_the_participant_and_offers_a_box_per_commitment(participant, observer):
    page = observer.get(issue_coach_link(participant)).content.decode()

    assert "participant" in text(page)
    for question_id in QUESTION_IDS:
        assert re.search(rf'<input[^>]*type="checkbox"[^>]*name="commitment"[^>]*value="{question_id}"', page)
