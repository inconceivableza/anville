# 131: The hub's next step once enough people have answered

**What to build:** With three people's answers in, the hub's next step still reads "Walk with a coach", and once the coach has accepted it reads "The shape of your life", while "Your gifts, seen together" sits ready below (feedback, "24-26 Nov feedback", images 64 and 67: "it should be telling me 'your gifts seen together' is next surely?"). The Five trusted voices card then says "All answers received", which "discourages the asking for more than 3 people".

**Blocked by:** 128 (The hub lists sections alone), C1

**Status:** resolved

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Engine: sections, tracks, gates, progress; Observers (ADR 0005)

- [x] The hub's next step follows the order decided below once Section 2 is open, on the hub, at Section 1's end and in the sidebar alike
- [x] The press that looks at the comparison still shows the warning that no answers are added afterwards, wherever the next step offers it (ADR 0017)
- [x] The voices card's pill no longer suggests that asking is over while more people could still be invited, in the wording decided below
- [x] The changed wording is in the wording changes document, and ticket 128's line there, "The next step offers the comparison only when nothing else comes first", is corrected

**Context**

- Today a section that waits only on its comparison is passed over for the next step while anything else is open, so walking with a coach and Section 3 both come first. That is how it was built, and the wording changes document says so under 1 December.
- "All answers received" shows when everyone invited has replied; "Enough answers received" when the minimum is met and some have not.

**Built**

- Built on 18 Dec, once the decisions below were answered. No pathway change.
- The rule: a section whose only open work waits on its comparison is still passed over for the next step, unless every row its contact list asks to be filled has an answer (five in *Whatever You Do*) and, where the pathway has a coach step, a coach has been asked. So with no coach asked the next step is "Walk with a coach"; with a coach asked and five answers in, it is "Your gifts, seen together", ahead of Section 3; with three or four in, it is as before.
- "Five" is read from the list (the rows needed and optional), not written into the engine, and "asked" is a coach with a link, answered or not.
- The pill reads "N answers received", N being those who answered, wherever it read "All answers received", with the line "You can still invite more people." It still shows only once everyone with a working link has answered or declined.
- The warning that no answers are added once you look is unchanged, on Section 2's card and under the next step's press.
- Tests (the build's choice): the next step with five answers and a coach asked; with five and none asked; with three; the pill's count and line.
- Manual check: `docs/manual-checks.md`, "18 Dec: the hub's next step and the voices card once answers are in".

## Decision Required

- **The order, when both are open: the comparison first, or the coach first?** "Walk with a coach" should be the highlighted next step if one hasn't been invited.
- **Once the coach has accepted and the comparison is ready, is "Your gifts, seen together" the next step ahead of "The shape of your life"?** Yes, if there are 5 responses
- **The pill's wording when everyone invited has answered but more could be invited:** "$n answers received",  with a line "You can still invite more people."
