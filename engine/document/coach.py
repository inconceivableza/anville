# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ The coach checklist's outcome rule, and what its forms send, as the content owner's mock-up sets them out.

The questions, which of them are critical and why each matters are authored in the pathway document; turning
the answers into an outcome is the engine's (ADR 0003). Nothing here is kept: the answers are opinions about
another person, and are only ever read from a form and worked out again. Only the coach finally chosen, a name
alone (ADR 0022), is kept, and as a contact. The coach is then asked, through their link, to commit to the same
questions as first-person promises; of that, only whether they accepted or declined is kept (ticket 13c).
"""

from dataclasses import dataclass, field

from django.contrib.humanize.templatetags.humanize import apnumber

from engine.document.answers import AnswerRefused
from engine.document.contacts import NAME_MAX_LENGTH

# ✨ Yes, Not sure and No, as each answer is sent.
ANSWERS = ("yes", "maybe", "no")
# ✨ The most answers other than Yes, unless the checklist sets its own (`most_doubts`), and the most Nos, that still
# leave room for a second thought.
MOST_DOUBTS = 2
MOST_NOS = 1


@dataclass(frozen=True)
class Outcome:
    """✨ "proceed", "confirm" (a second thought) or "stop", and the questions not answered Yes, in authored order.

    `critical_no` says whether a No to a critical question is among them, which the stop screen words apart.
    """

    verdict: str
    flagged: list
    critical_no: bool = field(default=False, compare=False)


def checklist_outcome(questions, answers, most_doubts=MOST_DOUBTS):
    """✨ Any critical No, two or more Nos, or more answers that are not Yes than `most_doubts` stop; any other
    answer that is not Yes asks for a second thought, which the participant may go past; all Yes proceeds. A question
    is soft unless marked critical.

    The prototype's rule, which a checklist keeps unless it says otherwise, allows two doubts, and "Not sure" alone
    never stops. A checklist may allow more (`most_doubts`), and may mark a question whose "Not sure" stops as its No
    does (`stops_if_unsure`), as *Whatever You Do* does for three doubts and the faith question (ticket 132)."""
    flagged = [question["id"] for question in questions if answers[question["id"]] != "yes"]
    nos = [question for question in questions if answers[question["id"]] == "no"]
    critical_no = any(question.get("critical", False) for question in nos)
    unsure_of_what_must_be_sure = any(
        question.get("stops_if_unsure", False) and answers[question["id"]] == "maybe" for question in questions
    )
    if critical_no or unsure_of_what_must_be_sure or len(nos) > MOST_NOS or len(flagged) > most_doubts:
        return Outcome("stop", flagged, critical_no)
    return Outcome("confirm" if flagged else "proceed", flagged)


def asked_in_a_sentence(question):
    """✨ A checklist question as it reads completing "Do you think <name>…" in one sentence: its first letter
    lowered."""
    return question[:1].lower() + question[1:]


def checklist_answers(questions, posted):
    """✨ Whatever answers a form holds so far, by question, leaving out anything that is not Yes, Not sure or No."""
    answers = {question["id"]: posted.get(f"answer-{question['id']}") for question in questions}
    return {question_id: value for question_id, value in answers.items() if value in ANSWERS}


def checklist_answers_from_form(questions, posted):
    """✨ Every question's answer, by question, or AnswerRefused if any is missing or not one of the three."""
    answers = checklist_answers(questions, posted)
    if len(answers) < len(questions):
        raise AnswerRefused(f"Answer all {apnumber(len(questions))} questions to continue.")
    return answers


def candidate_name_from_form(posted):
    """✨ The candidate's first name, trimmed, or AnswerRefused. Held to a contact's length, since the chosen one
    becomes the coach's contact."""
    name = (posted.get("name") or "").strip()
    if not name:
        raise AnswerRefused("Add their first name to continue.")
    if len(name) > NAME_MAX_LENGTH:
        raise AnswerRefused("That name is too long.")
    return name


def coach_from_form(posted):
    """✨ The chosen coach as {"name", "email"}, or AnswerRefused naming the field at fault. Held to a contact's rules,
    and only once the participant ticks that they have spoken to them; the tick itself is not kept. A coach is a name
    alone (ADR 0022): the system sends the coach nothing, so their email is always "", whatever a form sends."""
    try:
        name = candidate_name_from_form(posted)
    except AnswerRefused as refused:
        raise AnswerRefused(str(refused), field="name") from None
    if not coach_confirmed(posted):
        raise AnswerRefused("Tick the box to confirm you've spoken to them.", field="confirmed")
    return {"name": name, "email": ""}


def commitments(questions):
    """✨ The questions a coach is asked to commit to: those with a first-person promise authored, in order."""
    return [question for question in questions if question.get("commitment")]


def coach_answer_from_form(questions, posted):
    """✨ "accepted" or "declined", as the coach's form sends it, or AnswerRefused. Accepting needs every commitment
    ticked; declining is always open. Which boxes were ticked goes no further than this."""
    answer = posted.get("answer")
    if answer == "decline":
        return "declined"
    if answer != "accept":
        raise AnswerRefused("Accept or decline to answer.")
    ticked = set(posted.getlist("commitment"))
    if any(question["id"] not in ticked for question in commitments(questions)):
        count = apnumber(len(commitments(questions)))
        raise AnswerRefused(f"Tick all {count} to accept. If you can't commit to all of them, that's a good answer too.")
    return "accepted"


def coach_confirmed(posted):
    """✨ Whether a form ticked the box saying the participant has spoken to the coach."""
    return bool(posted.get("confirmed"))
