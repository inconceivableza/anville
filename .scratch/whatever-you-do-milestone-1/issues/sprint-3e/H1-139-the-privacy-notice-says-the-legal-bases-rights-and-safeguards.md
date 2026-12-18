# 139: The privacy notice says the legal bases, the rights and the safeguards

**What to build:** Legal advice on the privacy notice (`privacy-notice-feedback.md` at the repository root, 18 Dec) confirms the approach to consent and asks the notice to add three things: the legal basis for each use of the data (Article 13), the rights to restrict use, to data portability and to object, and, if any supplier keeps data outside the UK, the safeguards relied on.

**Blocked by:** 62 (Before real participants: the minimum for data protection), for the suppliers' names; the rest can start

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten; Participants, access and consent (ADR 0004)

- [ ] The notice gives the legal basis for each use, as the advice sets out: explicit consent (Article 9(2)(a)) for what a participant writes, which may be about faith, health and hard times; consent for the coach's faith commitment and for "News by email"; legitimate interests for the raters' names and email addresses, the coach's name and the reminder emails to raters; and a basis, decided below, for each use the advice does not name
- [ ] It lists the rights to restrict use, to data portability and to object beside those it already gives, and says how to use each
- [ ] It names where each supplier keeps data and, for any outside the UK, the safeguard relied on
- [ ] The consent text, the observer's note and the coach's page say nothing that contradicts it, and the version people agree to is raised if what they agree to has changed, so they are asked again
- [ ] An ADR records the bases; the spec's parked legal items are updated; the changed wording is in the wording changes document and goes back to the adviser

**Carried from 126**

- [ ] Whether the notice should say the four things only "What this means" said (that agreeing is up to you; that someone who doesn't agree has only their account kept; that they can agree later; a version number or date) is decided, and the notice changed to match

**Context**

- The advice rules out the narrower route for religious bodies (Article 9(2)(d)): it covers only members and people in regular contact, not a platform open to everyone.
- The notice is still a marked draft with four "To be confirmed" parts (ticket 62). The withdrawal section's rewrite is ticket 140's.
- Legitimate interests gives the people it covers a right to object, which is why that right must be listed; a short written balancing test for each such use belongs in the DPIA (ticket 141).

## Decision Required

- **The basis for each use the advice does not name:** _To be confirmed with the adviser._ The account itself (name, email, password, sign-in times); the age confirmation; the record of consent; the waitlist and "To be contacted" choices, with what best describes the visitor; the email saying a letter is ready; Google sign-in.
- **Each supplier, where it keeps data, and the safeguard for any outside the UK:** _To be answered by the controller (ticket 62's placeholders)._ Hosting: _to be confirmed_. Email: _to be confirmed_. Google sign-in: _to be confirmed_. Any mailing tool: _to be confirmed_.
- **How someone uses the rights to portability, restriction and objection:** _To be answered by the controller._ By writing to the contact address, handled by hand, or by something in the app (an export of one's own answers)? An export would be a ticket of its own.
- **The four things from "What this means":** _To be answered by the content owner, with the adviser._
- **Who the controller is:** _Still open (ticket 62); the notice can't be finished without it._
