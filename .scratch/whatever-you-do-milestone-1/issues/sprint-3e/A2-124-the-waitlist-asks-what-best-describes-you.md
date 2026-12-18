# 124: The waitlist asks what best describes you

**What to build:** Someone putting their church on the waitlist gives only an email address, which says nothing of how much say they have there (feedback, "24-26 Nov feedback", "Stay in touch"). Ask "What best describes you?": a member, a group or ministry leader, or a senior leader.

**Blocked by:** 111 (Stay in touch with a choice)

**Status:** resolved

**Handed over:** the church's website and a measure of its size, to 129

**Sprint:** 3e (built 1 Dec, before its ticket)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Sprint 3d: the code review and the 30 October feedback

- [x] The question shows under "Put my church on the waitlist" only while that is ticked, with or without JavaScript
- [x] It is required with the waitlist, refused beside the button, and neither asked for nor kept without it
- [x] The answer is kept on the sign-up; a repeat address gives one where none was kept and never replaces one (ADR 0027's note); the admin lists it, filters by it and exports it
- [x] The privacy page says what is kept and what it is used for, and the changed wording is in the wording changes document
- [ ] The waitlist also asks for the church's website and a measure of its size (… carried to 129)

**Context**

- Written after the build, on 18 Dec, from the commit `5a35261` on the branch `feedback-1-dec`. Needs `migrate`. The form's wording is version 3.
- Manual check: `docs/manual-checks.md`, "1 Dec: Go further, the waitlist's question and the sign-up page's email".

## Decision Required

None: built as asked. What is still open is ticket 129's.
