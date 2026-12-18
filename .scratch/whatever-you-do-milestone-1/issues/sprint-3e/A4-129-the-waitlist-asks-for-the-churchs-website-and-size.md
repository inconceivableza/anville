# 129: The waitlist asks for the church's website and size

**What to build:** Beside what best describes them (ticket 124), someone putting their church on the waitlist is asked for the church's website "and perhaps some measure of size" (feedback, "24-26 Nov feedback", "Stay in touch"), so the content owner can judge each church on the list.

**Blocked by:** 124 (The waitlist asks what best describes you), A2

**Status:** resolved

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Sprint 3d: the code review and the 30 October feedback

- [x] With "Put my church on the waitlist" ticked, the box asks for the church's website and its size, shown and hidden as ticket 124's question is, with or without JavaScript
- [x] Each is kept on the sign-up and treated for a repeat address as ticket 124's answer is: added where none was kept, never replaced (ADR 0027)
- [x] The admin lists and exports both, in new last columns, so the others keep their places
- [x] The privacy page says what is kept and what it is used for, the form's wording version is raised, and the new wording is in the wording changes document

**Carried from 124**

- Without the waitlist ticked nothing of this is asked for, and anything left filled in under an unticked box is dropped

**Context**

- Built on 18 Dec, once the decisions below were answered. Needs `migrate`. The form's wording is version 4.
- The bands are the developer's choice of 18 Dec: fewer than 50, 50 to 99, 100 to 249, 250 to 499, 500 or more. They are on the wording changes document for the content owner to change.
- The website is kept as typed, trimmed, up to 200 characters; nothing checks it is an address, since it is for a person to read. Its field is not called `website`, which is the name of the hidden field that turns bots away.
- Tests agreed with the developer (18 Dec): both are kept with the waitlist and neither is needed; nothing is kept without the waitlist; a repeat address never replaces either. The admin's export test covers the two new columns.
- Manual check: `docs/manual-checks.md`, "18 Dec: the church's website and size, and the enquiry's opening words". ADR 0027 has a note.

## Decision Required

- **Is the website required, or optional?** Optional
- **How is size asked?** Bands to choose from, based on Sunday attendance. The bands (the developer, 18 Dec): five, "Fewer than 50", "50 to 99", "100 to 249", "250 to 499", "500 or more".
- **Is size required, or optional?** Optional
