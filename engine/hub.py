# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../LICENSE.md

"""✨ The hub: the engine's view of where a participant has got to.

A hub is derived from the pathway's sections and what the participant has answered and completed. None of
it is an authored block (CONTEXT.md), so an author cannot write a status, a lock or a next-step banner, and
cannot accidentally leave one out. Nothing here touches the database or a request: the same derivation
serves the hub page, the guard on a section page and the re-check when a section is completed.
"""

from typing import NamedTuple

from django.utils.html import escape, format_html
from django.utils.safestring import mark_safe

from engine.document.blocks import BLOCK_TYPES, ends_in_signpost_to, page_count, page_of, pages_of
from engine.document.gates import (
    clause_message,
    clause_passes,
    clauses_of,
    coach_answer,
    comparison_viewed,
    gate_passes,
    has_content,
    observers_count_key,
    opened_key,
    unmet,
    unmet_clauses,
    waiting_messages,
    waits_on_comparison,
    with_people_minimum,
)
from engine.document.photos import REQUIRED, Credit, CreditPart, on_pexels, on_unsplash
from engine.document.text import text_for

LOCKED = "locked"
NOT_STARTED = "not-started"
IN_PROGRESS = "in-progress"
COMPLETE = "complete"

# ✨ Engine wording, not authored content: an author writes gate messages, never a status.
LABELS = {
    LOCKED: "Locked",
    NOT_STARTED: "Not started",
    IN_PROGRESS: "In progress",
    COMPLETE: "Complete",
}


# ✨ Where the coach stands once they have withdrawn their acceptance (ADR 0024): no answer of theirs, since they are
# deleted as they withdraw, but what the participant's response keeps in their place until another coach is chosen.
COACH_WITHDREW = "withdrawn"

# ✨ The coach's answer as the coach's side card tags it (ticket 51b): "waiting" while a working link is unanswered.
COACH_ANSWER_LABELS = {
    "waiting": "Link issued",
    "accepted": "Accepted",
    "declined": "Declined",
    COACH_WITHDREW: "Withdrawn",
}


class CoachWaitWording(NamedTuple):
    """✨ What the engine says of a section waiting on the coach's acceptance, for one answer of the coach's: the
    next-step panel's `heading` and `sentence`, while nothing else is open."""

    heading: str
    sentence: str


# ✨ The sentence after a coach has declined.
CHOOSE_SOMEONE_ELSE = "Choose someone else to walk with you. {section} opens once they accept."

# ✨ Engine wording for a section waiting on the coach's acceptance (ADR 0019), by the coach's answer as the coach page
# tells it: "waiting" while a working link is unanswered, "declined", `COACH_WITHDREW` once a coach has taken back their
# acceptance (ADR 0024), naming nobody, since nothing of that coach is kept, or None with no working link (none made,
# expired unanswered, or revoked).
COACH_WAIT_WORDING = {
    "waiting": CoachWaitWording("Waiting on your coach to respond", "{section} opens once {coach} has accepted."),
    "declined": CoachWaitWording("{coach} has said no", CHOOSE_SOMEONE_ELSE),
    COACH_WITHDREW: CoachWaitWording(
        "Your coach has withdrawn",
        "They've withdrawn their agreement, so they're no longer your coach. Choose someone else to walk with you. "
        "{section} opens once your new coach accepts.",
    ),
    None: CoachWaitWording("Choose a coach", "{section} opens once your coach has accepted."),
}


def with_coach_answer(state, answer):
    """✨ The coach's section as its side card shows it: "Locked" while locked, the coach's answer while there is one or
    a working link awaits it (ticket 51b), and otherwise, with no coach, or their link revoked or expired unanswered,
    what it showed before any link was made, though the section stays complete (fix-2). "Declined" and "Withdrawn"
    take the locked and waiting look through `tone` (fix-18), as a count of people still needed does (fix-12); so does
    "Link issued", a link the coach has not answered (fix-20), while "Accepted" takes the lime of done, next step or
    not. Anything else keeps the look of its status."""
    if state.is_locked:
        return state
    state = state._replace(label=COACH_ANSWER_LABELS.get(answer, LABELS[NOT_STARTED]))
    if answer in ("waiting", "declined", COACH_WITHDREW):
        return state._replace(tone="waiting")
    return state._replace(tone="complete") if answer == "accepted" else state


# ✨ Engine wording for the hub's next step once a section waiting on answers has the minimum in (sprint-3c-r3-fix-14):
# its heading is the comparison signpost's own title, its button the comparison's press, and this the sentence between,
# with what the engine's wording calls the section at {section}.
COMPARISON_READY_SENTENCE = (
    "Enough of the people you invited have answered. See how they see you, then carry on with {section}."
)


class NextStepWording(NamedTuple):
    """✨ What the hub's next step says for a section that carries its own wording for it (ticket 49b), and `waiting`, what
    it says while the section's only open work waits on others' answers (ticket 68), with its placeholders, or None. A
    section may carry `waiting` alone, its heading and sentence then None (ticket 87)."""

    heading: str | None
    sentence: str | None
    waiting: str | None = None


class SectionState(NamedTuple):
    """✨ One section as the hub sees it. `is_next` marks the one section the hub points the participant at.
    `estimate` is the authored time it takes, or None once the section has been begun. `page` is the page of it
    the participant has reached, or the first once it is complete, which is where the hub leads. `part_of` is the
    section it is a part of, if any. `lock_note` says, while it is locked, what opens it. `number` is the authored number
    the hub shows beside it, if any, and `side_card` the authored sentence of a section the hub draws as a side card, or
    None for one it lists (ticket 49a), with `side_card_lead` the bold line above it, if it has one (ticket 95).
    `next_step` is the authored heading and sentence the hub's next step shows while
    this section is the next step, or None for a section without them (ticket 49b). `shows_status` is False for a part
    that is all its section's work, whose row shows no pill of its own: its section's says it (ticket 106).
    `explains_lock` marks the one locked section whose lock note the hub shows under it, not only on its "Locked"
    (`_explained`)."""

    id: str
    title: str
    status: str
    label: str
    is_next: bool = False
    estimate: str | None = None
    page: int = 1
    part_of: str | None = None
    lock_note: str | None = None
    number: str | None = None
    side_card: str | None = None
    side_card_lead: str | None = None
    next_step: NextStepWording | None = None
    tone: str | None = None
    shows_status: bool = True
    explains_lock: bool = False

    @property
    def is_locked(self):
        return self.status == LOCKED

    @property
    def look(self):
        """✨ The state a pill's colours follow (fix-12): the card's `tone` where its tag says something other than its
        status ("waiting", for a count of people still needed), otherwise its status."""
        return self.tone or self.status

    @property
    def called(self):
        """✨ What the engine's wording calls the section: "Section 3" for one numbered "03", as the pathway's own
        sentences call it, or its title for one without a number (tickets 65 and 68)."""
        return _called([(self.number, self.title)])

    def waiting_sentence(self, minimum):
        """✨ The sentence the hub's next step says while this section's only open work waits on others' answers (ticket
        68), as the section carries it, with what the engine's wording calls the section at {section} and the pathway's
        `minimum` number of observer answers at {minimum}; None for a section without one. Replaced as plain text, never
        through `format()`, as the lock note's {sections} is."""
        wording = self.next_step.waiting if self.next_step else None
        if wording is None:
            return None
        return wording.replace("{section}", self.called).replace("{minimum}", str(minimum))


def _called(numbered):
    """✨ What the engine's wording calls the sections given as (number, title): "Section 1" for one numbered "01",
    "Sections 1 and 2" for several all numbered, or else each by that or by its title for one without a number, joined
    ("Section 1 and Walk with a coach"). The one rule for both the hub's {section} and a lock note's (ticket 86)."""
    numbers = [number for number, _ in numbered if number and number.isdigit()]
    if len(numbered) > 1 and len(numbers) == len(numbered):
        return "Sections " + _joined_text([str(int(number)) for number in numbers])
    return _joined_text(
        [f"Section {int(number)}" if number and number.isdigit() else title for number, title in numbered]
    )


class OutlineEntry(NamedTuple):
    """✨ One section as the hub and the sidebar list it, with the parts of it the sidebar lists under it (ticket 41b;
    the hub listed them too until 1 Dec)."""

    section: SectionState
    parts: tuple


class CoachWait(NamedTuple):
    """✨ A section not yet opened whose opening conditions wait on the coach's acceptance (ADR 0019), and whether that
    is `only` what holds it shut, with the sections it requires done (ticket 65)."""

    section: SectionState
    only: bool

    def panel(self, answer, coach):
        """✨ The next-step panel's heading and sentence, as a `NextStepWording`, by the coach's `answer` as the coach
        page tells it, naming the `coach`."""
        wording = _coach_wait_wording(answer)
        return NextStepWording(
            wording.heading.format(coach=coach), wording.sentence.format(section=self.section.called, coach=coach)
        )


def _coach_wait_wording(answer):
    """✨ The engine's wording for the coach's `answer`, as `COACH_WAIT_WORDING` has it; an answer it lacks is said as
    no working link is."""
    return COACH_WAIT_WORDING.get(answer, COACH_WAIT_WORDING[None])


class Hub(NamedTuple):
    """✨ A participant's whole hub: their track's sections, the one to do next, how many of the sections it
    counts (`counted_sections`) are complete, out of `total`, and the first section waiting on the coach, as a
    `CoachWait`, if any. With no next step, `waiting_on_answers` is the first section passed over because it waits on
    other people's answers: its only open work waits on the comparison (ticket 68), or it is locked by nothing but
    observers yet to answer (ticket 106); or None."""

    sections: tuple
    next_step: SectionState | None
    complete: int
    total: int
    coach_wait: CoachWait | None = None
    waiting_on_answers: SectionState | None = None

    def outline(self):
        """✨ The sections as the hub and the sidebar list them, as `OutlineEntry`s, each with its parts.
        A part of a section outside the track is listed on its own. A side card is not listed: it is drawn beside the
        list (ticket 49a)."""
        listed = {state.id for state in self.sections if state.part_of is None}
        return [
            OutlineEntry(state, tuple(part for part in self.sections if part.part_of == state.id))
            for state in self.sections
            if state.part_of not in listed and state.side_card is None
        ]

    def side_cards(self):
        """✨ The sections the hub draws as side cards, in the document's order."""
        return [state for state in self.sections if state.side_card is not None]


def track_sections(document):
    """✨ The sections of the participant's track.

    Until a participant can choose a track (ticket 23), a track is the whole pathway. Everything that
    counts sections or blocks goes through here, so choosing a track later changes this function alone.
    """
    return document["content"]["sections"]


class WizardPhoto(NamedTuple):
    """✨ A photo a wizard's step is drawn beside: its `file`, in `frontend/img`, and its `credit`, a `Credit`, as the
    credits page lists it."""

    file: str
    credit: Credit


# ✨ The homepage's video, by its page on Pexels, and so of its stills, such as its poster (sprint-3d-r1-fix-5). The
# credits page lists it first among the site's.
HERO_VIDEO_CREDIT = on_pexels(
    "Video of a woman running through a field of wheat",
    "Marian Croitoru",
    "https://www.pexels.com/@marian-croitoru-2984359/",
    "https://www.pexels.com/video/healthy-light-landscape-nature-4524595/",
)

# ✨ The ratings step's photo's page on Wikimedia Commons (sprint-3d-r1-fix-5).
COMMONS_PAGE = (
    "https://commons.wikimedia.org/wiki/"
    "File:A_rock_band_in_Iran_-_Mortaz_Band_-_Canon_Photography-_Mostafa_Meraji_07.jpg"
)

# ✨ The wizard's photos, one for each step in order: in *Whatever You Do*, "About you", the reason, the ratings and the
# welcome, the fifth for a longer wizard. Changing a step's photo is changing its line here, with the file in
# `frontend/img`: the page and the credits page both read it. Its focal line, for where little of its height shows, is
# in the stylesheet, by the file's name (`--focal-line`, 1 Dec). They are static files, so the entry page shows one before
# consent, unlike the pathway's own photos. For now, the hackathon prototype's five (ticket 101) but for two
# (sprint-3d-r1-fix-5): the ratings step's, a photo from Wikimedia Commons, under CC BY-SA 4.0, so its credit is
# required and the file is as Commons gives it, unedited (the page may crop it for display); and the fifth, the homepage
# video's poster, in place of a photo whose source was never found. Not `hero-poster.jpg`: `frontend/img`'s is a still
# of the video, but `frontend/public`'s, of a forest, shadows it. Each credit is as traced to its page.
WIZARD_PHOTOS = (
    WizardPhoto(
        "facing-sun.jpg",
        on_unsplash(
            "Photograph of a figure facing the sun",
            "Andreas Rasmussen",
            "https://unsplash.com/@andreasdress",
            "https://unsplash.com/photos/woman-sitting-in-front-of-grassfield-VLYvYq4da-A",
        ),
    ),
    WizardPhoto(
        "grass.jpg",
        on_unsplash(
            "Photograph of grass",
            "Oliver Pacas",
            "https://unsplash.com/@oliverpacas",
            "https://unsplash.com/photos/person-holding-tall-grass-during-sunset-LGD8eV8ar4E",
        ),
    ),
    WizardPhoto(
        "musicians-in-wheat.jpg",
        Credit(
            REQUIRED,
            description="Photograph of a violinist and a bass guitarist playing in a field of wheat",
            title=CreditPart("A rock band in Iran - Mortaz Band - Canon Photography- Mostafa Meraji 07", COMMONS_PAGE),
            author=CreditPart("Mostafameraji", "https://commons.wikimedia.org/wiki/User:Mostafameraji"),
            source=CreditPart("Wikimedia Commons", COMMONS_PAGE),
            licence=CreditPart("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
        ),
    ),
    WizardPhoto(
        "notebook.jpg",
        on_unsplash(
            "Photograph of a notebook, a pen and a cup of coffee",
            "Andres Molina",
            "https://unsplash.com/@nomadicfitlust",
            "https://unsplash.com/photos/a-cup-of-coffee-and-a-notebook-on-a-table-8CGOX7oSMbI",
        ),
    ),
    WizardPhoto("hero-landscape-poster.jpg", HERO_VIDEO_CREDIT),
)


class WizardStep(NamedTuple):
    """✨ Where a wizard's page stands in its "Step N of M" counter: its `number`, out of `count`; and what the document
    has the step say, its verse, reference, word and heading (sprint-3c-r3-fix-7), or None."""

    number: int
    count: int
    authored: dict | None = None

    @property
    def photo(self):
        """✨ The `WizardPhoto` this step is drawn beside: each page's differs from the one before, and a wizard longer
        than the photos there are begins them again."""
        return WIZARD_PHOTOS[(self.number - 1) % len(WIZARD_PHOTOS)]

    @property
    def numbers(self):
        """✨ Every step's number, in order, as the counter's bar draws one mark for each."""
        return range(1, self.count + 1)


def wizard_step(sections, section, number):
    """✨ The step a wizard's page `number` is. The entry page (ADR 0021) comes before the first wizard of the track, as
    its step 1, so that wizard's pages are counted from 2; any later wizard counts its own pages alone."""
    first = _first_wizard(sections)
    before = 1 if first is not None and first["id"] == section["id"] else 0
    step = number + before
    authored = section.get("wizard_steps", [])
    return WizardStep(step, page_count(section) + before, authored[step - 1] if step <= len(authored) else None)


def entry_page_step(sections):
    """✨ The entry page's step: the one before the track's first wizard's page 1, or a step on its own for a track
    without a wizard."""
    first = _first_wizard(sections)
    return wizard_step(sections, first, 0) if first is not None else WizardStep(1, 1)


def _first_wizard(sections):
    """✨ The first section of these that the document marks as a wizard, or None."""
    return next((section for section in sections if section.get("wizard")), None)


def section_by_id(document, section_id):
    """✨ The section with this identifier within the participant's track, or None."""
    return next((section for section in track_sections(document) if section["id"] == section_id), None)


def open_blocks(section, answers, sections, up_to_page=1):
    """✨ The blocks of a section a participant has reached, and whether nothing in them holds the rest shut.

    A block that opens what follows it (a scripture reading) holds the rest of the section shut until it
    has been answered. A signpost marked `holds_what_follows` holds it shut until the linked section's gate
    passes, which is why the track's `sections` are needed. Pages after `up_to_page`, the page reached, are
    shut too. The server decides this on every request, so an activity a participant has not opened is
    neither in the page nor answerable: it is not reachable at all, rather than merely unseen.
    """
    sections_by_id = {other["id"]: other for other in sections}
    reached = []
    for block in (block for page in pages_of(section)[:up_to_page] for block in page):
        reached.append(block)
        if _holds_what_follows(block, answers, sections_by_id):
            return reached, False
    return reached, True


def page_reached(section, moved_past, answers, sections):
    """✨ The page of a section a participant has reached, from the pages they have moved past (`moved_past`, by
    section).

    Each page is reached only through every page ahead of it, and the last is as far as there is to go. A block
    holding the rest shut holds the pages after its own too, even once gone past: a participant who went on past a
    holding signpost, then made its section's gate fail again, is back on the signpost's page rather than on one with
    nothing.
    """
    last = page_count(section)
    moved_past = moved_past.get(section["id"], ())
    page = 1
    while page in moved_past and page < last:
        page += 1
    blocks, all_open = open_blocks(section, answers, sections, up_to_page=page)
    return page if all_open else page_of(section, blocks[-1]["id"])


def _holds_what_follows(block, answers, sections_by_id):
    if BLOCK_TYPES[block["type"]].opens_what_follows:
        return not has_content(answers.get(block["id"]))
    if block.get("holds_what_follows"):
        linked = sections_by_id.get(block["section"])
        return linked is None or not gate_passes(linked, answers)  # ✨ a signpost outside the track opens nothing
    return False


def block_ids_fixed_on_completion(section, answers):
    """✨ The blocks whose answers completing this section fixes: those the author marked `fixed_once_complete`
    that hold something. A marked block left unanswered is not fixed as a blank; it can still be answered, and is
    fixed the next time the section is completed.
    """
    return [
        block["id"]
        for block in section["blocks"]
        if block.get("fixed_once_complete") and has_content(answers.get(block["id"]))
    ]


def is_locked(section, completed, answers=None, sections=(), moved_past=None):
    """✨ Whether a section is still shut, because a section it requires has not been completed, because one of its
    opening conditions fails, or, for a part of a section in the track's `sections`, because the participant has not
    yet reached that section's signpost to it.

    A section the participant has already completed is never shut again, whatever happens to the sections
    it required. Otherwise the hub would show it as complete, link to it, and bounce them back here.
    """
    if section["id"] in completed:
        return False
    answers = answers or {}
    if not _requires_met(section, completed) or unmet_opening_notes(section, answers):
        return True
    return _waiting_on(section, completed, answers, sections, moved_past or {}) is not None


def _requires_met(section, completed):
    """✨ Whether every section this one requires is among those `completed`."""
    return set(section.get("requires", [])) <= set(completed)


def _has_opened(section, answers):
    """✨ Whether a section with opening conditions has opened, as stored the first time it did (ADR 0019)."""
    return has_content(answers.get(opened_key(section["id"])))


def unmet_opening_notes(section, answers, role="participant"):
    """✨ The authored message of each of a section's opening conditions that fails, in the order authored, said once
    each (ADR 0019), or none while they all pass. None fail once the section has opened, since that is stored and they
    are never asked again."""
    if _has_opened(section, answers):
        return []
    return unmet({"gate": section.get("opens_when", {})}, answers, role)


class WaitingOn(NamedTuple):
    """✨ What a part of a section waits on: that section, and the block in it holding the way to the part shut, if a
    block does (None while that section is locked, or its page with the signpost not yet reached)."""

    section: dict
    holding: dict | None


def _waiting_on(part, completed, answers, sections, moved_past):
    """✨ What a part of a section is shut by until the participant reaches it from that section, as a `WaitingOn`, or
    None once it is reached. The original prototype opens its Strengths assessment only from Section 1, once its
    passages are read (ticket 41b). A part whose section has no signpost to it opens with that section; one whose
    section is outside the track, such as the offline track's Strengths assessment without Section 1, by its own
    requirements alone."""
    parent = next((section for section in sections if section["id"] == part.get("part_of")), None)
    if parent is None:
        return None
    if is_locked(parent, completed, answers):
        return WaitingOn(parent, None)
    signpost = next(
        (block for block in parent["blocks"] if block["type"] == "section_signpost" and block["section"] == part["id"]),
        None,
    )
    if signpost is None:
        return None
    reached = page_reached(parent, moved_past, answers, sections)
    blocks, all_open = open_blocks(parent, answers, sections, up_to_page=reached)
    if signpost in blocks:
        return None
    return WaitingOn(parent, None if all_open else blocks[-1])


class Piece(NamedTuple):
    """✨ A stretch of a lock note's text, and whether a page draws it in italics, as it does each section title."""

    text: str
    italic: bool = False


def plain(text):
    """✨ A piece of a lock note drawn as it is."""
    return Piece(text)


def italic(text):
    """✨ A piece of a lock note drawn in italics: a section title it names (developer's call, 23 Oct)."""
    return Piece(text, italic=True)


class LockNote(str):
    """✨ What the hub says of a locked section (ticket 79), on its "Locked" (ticket 97), always built from `pieces`,
    each a `Piece` (ticket 86): plain text as a string, and, as a page draws it, each italic piece in italics."""

    def __new__(cls, pieces):
        note = super().__new__(cls, "".join(piece.text for piece in pieces))
        note.pieces = tuple(pieces)
        return note

    def __html__(self):
        return mark_safe(
            "".join(
                format_html("<em>{}</em>", piece.text) if piece.italic else escape(piece.text) for piece in self.pieces
            )
        )


# ✨ The engine's general lock note, for a section locked by what comes before it with nothing more to name.
GENERAL_LOCK_NOTE = "Complete what comes before this to open it."


def _lock_note(section, completed, answers, sections, moved_past, role, minimum=None):
    """✨ What the hub says of a locked section: the sections it requires still unfinished, and with them its
    opening conditions in the sentence it carries for that; once those sections are done, the message of each failing
    opening condition (ADR 0019); for a part waiting on its section, where it opens from and, while a reading there is
    unconfirmed, what opens it; otherwise the engine's general note. The opening conditions' wording says the pathway's
    `minimum` number of observer answers wherever it says {minimum} (hand check of 18 Nov)."""
    notes = unmet_opening_notes(section, answers, role)
    if not _requires_met(section, completed):
        named = _unfinished_named(section, completed, sections, role)
        with_sections = section.get("opens_when", {}).get("with_sections")
        if named and notes and with_sections:
            return LockNote(_filled(_with_minimum(text_for(with_sections, role), minimum), "{sections}", named))
        if not named:
            return LockNote([plain(GENERAL_LOCK_NOTE)])
        return LockNote([plain("Opens once you've "), *named, plain(".")])
    if notes:
        return LockNote(_opening_note(section, answers, sections, role, minimum))
    waiting = _waiting_on(section, completed, answers, sections, moved_past)
    if waiting is None:
        return LockNote([plain(GENERAL_LOCK_NOTE)])
    title = italic(text_for(waiting.section["title"], role))
    if waiting.holding is not None and BLOCK_TYPES[waiting.holding["type"]].opens_what_follows:
        return LockNote([plain("Opens from "), title, plain(", once you've read the passages.")])
    return LockNote([plain("Opens from "), title, plain(".")])


def _opening_note(section, answers, sections, role, minimum=None):
    """✨ What a section's failing opening conditions say, as a lock note's pieces: each authored message once, in the
    order authored (ADR 0019). Where a message says {title}, the title, in italics, of the section holding the block its
    condition reads, as Section 2's names *Five trusted voices*, where the people it waits on are invited (hand check
    of 18 Nov). A section outside the track is not named."""
    said = {}
    for clause in _failing_opening_clauses(section, answers):
        message = _opening_message(clause, role, minimum)
        holding = next((other for other in sections if _holds(other, clause["block"])), None)
        title = [italic(text_for(holding["title"], role))] if holding else []
        said.setdefault(message, _filled(message, "{title}", title))
    return [piece for index, note in enumerate(said.values()) for piece in [*([plain(" ")] if index else []), *note]]


def _opening_message(clause, role, minimum):
    """✨ An opening condition's message with the numbers it may say: {min}, the minimum its clause waits on, that is a
    `links_issued` clause's own (`clause_message`) or, for an `observers_answered` clause, the pathway's `minimum`
    number of observer answers (code review of 23 Nov); and {minimum}, that number, whatever the clause."""
    message = clause_message(clause, role)
    if clause["type"] == "observers_answered":
        message = message.replace("{min}", "{minimum}")
    return _with_minimum(message, minimum)


def _with_minimum(text, minimum):
    """✨ `text` with the pathway's `minimum` number of observer answers wherever it says {minimum}, or as written
    without one. Replaced as plain text, never through `format()`, so other braces stay."""
    return text if minimum is None else text.replace("{minimum}", str(minimum))


def _holds(section, block_id):
    """✨ Whether `section` holds the block `block_id`."""
    return any(block["id"] == block_id for block in section.get("blocks", ()))


def _unfinished_named(section, completed, sections, role):
    """✨ What is left in the sections a section requires that are not yet complete, as the lock note's pieces, or None.
    Each is named by its authored phrase for what finishing it takes (ticket 79), or else as "finished {title}", as the
    faithful port names its sections (ticket 52), in the order of its requirements; those next to each other sharing a
    phrase together, so none is moved ahead of a section between them (sprint 3b code review). A phrase's {min} is its
    section's own `links_issued` minimum, filled before they are grouped (ticket 81). A required section outside the
    track is not named."""
    by_id = {other["id"]: other for other in sections}
    runs = []
    for required in section.get("requires", []):
        other = by_id.get(required)
        if other is None or required in completed:
            continue
        if "to_finish" in other:
            phrase = with_people_minimum(text_for(other["to_finish"], role), clauses_of(other))
        else:
            phrase = "finished {title}"
        if runs and runs[-1][0] == phrase:
            runs[-1][1].append(other)
        else:
            runs.append((phrase, [other]))
    if not runs:
        return None
    return _joined([_named_by(phrase, group, role) for phrase, group in runs])


def _named_by(phrase, group, role):
    """✨ The pieces naming a `group` of sections sharing a `phrase`. In it, {section} is what the engine's wording calls
    them ("Sections 1 and 2"), and {title} their titles, in italics, as a section's title is wherever a note names it
    (developer's call, 23 Oct)."""
    titles = [text_for(other["title"], role) for other in group]
    called = _called([(other.get("number"), title) for other, title in zip(group, titles)])
    return _filled(phrase.replace("{section}", called), "{title}", _joined([[italic(title)] for title in titles]))


def _filled(text, placeholder, pieces):
    """✨ `text` as pieces, with `pieces` wherever it says `placeholder`. Replaced as plain text, never through
    `format()`, so an author's other braces stay as written."""
    filled = []
    for index, part in enumerate(text.split(placeholder)):
        if index:
            filled.extend(pieces)
        filled.append(plain(part))
    return filled


def _joined(items):
    """✨ Lists of pieces joined as the lock note joins what it names: "A, B and C"."""
    joined = []
    for index, item in enumerate(items):
        if index:
            joined.append(plain(" and " if index == len(items) - 1 else ", "))
        joined.extend(item)
    return joined


def _joined_text(words):
    """✨ `words` joined as `_joined` joins pieces, as plain text."""
    return "".join(piece.text for piece in _joined([[plain(word)] for word in words]))


def complete_sections(sections, answers, completed):
    """✨ The sections that are complete: those the participant completed, each part of a section whose gate passes, and
    each hub side card whose gate passes once it is open.

    A part has no completion of its own (ticket 41b), as the original prototype's Strengths assessment has none within
    Section 1, so it is complete exactly when its gate passes, worked out here rather than stored. A side card has nothing
    to press either (ticket 52): it is complete once it is open and its gate passes, and the caller stores that, so it
    stays complete when its links later expire or are revoked.
    """
    parts_done = {section["id"] for section in sections if "part_of" in section and gate_passes(section, answers)}
    done = set(completed) | parts_done
    cards_done = {
        section["id"]
        for section in sections
        if "side_card" in section and _requires_met(section, done) and gate_passes(section, answers)
    }
    return done | cards_done


def is_once_only_and_complete(section, completed):
    """✨ Whether a section is never seen again: a once-only section the participant has completed (ticket 69). It is
    left out of the hub, the sidebar and the count, and every way into it leads to the hub."""
    return bool(section.get("once_only")) and section["id"] in completed


def listed_sections(sections, completed):
    """✨ The sections the hub lists, given those complete as `complete_sections` works them out: all but a once-only
    section once complete. Progress counts these alone, or some of them (`counted_sections`)."""
    return [section for section in sections if not is_once_only_and_complete(section, completed)]


def counted_sections(sections, completed):
    """✨ The sections progress counts, on the hub and as an organisation's admins see it: of those listed, only the
    numbered ones in a pathway that numbers any, leaving out its parts, its side cards and its wizard (sprint 3c, ticket
    87); every one listed in a pathway that numbers none, as the faithful port."""
    listed = listed_sections(sections, completed)
    numbered = [section for section in listed if section.get("number")]
    return numbered or listed


def hub_for(sections, answers, completed, role="participant", moved_past=None, minimum=None):
    """✨ A participant's hub over one track's sections, less any once-only section once complete. `moved_past` holds,
    by section, the pages moved past; `minimum` is the pathway's minimum number of observer answers, which a lock note
    says wherever its wording says {minimum}, as the waiting sentence does."""
    moved_past = moved_past or {}
    completed = complete_sections(sections, answers, completed)
    listed = listed_sections(sections, completed)
    states = [_state(section, answers, completed, role, moved_past, sections, minimum) for section in listed]
    blocks = {block["id"]: block for section in sections for block in section["blocks"]}
    open_states = [state for state in states if state.status in (NOT_STARTED, IN_PROGRESS)]
    waiting = {
        state.id
        for state, section in zip(states, listed)
        if (
            state.status in (NOT_STARTED, IN_PROGRESS)
            and _waits_only_on_comparison(section, answers, blocks)
            and not _nobody_left_to_wait_for(answers, blocks)
        )
        or (state.is_locked and _shut_only_by_answers(section, answers, completed, sections, moved_past))
    }
    next_step = next((state for state in open_states if state.id not in waiting), None)
    explained = _explained(states, waiting)
    states = [state._replace(is_next=state is next_step, explains_lock=state.id == explained) for state in states]
    waiting_on_answers = next((state for state in states if state.id in waiting), None)
    coach_wait = next(
        (
            CoachWait(
                state,
                only=_requires_met(section, completed)
                and _waiting_on(section, completed, answers, sections, moved_past) is None,
            )
            for section, state in zip(listed, states)
            if state.is_locked and _waits_on_coach(section, answers)
        ),
        None,
    )
    counted = {section["id"] for section in counted_sections(sections, completed)}
    return Hub(
        sections=tuple(states),
        next_step=next((state for state in states if state.is_next), None),
        complete=sum(1 for state in states if state.id in counted and state.status == COMPLETE),
        total=len(counted),
        coach_wait=coach_wait,
        waiting_on_answers=None if next_step is not None else waiting_on_answers,
    )


def _explained(states, waiting):
    """✨ The section whose lock note the hub shows under it, not only on its "Locked", or None (hand check of 18 Nov).
    While a section listed is open with work the participant can do, it is where to go next, and the notes of those
    locked can wait on "Locked" (ticket 97). Once every one is finished, locked, or open with nothing but other
    people's answers to wait for (`waiting`), the first locked one is what the participant is waiting on, and its note
    says what opens it, from the pathway's own requirements and opening conditions: people invited answering, a coach
    accepting, a side card to finish. Side cards are drawn beside the list, not in it, so one left to do does not hold
    the note back; the note names it where it is what is needed. A part is explained by its section's note."""
    listed = [state for state in states if state.side_card is None]
    if any(state.status in (NOT_STARTED, IN_PROGRESS) and state.id not in waiting for state in listed):
        return None
    sections = {state.id for state in listed if state.part_of is None}
    explained = (state for state in listed if state.is_locked and state.lock_note and state.part_of not in sections)
    return next((state.id for state in explained), None)


def _waits_only_on_comparison(section, answers, blocks):
    """✨ Whether a section's only open work waits on other people: something holds it, a block of its own waiting on the
    comparison (ticket 68) or a clause of its gate still unmet, and every such clause names a block waiting so, as
    *Whatever You Do*'s Section 2, with no gate, is held by its first workbook (ticket 87). The hub's next step passes
    over it (ADR 0019)."""
    clauses = unmet_clauses(section, answers)
    if not clauses and not waiting_messages(section, answers):
        return False
    return all(waits_on_comparison(blocks.get(clause["block"], {}), answers) for clause in clauses)


def _nobody_left_to_wait_for(answers, blocks):
    """✨ Whether a section waiting on its comparison should be the next step all the same (ticket 131; the developer,
    18 Dec): every row a contact list asks to be filled has an answer, so nobody more is expected and looking loses
    nothing; and, where the pathway has a coach step, a coach has been asked, since asking one comes first. Until
    both, the next step passes over it, so nobody is hurried into a look that freezes the answers (ADR 0019)."""
    from engine.document.contacts import rows_to_fill  # ✨ here, as that module reads this one's statuses

    lists = [block for block in blocks.values() if block["type"] == "contact_list"]
    coaches = [block for block in blocks.values() if block["type"] == "coach_checklist"]
    all_in = any(answers.get(observers_count_key(block["id"]), 0) >= rows_to_fill(block) for block in lists)
    return all_in and all(coach_answer(answers, block["id"]) is not None for block in coaches)


def _shut_only_by_answers(section, answers, completed, sections, moved_past):
    """✨ Whether a section waits on nothing but observers yet to answer (ticket 106): the sections it requires are done,
    it is no part still waiting on its section, and each of its opening conditions that fails is `observers_answered`,
    as *Whatever You Do*'s Section 2's is. The hub's next step passes over it, as over a section whose only open work
    waits on the comparison (ADR 0019)."""
    failing = _failing_opening_clauses(section, answers)
    return (
        bool(failing)
        and all(clause["type"] == "observers_answered" for clause in failing)
        and _requires_met(section, completed)
        and _waiting_on(section, completed, answers, sections, moved_past) is None
    )


def _waits_on_coach(section, answers):
    """✨ Whether a section not yet opened has a `coach_accepted` opening condition that fails (ADR 0019)."""
    return any(clause["type"] == "coach_accepted" for clause in _failing_opening_clauses(section, answers))


def _failing_opening_clauses(section, answers):
    """✨ The opening conditions of a section not yet opened that fail, in the order authored; none once it has opened,
    since that is stored and they are never asked again (ADR 0019)."""
    if _has_opened(section, answers):
        return []
    clauses = section.get("opens_when", {}).get("clauses", [])
    return [clause for clause in clauses if not clause_passes(clause, answers)]


def _state(section, answers, completed, role, moved_past, sections, minimum=None):
    status = _status(section, answers, completed, sections, moved_past)
    return SectionState(
        id=section["id"],
        title=text_for(section["title"], role),
        status=status,
        label=LABELS[status],
        estimate=_estimate(section, status, role),
        # ✨ A completed section is reopened to reread, so from its start rather than where it was left (ticket 41e).
        page=1 if status == COMPLETE else page_reached(section, moved_past, answers, sections),
        part_of=section.get("part_of"),
        lock_note=(
            _lock_note(section, completed, answers, sections, moved_past, role, minimum) if status == LOCKED else None
        ),
        number=section.get("number"),
        side_card=text_for(section["side_card"]["sentence"], role) if "side_card" in section else None,
        side_card_lead=text_for(section["side_card"]["lead"], role) if "lead" in section.get("side_card", {}) else None,
        next_step=_next_step_wording(section, role),
        shows_status=not _is_all_its_sections_work(section, sections),
    )


def _is_all_its_sections_work(part, sections):
    """✨ Whether a part of a section is all that section asks, as `works_through_its_parts` says of the section."""
    parent = next((section for section in sections if section["id"] == part.get("part_of")), None)
    return parent is not None and works_through_its_parts(parent, sections)


def works_through_its_parts(section, sections):
    """✨ Whether a section's work is all in its parts among `sections`: it has one, and none of its own blocks takes an
    answer, as *Whatever You Do*'s Section 1, whose strengths evaluation is all it asks (ticket 106). Its parts then
    show no status of their own on the hub and in the sidebar, the section's saying it, and its finish waits for them
    (`finish_waits`). The faithful port's Section 1, with a reading to confirm and a summary to write, is not one."""
    has_parts = any(other.get("part_of") == section["id"] for other in sections)
    return has_parts and not _interactive_blocks(section)


def completes_with_its_evaluation(section, sections):
    """✨ The sort whose evaluation completes `section` as it ends, with no press (ticket 119), or None. A section whose
    work is all in its parts (`works_through_its_parts`) and that ends in its signpost to one of them, as *Whatever You
    Do*'s Section 1 ends in the strengths evaluation, has nothing left to do once that part's last block, a sort, is
    done: the sort in and every tie-break pair answered or skipped. Its finish was only a press saying so, so it is
    stored then, and its label becomes a way on to the hub's next step. The faithful port's Section 1, with work of its
    own, keeps its press."""
    if not works_through_its_parts(section, sections):
        return None
    part = next(
        (other for other in sections if other.get("part_of") == section["id"] and ends_in_signpost_to(section, other)),
        None,
    )
    ending = part["blocks"][-1] if part is not None and part["blocks"] else None
    return ending["id"] if ending is not None and BLOCK_TYPES[ending["type"]].scored else None


def finish_waits(section, sections, completed):
    """✨ Whether a section's finish is not offered yet: its work is all in its parts (`works_through_its_parts`) and one
    of them is not complete, so there is nothing yet to finish (ticket 106). It is not there at all, rather than greyed
    or refused (sprint 3c), the section's page still saying what to do."""
    if not works_through_its_parts(section, sections):
        return False
    return any(other.get("part_of") == section["id"] and other["id"] not in completed for other in sections)


def _next_step_wording(section, role):
    """✨ The heading and sentence the section carries for when it is the next step, each None for a section carrying
    only its `waiting` sentence (ticket 87), or None."""
    if "next_step" not in section:
        return None
    wording = {field: text_for(text, role) for field, text in section["next_step"].items()}
    return NextStepWording(wording.get("heading"), wording.get("sentence"), wording.get("waiting"))


def _estimate(section, status, role):
    """✨ How long the section takes, said only until the participant has begun it, after which it no longer holds."""
    if "estimate" not in section or status not in (LOCKED, NOT_STARTED):
        return None
    return text_for(section["estimate"], role)


def _status(section, answers, completed, sections, moved_past):
    if section["id"] in completed:
        return COMPLETE  # ✨ completing is the participant's own act, so it outlasts any later change
    if is_locked(section, completed, answers, sections, moved_past):
        return LOCKED
    # ✨ A section's own blocks and its parts' count, so a section whose own blocks take no answer is in progress once
    # its part is begun (ticket 87), and so does a comparison signpost once it reads "Viewed" (fix-24).
    parts = [other for other in sections if other.get("part_of") == section["id"]]
    if any(has_content(answers.get(block["id"])) for other in (section, *parts) for block in _interactive_blocks(other)):
        return IN_PROGRESS
    blocks = [block for other in (section, *parts) for block in other["blocks"]]
    if any(comparison_viewed(answers, block["sort"]) for block in blocks if block["type"] == "comparison_signpost"):
        return IN_PROGRESS
    return NOT_STARTED


def _interactive_blocks(section):
    """✨ The section's own blocks the participant does something with. Progress counts these and no others."""
    return [block for block in section["blocks"] if BLOCK_TYPES[block["type"]].is_interactive]
