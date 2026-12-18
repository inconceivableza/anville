# 56: Before and after ratings

**What to build:** The participant sees their five opening ratings from Before we begin beside the same five asked again at the end, so they can see what has moved, on a page the finished hub links to. Split from ticket 22, which keeps the closing summary.

**Blocked by:** 137 (The end of the pathway congratulates), F2

**Status:** resolved

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Onboarding; Sections 4 and 5, closing

- [x] Once every section is complete, the finished hub links to a page showing each opening rating beside its closing rating, in the content owner's words; the page is refused until both sets are fixed
- [x] Every opening rating is paired with its closing rating rather than assuming four: the pathway has five, the faithful port keeps the prototype's four
- [x] Both sets of ratings are fixed once their section is complete, so the pairing shows answers that can no longer change
- [x] Each opening question is paired with the later question that has the same words, so no pairing is written down to drift; the page and its link are the pathway's to word (`presentation.finished.ratings`), which *Whatever You Do* does and the faithful port, having no ending of its own, does not

**Context**

- Settled on 18 Dec (the content owner, ticket 138): the two sets are shown side by side on a page of their own, reached from the finished hub by a link, "If you're interested, have a look at how you answered the questions about calling at the beginning and end of this process". Never before the closing ratings are answered, so the first set can't anchor the second (the content owner, 24–26 Nov).
- The closing ratings are in the last section, the letter's (Section 6 in *Whatever You Do*), not Section 5 as first written.
- The hackathon branch's "Where you started" card showed the strengths baseline rather than these ratings, and went (A1-49a).

**Built**

- Built on 18 Dec. A new pathway version: load the pathway again; rebuild the frontend.
- The page is at an address of its own and leads back to the hub until every counted section is complete, when both sets are fixed. A pair missing either answer is left out, and with no pair there is no link.
- A change from the ticket as first written: the pairing is by the question's own words, not a list in the document, and it goes in the one pathway that words an ending. The faithful port keeps the engine's "Nothing is waiting", so it has nowhere to link from.
- Tests (the build's choice, as the developer asked to proceed once a ticket's questions are answered): the finished hub links to each starting rating beside its closing one, a question asked once left out; nothing is shown or linked before everything is finished. Tried in Chromium at 1100px against a scratch database.
- Manual check: `docs/manual-checks.md`, "18 Dec: the starting and closing ratings side by side".

## Decision Required

None.
