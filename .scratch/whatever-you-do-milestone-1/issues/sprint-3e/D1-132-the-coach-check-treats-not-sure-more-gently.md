# 132: The coach check treats "not sure" more gently

**What to build:** A few "not sure" answers about a possible coach gave "Try someone else", which "feels a bit too directive an answer for just 'not sure'", with no way to choose the person anyway (feedback, "24-26 Nov feedback", image 60). "Not sure" on whether they share the faith should still stop; other "not sure" answers should get a more neutral response, and an amber result should let the participant go ahead.

**Blocked by:** None (can start immediately)

**Status:** resolved

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Implementation Decisions › Coach

- [x] The check's result follows the rule decided below, worked out from which questions the pathway marks critical, in both pathways or in *Whatever You Do* alone as decided
- [x] A result that is not a stop lets the participant choose the person anyway, after showing which answers gave pause and why
- [x] A stop still offers no way to choose the person
- [x] The result's new heading and sentences are in the wording changes document

**Context**

- Today: any No to a critical question, two or more Nos, or three or more answers that are not Yes, stops ("Try someone else"). Any other answer that is not Yes asks for a second thought, which can be overridden; all Yes proceeds. The screenshot is three "not sure" answers, none of them critical.
- The rule is the coach-selection prototype's, so a change departs from it; the faithful port keeps the prototype's unless decided otherwise.

**Built**

- Built on 18 Dec, once the decisions below were answered. A new pathway version: load the pathway again.
- The rule, as built: a No to a critical question, "Not sure" to the faith question, two or more Nos, or four or more answers that are not Yes, stop; anything else short of all Yes is the second thought, which can be gone past. One No with up to two "Not sure" is therefore amber, and with three is red.
- It is the document's to set: a checklist may raise the doubts it allows (`most_doubts`) and mark a question whose "Not sure" stops (`stops_if_unsure`), and may word the second thought itself. One that sets none, as the faithful port, keeps the prototype's rule and words.
- The authored sentence speaks of "the answers above", so the answers that gave pause are listed before it.
- Tests agreed with the developer (18 Dec): each verdict of the new rule; a second thought can be gone past and a stop cannot; a checklist that sets no rule keeps the prototype's.
- Manual check: `docs/manual-checks.md`, "18 Dec: a few "not sure" answers are a second thought". Not tried in a browser: it needs the pathway loaded again into the developer's own database.

## Decision Required

- **What stops ("red")?** Any No or "not sure" to a critical question, or two or more Nos. Are they a genuine practicing Christian is the only critical question where a Not sure should produce Red
- **Do any number of "not sure" answers to the other questions stay amber?** One non-critical No, or 3 "not sure"s. Clarified (the developer, 18 Dec): four or more answers that aren't Yes are red.
- **The amber result's wording, in place of "Try someone else":**˜ "This may be worth a second thought", text "The answers above indicate it's worth thinking about whether this person is a suitable potential coach for you", then buttons "Choose [name] anyway" and "Think about someone else".
- **Does the faithful port change too?** No.
