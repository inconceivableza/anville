# 143: Section 3 opens without waiting for the coach, and later sections say the coach is still awaited

**What to build:** Section 3 stays locked until the participant's coach has accepted (ADR 0019). The content owner, asked whether that is still right: "This shouldn't be enforced, but any section from 3 onwards should contain a reminder that you're still waiting for the coach to connect" (ticket 138, 18 Dec). The lock goes, and a reminder takes its place.

**Blocked by:** None for the decision; 131 (The hub's next step once enough people have answered), C2, touches the same hub wording

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Engine: sections, tracks, gates, progress; Implementation Decisions › Coach

- [ ] No section waits on the coach's acceptance to open: Section 3 opens as Section 1 is finished, and the hub's coach wait panel and the lock notes that speak of the coach go
- [ ] From Section 3 onwards, while a coach has not accepted (none chosen, waiting, declined or withdrawn), the reminder shows where decided below, saying where the coach stands and leading to Walk with a coach
- [ ] Once a coach has accepted, no reminder shows
- [ ] A participant who started before this keeps the pathway version they started on, as for every change to what opens a section
- [ ] An ADR records it, superseding ADR 0019's coach condition; the changed wording is in the wording changes document

**Context**

- Today (ADR 0019, ticket 64): Section 3 has an opening condition, the coach's acceptance, and while it is the only thing waited on the hub's next step says so.
- The workbooks from Section 2 onwards include conversations with the coach, so a participant without one can read ahead but not do those parts.

## Decision Required

- **Where does the reminder show?** _To be answered by the content owner. Options, as asked for:_
  1. **At the top of each section's page from 3 onwards**, a quiet amber line above the workbook: "Your coach hasn't accepted yet. You can read ahead, but the conversations in this workbook need them. [Walk with a coach →]". Seen exactly where the coach is needed. (Suggested.)
  2. **On the hub only**, as a line under each of Sections 3 to 6 in the list. Seen before opening a section, but not once inside it.
  3. **Both**: the hub line and the section's own.
  4. **Beside each finish button**, "You've finished this section without a coach's conversations: …". Seen late, as a check before moving on.
- **Its words for each case** (no coach chosen; waiting for an answer; the coach declined or withdrew): _To be written or approved by the content owner._
- **Does Section 2's workbook, which also has a conversation with the coach, show it too?** _To be answered by the content owner._ ("From 3 onwards" as answered.)
