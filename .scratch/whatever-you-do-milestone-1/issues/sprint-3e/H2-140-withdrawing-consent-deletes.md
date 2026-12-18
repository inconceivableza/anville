# 140: Withdrawing consent deletes what was written

**What to build:** Legal advice (`privacy-notice-feedback.md` at the repository root, 18 Dec): "Consent is our only basis for holding what people have written, so once it is withdrawn we should not keep it (Articles 7(3) and 17). If you want people to be able to pause, I would offer that as a separate option, and make withdrawal mean deletion." Today withdrawing closes the pathway and keeps every stored answer, so that agreeing again brings it back. That becomes a pause, offered as a choice of its own, and withdrawing deletes: someone who asks to withdraw is told what that means and offered the pause instead, before anything is deleted (the developer, 18 Dec).

**Blocked by:** None. It was to wait on 139 (H1) for its wording; built first at the developer's word, on 18 Dec, with draft wording that 139 and the adviser may change

**Status:** resolved

**Handed over:** how long a deleted answer may remain in a backup, to 76; the draft wording's review by the content owner and the adviser, to 138

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten; Participants, access and consent (ADR 0004)

- [x] The consent page offers two separate, clearly named choices: pausing, which keeps everything and closes the pathway until the participant comes back, as withdrawing does today; and withdrawing
- [x] A participant who asks to withdraw is told plainly, before confirming, what will be deleted and that it can't be undone, and is offered the pause there as the other way on; on confirming, everything they wrote or chose in the pathway, their results and their sealed letter are deleted, and the journey test that pins "withdrawing keeps every answer" is changed deliberately
- [x] What was held because of them about other people (the raters' names, addresses and answers, the coach's name and acceptance) is deleted, the same person on another participant's list being untouched, and those people's links are refused afterwards as any dead link is
- [x] An observer's and a coach's own withdrawal, already a deletion of what they gave, is checked against the same advice
- [x] An ADR records it, superseding what ADR 0004 says of withdrawal; the consent text, the privacy notice's withdrawal section and the consent page say the same thing, the consent version is raised, and the wording is in the wording changes document

**Context**

- The spec has listed this as open since ticket 08: "a retention rule, and deletion and export when consent is withdrawn. Until it is decided, withdrawing closes the pathway and keeps every stored answer".
- Withdrawing consent today also closes the coach's and observers' links, which work again on agreeing (ticket 45); with deletion there is nothing to come back to.
- The account itself (name, email, password) does not rest on this consent; whether it stays is a decision below.

**Built**

- Built on 18 Dec, once the decisions below were answered; ADR 0028 records it. Needs `migrate`. The consent text is version 4, so everyone is asked again.
- Withdrawing is at an address of its own, three presses from "Your consent": the page that says what is deleted, whose "Continue" needs its tick, then DELETE typed (the developer, 18 Dec). It is offered whatever the participant's consent, since anyone with an account has one to delete. An account that can sign in to the admin is not deleted there.
- Resuming a pause is one press, which records a fresh consent to the current text, as agreeing again did before; if the text changed while paused, the page asks for it to be read and agreed.
- Every session signed in as the participant is deleted with the account, wherever it was opened.
- Nothing records that a withdrawal happened. An organisation's only admin can withdraw, leaving it with none. Both are noted in ADR 0028 as open.
- Tests agreed with the developer (18 Dec): the deletion leaves no row in any table but the pathway's and the sign-up list's; neither the tick nor DELETE can be skipped; the page offers the pause; nobody is signed in as them afterwards, anywhere, and they cannot sign in; the coach's and observers' links are dead; withdrawing is offered whatever the consent; the same person on another participant's list is untouched; an account that runs the service is not deleted. The consent page's tests now read "pause" where they read "withdraw".
- Manual check: `docs/manual-checks.md`, "18 Dec: pausing, and withdrawing, which deletes".

## Decision Required

- **Is a pause offered as well as withdrawal?** Decided (the developer, 18 Dec): yes, as a separate choice, and offered again when someone asks to withdraw, after the consequences are explained.
- **What is a pause in law, and how long may it last?** A pause should only end if the existing account's data would have been deleted by an existing rule, it should not close by itself for any other reason. The coach's and observers' links should be closed during a pause.
- **The words for the two choices and for the explanation before withdrawing:** Proposed draft (the agent, 18 Dec), built as written here and on the wording changes document for the content owner and the adviser to change:
  - **"Your consent", while consent stands.** Buttons: "Go to your pathway", "Pause my pathway", and a link, "Withdraw my consent and delete my account". Under them:
    - "**Pausing** closes your pathway until you resume it. Everything you have written is kept. Your coach and the people you asked to rate you can't use their links while it is paused. You can resume at any time from this page."
    - "**Withdrawing** deletes everything you have written, what other people sent about you, and your account. It can't be undone."
  - **"Your consent", while paused.** "You paused your pathway on [date]. Everything you have written is kept. Your coach and the people you asked to rate you can't use their links until you resume." Button: "Resume my pathway". The link to withdraw stays.
  - **The page the link leads to, "Withdraw your consent".** "If you withdraw your consent, we delete all of this straight away:" then a list: "everything you have written or chosen in the journey, and your results"; "your letter to your future self, sealed or not"; "the names and email addresses of the people you asked to rate you, and everything they sent"; "your coach's name and their answer"; "your account: your name, your email address and your password". Then: "**This can't be undone.** You won't be able to sign in, and the links you gave your coach and the people you asked will stop working. To take the journey again you would sign up afresh and start from the beginning." Then: "Copies may remain in our backups until those backups expire. We don't use them for anything else." Then: "If you left your email address under "Stay in touch" on the homepage, that list is separate and is not deleted by this."
  - **The pause, offered there** (only while consent stands): "Not sure? You can pause instead. Pausing closes your pathway and keeps everything, and you can resume whenever you like." Button: "Pause my pathway instead".
  - **The tick and the first button:** "I understand that this deletes my account and everything in it, and that it can't be undone." Button: "Continue". Link: "Keep my account". Without the tick: "Tick the box to say you understand."
  - **The final step, "Delete everything?"** (the developer, 18 Dec): "Type DELETE below to withdraw your consent and delete all your data." A box, then the button "Withdraw my consent and delete all my data", and the link "Keep my account". With anything else typed: "Type DELETE, in capitals, to go on. Nothing has been deleted."
  - **Afterwards, signed out:** heading "Your account has been deleted", then "You have withdrawn your consent, and we have deleted your account and everything in it. Thank you for the time you gave to this." and a link to the homepage.
  - **The consent text, "Your choice"**, in place of "You can withdraw at any time from "Your consent", linked at the foot of your hub.": "You can pause or withdraw at any time from "Your consent", linked at the foot of your hub. Pausing closes your pathway and keeps what you have written. Withdrawing deletes everything you have written, what other people sent about you, and your account, straight away. Copies may remain in our backups until those backups expire."
  - **The privacy notice, "How to withdraw", for someone taking the journey:** the same, in its own voice, in place of "That closes the journey until you agree again … To have your account and everything kept with it deleted, ask the controller."
- **Is deletion immediate, or after a short period in which the participant can change their mind?** Deletion must be immediate
- **What happens to the raters' answers and details, and the coach's name and acceptance, when the participant withdraws?** Their answers and acceptance should be deleted along with the participant's data. Their name and profile information / login information can be retained. Clarified (the developer, 18 Dec): "If a coach/observer account is connected to other participants, then their account needs to be retained." As built, coaches and observers have no account, profile or login to retain: each is a name (and for an observer an address) on one participant's own list. Withdrawing deletes that participant's list with the rest, and the same person on another participant's list, with their link and answers there, is untouched.
- **Does the account stay, so the person can sign in and start again, or is withdrawing also deleting the account?** Withdrawing is also deleting the account.
- **Backups:** Explain that data may remain in a backup, until they are expired. Shift the timing decision into ticket 76. Done: the page before withdrawing and the privacy notice say it, and ticket 76 carries the timing.
- **People who withdrew before this change, whose answers are still stored?** There are no existing accounts, so no decision required.
