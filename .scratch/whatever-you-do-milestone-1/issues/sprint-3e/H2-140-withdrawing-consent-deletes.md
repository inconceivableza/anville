# 140: Withdrawing consent deletes what was written

**What to build:** Legal advice (`privacy-notice-feedback.md` at the repository root, 18 Dec): "Consent is our only basis for holding what people have written, so once it is withdrawn we should not keep it (Articles 7(3) and 17). If you want people to be able to pause, I would offer that as a separate option, and make withdrawal mean deletion." Today withdrawing closes the pathway and keeps every stored answer, so that agreeing again brings it back. That becomes a pause, offered as a choice of its own, and withdrawing deletes: someone who asks to withdraw is told what that means and offered the pause instead, before anything is deleted (the developer, 18 Dec).

**Blocked by:** None for the decisions; 139 (The privacy notice says the legal bases, the rights and the safeguards), H1, for the wording

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten; Participants, access and consent (ADR 0004)

- [ ] The consent page offers two separate, clearly named choices: pausing, which keeps everything and closes the pathway until the participant comes back, as withdrawing does today; and withdrawing
- [ ] A participant who asks to withdraw is told plainly, before confirming, what will be deleted and that it can't be undone, and is offered the pause there as the other way on; on confirming, everything they wrote or chose in the pathway, their results and their sealed letter are deleted, and the journey test that pins "withdrawing keeps every answer" is changed deliberately
- [ ] What was held because of them about other people (the raters' names, addresses and answers, the coach's name and acceptance) is deleted or kept as decided below, and those people's links say something true afterwards
- [ ] An observer's and a coach's own withdrawal, already a deletion of what they gave, is checked against the same advice
- [ ] An ADR records it, superseding what ADR 0004 says of withdrawal; the consent text, the privacy notice's withdrawal section and the consent page say the same thing, the consent version is raised, and the wording is in the wording changes document

**Context**

- The spec has listed this as open since ticket 08: "a retention rule, and deletion and export when consent is withdrawn. Until it is decided, withdrawing closes the pathway and keeps every stored answer".
- Withdrawing consent today also closes the coach's and observers' links, which work again on agreeing (ticket 45); with deletion there is nothing to come back to.
- The account itself (name, email, password) does not rest on this consent; whether it stays is a decision below.

## Decision Required

- **Is a pause offered as well as withdrawal?** Decided (the developer, 18 Dec): yes, as a separate choice, and offered again when someone asks to withdraw, after the consequences are explained.
- **What is a pause in law, and how long may it last?** _To be confirmed with the adviser._ Consent is not withdrawn during a pause, so the data is still held on it; should a pause end by itself (a reminder, then deletion, after some months), and do the coach's and observers' links close meanwhile as they do today?
- **The words for the two choices and for the explanation before withdrawing:** _To be written or approved by the content owner, and seen by the adviser._
- **Is deletion immediate, or after a short period in which the participant can change their mind?** _To be confirmed with the adviser._ (A delay keeps data after consent has gone.)
- **What happens to the raters' answers and details, and the coach's name and acceptance, when the participant withdraws?** _To be confirmed with the adviser._ They are held on other bases (legitimate interests; the coach's own consent) but only for the participant's journey.
- **Does the account stay, so the person can sign in and start again, or is withdrawing also deleting the account?** _To be answered by the content owner, with the adviser._
- **Backups:** how long a deleted answer may remain in a backup, and what the notice says of it. _To be answered by the controller, with ticket 76 (staging backup and restore)._
- **People who withdrew before this change, whose answers are still stored:** deleted when it ships, or asked first? _To be confirmed with the adviser._
