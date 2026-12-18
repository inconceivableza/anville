# 139: The privacy notice says the legal bases, the rights and the safeguards

**What to build:** Legal advice on the privacy notice (`privacy-notice-feedback.md` at the repository root, 18 Dec) confirms the approach to consent and asks the notice to add three things: the legal basis for each use of the data (Article 13), the rights to restrict use, to data portability and to object, and, if any supplier keeps data outside the UK, the safeguards relied on.

**Blocked by:** 62 (Before real participants: the minimum for data protection), for the suppliers' names; the rest can start

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten; Participants, access and consent (ADR 0004)

- [x] (in draft, 18 Dec: the adviser's are stated, the proposed ones marked "to be confirmed") The notice gives the legal basis for each use, as the advice sets out: explicit consent (Article 9(2)(a)) for what a participant writes, which may be about faith, health and hard times; consent for the coach's faith commitment and for "News by email"; legitimate interests for the raters' names and email addresses, the coach's name and the reminder emails to raters; and a basis, decided below, for each use the advice does not name
- [x] It lists the rights to restrict use, to data portability and to object beside those it already gives, and says how to use each
- [x] It names where each supplier keeps data and, for any outside the UK, the safeguard relied on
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
- Answered on 18 Dec and built the same day: the proposed bases are stated plainly, with no "to be confirmed" beside them; Hetzner's backups and Mailjet's data are in the EU; the mailing tool is Mailjet.
- Answered again on 18 Dec, and built: the account's basis (contract) now covers "I am 18 or over" and the record of consent; emails about the account and the journey, and an observer's own link, rest on consent given by asking; what a rater sends rests on the rater's consent and the participant's, which the notice says is given by inviting them; the waitlist is consent, opted into. Google's name and picture are no longer kept: only who the account is at Google and its address, at sign-up and at every sign-in, with a migration for accounts made before. The given name still starts the account's own first name (ADR 0021), which the participant can change.
- Two things that "consent" raised were then settled (the developer, 18 Dec) and built: the Google first name stays the default first name; "Join the waitlist" and "Contact us" open the form with nothing ticked, the focus on their own box; and the consent to emails about the account and the journey is part of the sign-up consent, named in the tick on "About you" and in the consent text, within version 4, which had not been deployed. For the adviser: whether that is specific enough for the letter's email.
- Still open, so the ticket stays `needs-info`: the adviser's view of the proposed bases; that Mailjet's and Hetzner's data processing agreements are accepted (the notice's one placeholder here); the controller. ADR 0029 is accepted once the adviser has answered.
- No test was added: it is wording on one page, which a hand check guards (spec, Testing Decisions). Manual check: `docs/manual-checks.md`, "18 Dec: the privacy page's legal bases, suppliers and rights".

## Decision Required

- **The basis for each use the advice does not name:** Each is built as proposed below and stated plainly in the notice (the developer, 18 Dec), and kept open here for the adviser. _The adviser's view of each: to be confirmed._ The requirements, then the options for each use, with the one built first.
  - **What the law asks.** Every use needs one basis from Article 6(1), named in the notice (Article 13(1)(c)). Where it is **consent**, the notice says it can be withdrawn, and withdrawing must be as easy as giving. Where it is **contract** (needed to give the person the service they asked for) or a **legal obligation**, the notice says whether the person has to provide the data and what happens if they don't (Article 13(2)(e)). Where it is **legitimate interests**, the notice says what the interest is (Article 13(1)(d)), a short balancing test is written down (in the DPIA, ticket 141), and the person may object. Anything that is special category data (faith, health) also needs an Article 9 condition, which here is explicit consent. Marketing email also needs consent under PECR, whatever the Article 6 basis.
  - **The account** (first name, email address, scrambled password, when they signed up and last signed in). **contract**
  - **"I am 18 or over", and when it was ticked.** **contract**
  - **The record of consent** (which version, when, and when paused). This should be included under the account data.
  - **What a rater sends** (their answers about the participant, how they know them, and when). The advice names the raters' names and addresses, not their answers. Both **the rater's consent** and **the participant's consent** - the privacy notice must say that by inviting feedback you're giving consent.
  - **The waitlist, with what best describes the visitor and their church's website and size.** Options: **consent** (and they must opt-in).
  - **"To be contacted".** Options: **consent** (proposed: they tick it), or legitimate interests in replying to someone who asked.
  - **Emails about the account and the journey** (a password reset they ask for; the email saying their letter is ready; an observer's own link, emailed at their asking, ticket 135). **consent** for the participant's (proposed: part of the service, not marketing), and **consent** for the observer's own link (proposed: sent only when they ask).
  - **Google sign-in** (the email address, name and profile picture Google sends, for someone who chooses it). **contract**. Stop keeping the name and picture
  - **The people who run the service reaching what is stored, to keep it working.** **legitimate interests**.
  - **Any analysis of answers.** Decided (the developer, 18 Dec): it rests on **consent**, given not by a switch but by which of two buttons saves a rating screen. Above them: "Sharing these ratings with Whatever You Do is done anonymously and allows us to report on how effective the process is". "Save my answers privately" marks the ratings for exclusion from analysis; "Save my answers" allows it and counts as consent. On the closing screen, so the button need not be wordy, a line above says that saving also seals the letter. Built on 18 Dec in ticket 144, with a way to stop sharing from "Your consent", and the notice now says it. What is analysed is in ticket 138's answer; the copy-out itself is still ticket 144's.
- **Each supplier, where it keeps data, and the safeguard for any outside the UK:** _To be answered by the controller (ticket 62's placeholders)._ As answered so far, with what each still needs:
  - **Hosting: Hetzner, in the EU**, and its backup Storage Box too (answered 18 Dec). The EU is outside the UK, but the UK treats the EEA as giving adequate protection, so the notice says that and no further safeguard is needed. **Is the Hetzner location needed beyond "in the EU"?** No. Article 13(1)(e) and (f) ask the notice to name the recipients, or kinds of recipient, and to say if data goes to a country outside the UK and on what safeguard. "Hetzner, in the European Union" does both; the country or data centre is not required. It is worth writing down in the DPIA (ticket 141), since moving out of the EU later would change the notice.
  - **Email: Mailjet**, which keeps its data in the EU (answered 18 Dec). It sends the site's own automatic emails: password resets, reminders to raters, the letter's email, an observer's own link. **Where is its data processing agreement confirmed?** Mailjet's own help page says it provides a DPA to clients who are the controller and to email legal@mailjet.com for it; Mailjet is now part of Sinch, whose DPA forms part of the Sinch Email terms of service that the account accepted. A third-party site says a DPA is available from within the account, which was not confirmed. _To do, by whoever holds the Mailjet account: look under the account's settings for a GDPR or legal page, and if no DPA is offered there, email legal@mailjet.com for one; keep the copy._ The notice keeps its one placeholder for this until it is done.
  - **Google sign-in: Google** (Google Ireland Limited for people in the UK and Europe). It differs from the other two: Google is not working on our behalf but under its own terms, as the notice already says, and only for someone who chooses "Continue with Google". We receive data from it and send it none beyond the request to sign in. _To confirm: nothing; the notice names it._
  - **Any mailing tool: Mailjet, for now** (answered 18 Dec), so there is no separate company and the notice says the "Stay in touch" list is sent from Mailjet. For the record, "any mailing tool" meant a newsletter service, such as Mailchimp or Brevo, if one is used to send "News by email" to the "Stay in touch" list. The notice says today that "the people who run this service copy the list into a mailing tool, or write from their own email". It is separate from Email above: Mailjet sends the automatic emails the site itself sends, one at a time; a mailing tool is where a person would paste the exported list to send a newsletter to everyone on it. _To be answered by the content owner: which tool, if any. If newsletters will go through Mailjet too, or from an ordinary mailbox, there is no separate tool and the notice says so; a US tool would need the notice to name its safeguard (the UK–US data bridge, if the tool is certified, or standard clauses)._
- **How someone uses the rights to portability, restriction and objection:** By writing to the contact address.
- **The four things from "What this means":** Yes, those should be included in the privacy policy in the natural places, if not already covered.
- **Who the controller is:** _Still open (ticket 62); the notice can't be finished without it._
