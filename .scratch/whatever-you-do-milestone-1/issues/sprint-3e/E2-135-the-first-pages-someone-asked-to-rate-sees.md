# 135: The first pages someone asked to rate a participant sees

**What to build:** "You've been invited" opens with four dense paragraphs in a box: "This isnt very appealing UX for the first thing the trusted contact sees". On the next page "Bookmark this link, it's yours" sits above the sort and "distracts from the UX" (feedback, "24-26 Nov feedback", images 61 and 62). Both get out of the way of the task without anyone being told less than they must be.

**Blocked by:** 139 (The privacy notice says the legal bases, the rights and the safeguards), H1, since the note is what an observer is told before answering

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Observers (ADR 0005); Legalities are parked, not forgotten

- [ ] The landing page opens with who is asking, what is asked and how long it takes, in a few lines, above the button
- [ ] What must be said before answering is still said before answering, in the form decided below, and nothing an observer is told today is lost from the privacy page
- [ ] The observer's own link is offered where decided below, and can still be copied at any time before and after sending
- [ ] The changed wording is in the wording changes document

**Context**

- The note was tidied in ticket 109 and set in paragraphs on 19 Nov; this is its third raising.
- The observer's own link replaces the one they were sent, which stops working once opened, so it is the only way back to an unfinished evaluation and, without a reminder email, to withdrawing.

## Decision Required

- **What stays on the first screen, and what moves behind "What happens to my answers?" or to the privacy page?** _To be answered by the content owner, checked against the legal advice (ticket 139)._ A suggestion: keep one short paragraph on what is kept and who sees it, and link the rest.
- **Where does the observer's own link go?** _To be answered by the developer._ Options: a single line under the sort ("Need to come back later? Copy your link"); only on leaving and on "Thank you"; or emailed to them, which sends an email they did not ask for.
