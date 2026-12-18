# 128: The hub lists sections alone

**What to build:** The rows under Sections 1 and 2, "Strengths evaluation" and "How others see you", were cluttered and added little (feedback, "24-26 Nov feedback", images 57 and 59). Each section is one row, as the others are.

**Blocked by:** 106 (Sections 1 and 2 on the hub and their pages)

**Status:** resolved

**Sprint:** 3e (built 1 Dec, before its ticket)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Engine: sections, tracks, gates, progress

- [x] The hub's list has no row under a section; "Your pathway" still lists the evaluation and the comparison
- [x] The evaluation, its results and the comparison are each still reached: from their section's page, the hub's next step and the sidebar
- [x] After a retake, the hub's next step and the sidebar still lead to the sort, and the warning before answer collection freezes still shows where it did
- [x] It is the engine's hub, so the faithful port loses its row too (note on ADR 0017)
- [x] The change is in the wording changes document

**Context**

- Written after the build, on 18 Dec, from the commit `cdf0673` on the branch `feedback-1-dec`, whose message lists what was checked before the rows went.
- From the hub's list, the evaluation, the results and the comparison are each one click further than before. "About 7 minutes" no longer shows beside Section 1.
- Manual check: `docs/manual-checks.md`, "1 Dec: the hub lists sections alone".

## Decision Required

None. What the hub's next step offers first is ticket 131's.
