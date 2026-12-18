# 129: The waitlist asks for the church's website and size

**What to build:** Beside what best describes them (ticket 124), someone putting their church on the waitlist is asked for the church's website "and perhaps some measure of size" (feedback, "24-26 Nov feedback", "Stay in touch"), so the content owner can judge each church on the list.

**Blocked by:** 124 (The waitlist asks what best describes you), A2

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Sprint 3d: the code review and the 30 October feedback

- [ ] With "Put my church on the waitlist" ticked, the box asks for the church's website and its size, shown and hidden as ticket 124's question is, with or without JavaScript
- [ ] Each is kept on the sign-up and treated for a repeat address as ticket 124's answer is: added where none was kept, never replaced (ADR 0027)
- [ ] The admin lists and exports both, in new last columns, so the others keep their places
- [ ] The privacy page says what is kept and what it is used for, the form's wording version is raised, and the new wording is in the wording changes document

**Carried from 124**

- Without the waitlist ticked nothing of this is asked for, and anything left filled in under an unticked box is dropped

## Decision Required

- **Is the website required, or optional?** _To be answered by the content owner._ (A small church may have none.)
- **How is size asked?** _To be answered by the content owner._ Options: bands to choose from (which bands, and of what: Sunday attendance or membership?), or a number typed in.
- **Is size required, or optional?** _To be answered by the content owner._ ("perhaps" in the feedback)
