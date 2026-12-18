# 133: The way on after sending the coach's link

**What to build:** Once the participant has copied their coach's link, nothing says what to do next: "it isn't clear that what they really need to do next is hit 'back to the hub'" (feedback, "24-26 Nov feedback", image 66). The page leads on.

**Blocked by:** None (can start immediately)

**Status:** resolved

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Implementation Decisions › Coach

- [x] While the coach has been chosen and has not answered, the page says that there is nothing more to do here until they answer, and offers a clear press back to the hub below the link, as well as the one at the top
- [x] It shows with or without JavaScript, and whether or not the link has been copied
- [x] The new wording is in the wording changes document, for the content owner to change

**Context**

- Built on 18 Dec. The line shows while the coach's link works and is unanswered, which is from the moment the coach is saved, since saving makes the link (ticket 13c). It sits under the button row, which stays the link's own buttons (sprint 3c's fix-13 took "Back to the hub" out of that row, as the page's top button leads there; the content owner's feedback is that the top button was not enough).
- Tests agreed with the developer (18 Dec): the card leads back to the hub while the coach has not answered, and no longer does once they have. The older test that the chosen card holds no link to the hub now expects this one.
- Manual check: `docs/manual-checks.md`, "18 Dec: the way on after choosing a coach, and the coach's way to the homepage".

## Decision Required

None before building. The sentence and the button's words are the build's to propose and the content owner's to change on the wording changes document.
