# 134: A way back to Whatever You Do for the people asked

**What to build:** Someone asked to rate a participant ends on "Thank you" with nowhere to go, and a coach's page has "no obvious link to Whatever You Do itself" (feedback, "24-26 Nov feedback", images 63 and 65). Both get a link to the homepage, which gives context to people who never signed up.

**Blocked by:** None (can start immediately)

**Status:** resolved

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Observers (ADR 0005); Implementation Decisions › Coach

- [x] The observer's "Thank you" has a link to the homepage, and so does what they see after sending that they couldn't answer
- [x] The coach's page has a link to the homepage, before and after they answer
- [x] Each opens in a new tab, so the person's own link stays open, and neither puts their link's token in an address or a referrer the homepage could log
- [x] The new wording is in the wording changes document

**Context**

- Built on 18 Dec, as one line shared by the three pages. It sends no referrer, since the address the person is on holds their link's token.
- For a coach who has not answered it sits under the opening paragraph, before the commitments, as context for someone who has never seen the site. An observer is not offered it before they have sent, so nothing leads them away from answering; "You've been invited" is ticket 135's.
- Tests agreed with the developer (18 Dec): the observer's thanks, sent or couldn't answer, and the coach's page, before and after answering, each lead to the homepage in a new tab with no referrer; an observer still to answer is offered no such link.
- Manual check: `docs/manual-checks.md`, "18 Dec: the way on after choosing a coach, and the coach's way to the homepage" and "18 Dec: the observer's way to the homepage".

## Decision Required

None before building. The link's words ("Find out more about Whatever You Do", say) are the build's to propose and the content owner's to change on the wording changes document.
