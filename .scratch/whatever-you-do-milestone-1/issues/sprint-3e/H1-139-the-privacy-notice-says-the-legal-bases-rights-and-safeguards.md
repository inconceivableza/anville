# 139: The privacy notice says the legal bases, the rights and the safeguards

**What to build:** Legal advice on the privacy notice (`privacy-notice-feedback.md` at the repository root, 18 Dec) confirms the approach to consent and asks the notice to add three things: the legal basis for each use of the data (Article 13), the rights to restrict use, to data portability and to object, and, if any supplier keeps data outside the UK, the safeguards relied on.

**Blocked by:** 62 (Before real participants: the minimum for data protection), for the suppliers' names; the rest can start

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten; Participants, access and consent (ADR 0004)

- [x] (in draft, 18 Dec: the adviser's are stated, the proposed ones marked "to be confirmed") The notice gives the legal basis for each use, as the advice sets out: explicit consent (Article 9(2)(a)) for what a participant writes, which may be about faith, health and hard times; consent for the coach's faith commitment and for "News by email"; legitimate interests for the raters' names and email addresses, the coach's name and the reminder emails to raters; and a basis, decided below, for each use the advice does not name
- [x] It lists the rights to restrict use, to data portability and to object beside those it already gives, and says how to use each
- [ ] It names where each supplier keeps data and, for any outside the UK, the safeguard relied on
- [ ] The consent text, the observer's note and the coach's page say nothing that contradicts it, and the version people agree to is raised if what they agree to has changed, so they are asked again
- [ ] An ADR records the bases; the spec's parked legal items are updated; the changed wording is in the wording changes document and goes back to the adviser

**Carried from 126**

- [x] (yes, 18 Dec, and it now does) Whether the notice should say the four things only "What this means" said (that agreeing is up to you; that someone who doesn't agree has only their account kept; that they can agree later; a version number or date) is decided, and the notice changed to match

**Context**

- The advice rules out the narrower route for religious bodies (Article 9(2)(d)): it covers only members and people in regular contact, not a platform open to everyone.
- The notice is still a marked draft with four "To be confirmed" parts (ticket 62). The withdrawal section's rewrite is ticket 140's.
- Legitimate interests gives the people it covers a right to object, which is why that right must be listed; a short written balancing test for each such use belongs in the DPIA (ticket 141).

**Built so far**

- Built on 18 Dec, at the developer's word, while the controller is still to be named: the notice's three new parts ("Why we are allowed to use it", "Who else handles it" with "Outside the UK", "Your rights"), ADR 0029 (proposed), and the four things from "What this means". The rights are used by writing to the contact address (the developer, 18 Dec).
- The consent version stays at 4: the additions change nothing that is kept, shown or sent.
- Still open, so the ticket stays `needs-info`: the adviser's confirmation of the proposed bases; where Mailjet and the Hetzner backups keep data, and that each agreement is accepted; the mailing tool, if any; the controller. The supplier criterion and the last two are ticked only once those are in, and ADR 0029 is then accepted.
- No test was added: it is wording on one page, which a hand check guards (spec, Testing Decisions). Manual check: `docs/manual-checks.md`, "18 Dec: the privacy page's legal bases, suppliers and rights".

## Decision Required

- **The basis for each use the advice does not name:** _To be confirmed with the adviser._ The requirements, then the options for each use, with the one built into the draft notice first (marked there "to be confirmed").
  - **What the law asks.** Every use needs one basis from Article 6(1), named in the notice (Article 13(1)(c)). Where it is **consent**, the notice says it can be withdrawn, and withdrawing must be as easy as giving. Where it is **contract** (needed to give the person the service they asked for) or a **legal obligation**, the notice says whether the person has to provide the data and what happens if they don't (Article 13(2)(e)). Where it is **legitimate interests**, the notice says what the interest is (Article 13(1)(d)), a short balancing test is written down (in the DPIA, ticket 141), and the person may object. Anything that is special category data (faith, health) also needs an Article 9 condition, which here is explicit consent. Marketing email also needs consent under PECR, whatever the Article 6 basis.
  - **The account** (first name, email address, scrambled password, when they signed up and last signed in). Options: **contract** (proposed: nobody can take the journey without an account), or legitimate interests.
  - **"I am 18 or over", and when it was ticked.** Options: **legitimate interests** (proposed: keeping the service to adults, and being able to show each person said so), or contract, as a condition of using it.
  - **The record of consent** (which version, when, and when paused). Options: **legal obligation** (proposed: Article 7(1) requires us to be able to show that consent was given), or legitimate interests. Note that withdrawing deletes this record with the account (ADR 0028); the adviser is asked in ticket 138 whether any record should survive.
  - **What a rater sends** (their answers about the participant, how they know them, and when). The advice names the raters' names and addresses, not their answers. Options: **the rater's consent** (proposed: they are told what happens before they answer, and can withdraw, which deletes it), or legitimate interests.
  - **The waitlist, with what best describes the visitor and their church's website and size.** Options: **consent** (proposed: they tick it), or steps taken at the person's request before a contract.
  - **"To be contacted".** Options: **consent** (proposed: they tick it), or legitimate interests in replying to someone who asked.
  - **Emails about the account and the journey** (a password reset they ask for; the email saying their letter is ready; an observer's own link, emailed at their asking, ticket 135). Options: **contract** for the participant's (proposed: part of the service, not marketing), and **legitimate interests** for the observer's own link (proposed: sent only when they ask).
  - **Google sign-in** (the email address, name and profile picture Google sends, for someone who chooses it). Options: **contract** (proposed: it is the way they chose to sign in). To decide as well: whether to stop keeping the name and picture, which nothing uses.
  - **The people who run the service reaching what is stored, to keep it working.** Options: **legitimate interests** (proposed), or contract.
  - **Any analysis of answers** (asked about in ticket 138, not built). It would need a basis and an Article 9 condition of its own, or to work only on answers made anonymous first. Not in the notice until decided.
- **Each supplier, where it keeps data, and the safeguard for any outside the UK:** _To be answered by the controller (ticket 62's placeholders)._ As answered so far, with what each still needs:
  - **Hosting: Hetzner, in the EU** (answered 18 Dec). The EU is outside the UK, but the UK treats the EEA as giving adequate protection, so the notice says that and no further safeguard is needed. _To confirm: which Hetzner location, and that the backup Storage Box is in the EU too._
  - **Email: Mailjet** (answered 18 Dec). It sends the site's own automatic emails: password resets, reminders to raters, the letter's email, an observer's own link. _To confirm from the Mailjet account: that its data is kept in the EU, and that its data processing agreement is accepted._
  - **Google sign-in: Google** (Google Ireland Limited for people in the UK and Europe). It differs from the other two: Google is not working on our behalf but under its own terms, as the notice already says, and only for someone who chooses "Continue with Google". We receive data from it and send it none beyond the request to sign in. _To confirm: nothing; the notice names it._
  - **"Any mailing tool"** means a newsletter service, such as Mailchimp or Brevo, if one is used to send "News by email" to the "Stay in touch" list. The notice says today that "the people who run this service copy the list into a mailing tool, or write from their own email". It is separate from Email above: Mailjet sends the automatic emails the site itself sends, one at a time; a mailing tool is where a person would paste the exported list to send a newsletter to everyone on it. _To be answered by the content owner: which tool, if any. If newsletters will go through Mailjet too, or from an ordinary mailbox, there is no separate tool and the notice says so; a US tool would need the notice to name its safeguard (the UK–US data bridge, if the tool is certified, or standard clauses)._
- **How someone uses the rights to portability, restriction and objection:** By writing to the contact address.
- **The four things from "What this means":** Yes, those should be included in the privacy policy in the natural places, if not already covered.
- **Who the controller is:** _Still open (ticket 62); the notice can't be finished without it._
