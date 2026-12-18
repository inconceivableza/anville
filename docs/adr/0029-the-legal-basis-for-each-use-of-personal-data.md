---
status: proposed
---

# The legal basis for each use of personal data

Each use of personal data rests on one named basis, said in the privacy notice (Article 13). Legal advice of 18 Dec set out the main ones; the rest are proposed here and, at the developer's word (18 Dec), stated in the notice as they stand while the adviser's view of them is asked. This ADR is proposed, not accepted, until then, and until the controller is named (ticket 62).

> ✨ Drafted with AI assistance.

## Confirmed by the adviser (18 Dec)

- **What a participant writes or chooses, and their results:** explicit consent (Article 9(2)(a)), since answers about faith, health and hard times are special category data. Nothing is stored until they agree, the version agreed to is recorded, and withdrawing deletes it (ADR 0028).
- **Not the route for religious bodies** (Article 9(2)(d)): it covers only members and people in regular contact, so it does not fit a platform open to everyone.
- **A coach's acceptance**, which includes a commitment about their own faith: the coach's explicit consent (ADRs 0010, 0024).
- **"News by email":** consent, as it is marketing.
- **The raters' names and email addresses, the coach's name, and the reminder emails to raters:** legitimate interests. The participant gives these, so they cannot rest on the other person's consent.

## Proposed, to be confirmed

- **The account, the emails about it and the journey, and what Google sends for a sign-in:** contract (Article 6(1)(b)). Nobody can take the journey without an account.
- **"I am 18 or over" and when it was ticked:** legitimate interests, in keeping the service to adults.
- **The record of consent:** legal obligation (Article 6(1)(c)), since Article 7(1) asks that consent can be shown. ADR 0028 deletes it with the account on withdrawal; whether any record should survive is asked of the adviser (ticket 138).
- **What a rater sends about the participant:** the rater's consent, given by choosing to answer after the notice, withdrawable through their link (ADRs 0005, 0026).
- **The waitlist, with what describes the visitor and their church, and "To be contacted":** consent, each by its own tick (ADR 0027).
- **An observer's own link emailed at their asking** (ticket 135), and **the people who run the service reaching what is stored:** legitimate interests.

Each option weighed is in ticket 139, under "Decision Required".

## Consequences

- The privacy notice has "Why we are allowed to use it", saying the basis for each use, the proposed ones marked; "Your rights", adding the rights to restrict use, to data portability and to object beside access, correction and deletion, each used by writing to the contact address; and "Who else handles it", naming Hetzner (hosting and backups, in the EU), Mailjet (the site's own emails and the "Stay in touch" list, its data in the EU) and Google (sign-in, under its own terms, not on our behalf).
- Information kept in the EU needs no further safeguard, as the UK treats the EEA as adequate; the notice says so. Any supplier outside both needs its safeguard named before it is used.
- Each use resting on legitimate interests needs a short balancing test, written in the DPIA (ticket 141), and gives the person a right to object, which the notice says.
- The notice also says what only the entry page's "What this means" said until 1 Dec: that agreeing is up to you, that without it only the account is kept, that you can agree later, and which version this is.
- The consent version stays at 4. These additions say why and under what rights the same things are done; they change nothing that is kept, shown or sent, so nobody is asked again.
- Analysis of participants' answers is not yet a use the notice allows. It is to rest on consent the participant can switch off (the developer, 18 Dec; ticket 144), and goes into the notice when it is built.
