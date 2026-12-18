# 144: The few answers kept for analysis, with the participant's consent

**What to build:** The content owner wants to see how the course is working (ticket 138, 18 Dec): each participant's starting and closing ratings, how long they took from start to finish, how many of the people they asked gave feedback, declined or said they hadn't seen enough, and whether a coach accepted. It rests on consent (ticket 139, the developer, 18 Dec): a switch at the bottom of the rating screens, which the participant can turn off.

**Blocked by:** 139 (The privacy notice says the legal bases, the rights and the safeguards), H1, for the notice's words; the decisions below

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten; Participants, access and consent (ADR 0004)

- [x] The starting ratings' page and the closing ratings' page each end with two presses, one sharing its ratings for analysis and one not, in the wording decided below; which was pressed is recorded for that screen with when, a press that says neither sharing nothing, and "Your consent" can stop the sharing afterwards
- [ ] The people who run the service can copy out, for participants whose switch is on and no others, one row each: the five starting and five closing ratings, the days from start to finish, the counts of people who answered, declined and said they hadn't seen enough, and whether a coach accepted, with no name, address or other answer
- [ ] Turning the switch off takes the participant out of the next copy; pausing or withdrawing consent does too
- [ ] The privacy notice and the consent text say what is analysed, on what basis and how to stop it, the consent version is raised, and the DPIA (ticket 141) covers it
- [ ] An ADR records it; the wording is in the wording changes document

**Context**

- Nothing is analysed or copied out today but the "Stay in touch" list.
- "Declined" and "hadn't seen enough" are today one thing: someone who puts every card in "Haven't seen this" is counted as having declined (ticket 120). The copy can give that one count, and those who never replied as another.
- Ratings are about the participant's faith and sense of calling, so special category data: explicit consent (Article 9(2)(a)).

**Built so far**

- Built on 18 Dec: the two presses, on any section whose document says its finish shares ratings (`shares_ratings`), which *Whatever You Do*'s Before we begin and letter sections do; the choice kept on the response by section (`Response.ratings_shared`); "Stop sharing my ratings" on "Your consent"; and the privacy notice's point on it. Needs `migrate`; a new pathway version; rebuild the frontend.
- The consent version stays at 4: this consent is its own, given on its own screens.
- The seal's line says the letter is "no longer visible to you until the date you picked, when we'll email you that it's ready to open", not "until it is sent to you", since the letter is never sent; flagged on the wording changes document.
- Still open: the copy-out itself (the second and third criteria), which waits on who may take it and in what form, below; the DPIA; an ADR once those are settled.
- Tests (the build's choice): the page ends with both presses and no other finish; only "Save my answers" shares, every other press or none keeping them private; sharing can be stopped from "Your consent" and is offered only while something is shared.
- Manual check: `docs/manual-checks.md`, "18 Dec: rating screens end with two buttons".

## Decision Required

- **Does the switch start on or off?** Answered (the developer, 18 Dec): there is no switch. Each rating screen ends with two buttons under the line "Sharing these ratings with Whatever You Do is done anonymously and allows us to report on how effective the process is": "Save my answers privately" keeps the ratings out of analysis, and "Save my answers" allows it and counts as the participant's consent. On the closing screen a line above says that saving also seals the letter, so neither button need say so. Built on 18 Dec. _For the adviser:_ whether a choice between two buttons, the plainer-named one consenting, is consent clearly enough given, since the one that shares is the more prominent.
- **The switch's words:** Answered, as above.
- **Who may copy the list out, and where:** _To be answered by the content owner._ Suggested: the admin's export, as for "Stay in touch", for those who can sign in there.
- **Is a row ever tied back to a person?** _To be answered by the content owner._ Suggested: no; no name, address or account id in the copy.
- **Does it start counting for people already part-way, or only for new participants?** _To be answered by the developer._
