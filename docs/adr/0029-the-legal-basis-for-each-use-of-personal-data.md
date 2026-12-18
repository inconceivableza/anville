---
status: proposed
---

# The legal basis for each use of personal data

Each use of personal data rests on one named basis, said in the privacy notice (Article 13). Legal advice of 18 Dec set out the main ones; the rest were set by the developer the same day and are stated in the notice, the adviser's view of them still to come. This ADR is proposed, not accepted, until then. The controller is New Community Church, with Inconceivable R and D processing on its behalf under an agreement between them, and a DPIA is to be conducted before launch (the developer, 18 Dec).

> ✨ Drafted with AI assistance.

## Confirmed by the adviser (18 Dec)

- **What a participant writes or chooses, and their results:** explicit consent (Article 9(2)(a)), since answers about faith, health and hard times are special category data. Nothing is stored until they agree, the version agreed to is recorded, and withdrawing deletes it (ADR 0028).
- **Not the route for religious bodies** (Article 9(2)(d)): it covers only members and people in regular contact, so it does not fit a platform open to everyone.
- **A coach's acceptance**, which includes a commitment about their own faith: the coach's explicit consent (ADRs 0010, 0024).
- **"News by email":** consent, as it is marketing.
- **The raters' names and email addresses, the coach's name, and the reminder emails to raters:** legitimate interests. The participant gives these, so they cannot rest on the other person's consent.

## Set by the developer, for the adviser to confirm

As the developer set them on 18 Dec:

- **The account:** contract (Article 6(1)(b)). It includes the name, address and password, sign-in times, "I am 18 or over" and when it was ticked, the record of consent, and for a Google sign-in who the account is at Google and its address. Nobody can take the journey without an account or without being an adult. ADR 0028 deletes the record of consent with the account on withdrawal; whether any record should survive is asked of the adviser (ticket 138).
- **What Google sends:** only who the account is there and its address are kept. Google's given name starts the account's own first name, which the participant can change, and Google's copy of the name and the profile picture are never stored; a migration removed them from accounts made earlier.
- **What a rater sends about the participant:** two consents. The rater's, given by choosing to answer after the notice, withdrawable through their link (ADRs 0005, 0026); and the participant's, given by inviting them, which the notice says.
- **The waitlist, with what describes the visitor and their church, and "To be contacted":** consent, each by its own tick, opted into (ADR 0027).
- **Emails about the account and the journey** (a password reset, the letter's email): consent, given at sign-up, where the tick on "About you" and the consent text both say so. **An observer's own link emailed to them** (ticket 135): their consent, given by asking for it.
- **The people who run the service reaching what is stored:** legitimate interests.

Two things this raised were settled by the developer the same day. "Join the waitlist" and "Contact us" opened the form with their box already ticked, which recital 32 warns is not consent: they now open it with nothing ticked and the focus on that box, for the visitor to tick. And the letter's email, sent to everyone who seals a letter, is covered by the consent given at sign-up, whose tick now names emails about the account and the journey. For the adviser: whether consent bundled into the sign-up tick is specific enough for that email, or whether it should be a choice of its own.

Each option weighed is in ticket 139, under "Decision Required".

## Consequences

- The privacy notice has "Why we are allowed to use it", saying the basis for each use, the proposed ones marked; "Your rights", adding the rights to restrict use, to data portability and to object beside access, correction and deletion, each used by writing to the contact address; and "Who else handles it", naming Hetzner (hosting and backups, in the EU), Mailjet (the site's own emails and the "Stay in touch" list, its data in the EU) and Google (sign-in, under its own terms, not on our behalf).
- Information kept in the EU needs no further safeguard, as the UK treats the EEA as adequate; the notice says so. Any supplier outside both needs its safeguard named before it is used.
- Each use resting on legitimate interests needs a short balancing test, written in the DPIA (ticket 141), and gives the person a right to object, which the notice says.
- The notice also says what only the entry page's "What this means" said until 1 Dec: that agreeing is up to you, that without it only the account is kept, that you can agree later, and which version this is.
- The consent version stays at 4. These additions say why and under what rights the same things are done; they change nothing that is kept, shown or sent, so nobody is asked again.
- Analysis of participants' answers is not yet a use the notice allows. It is to rest on consent the participant can switch off (the developer, 18 Dec; ticket 144), and goes into the notice when it is built.
