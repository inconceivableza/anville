# 145: Data is removed twelve months after finishing, unless the participant keeps it

**What to build:** How long a participant's data is kept has been open since the spec was written. The developer's rule (18 Dec): "Data should be removed 12 months after the process is completed, unless the user opts in to keep the data; they should be notified of this in advance on email."

**Blocked by:** 140 (Withdrawing consent deletes what was written), H2, whose deletion this uses

**Status:** resolved

**Handed over:** how long an unfinished journey, the "Stay in touch" list and backups are kept, to 62 and 76; the notice's and the page's words, to 138

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten

- [x] Twelve months after a participant completes every counted section, their account and everything kept because of it is removed, as withdrawing removes it
- [x] A month before, they are emailed what will be removed, on which day, and how to keep it; nobody is removed who was not told at least a month earlier, however late the daily job runs
- [x] "Keep my data" on "Your consent" keeps it until they say otherwise, and can be taken back, after which they are told afresh before anything is removed
- [x] "Your consent", the consent text and the privacy notice say the rule, and the page says the participant's own day once they have finished
- [x] An ADR records it; the wording is in the wording changes document
- [ ] How long an unfinished journey, the "Stay in touch" list and backups are kept is decided (… carried to 62 and 76)

**Built**

- Built on 18 Dec; ADR 0030. A daily command, run by the chart and on by default, sends the notices and then removes what is due. Needs `migrate`.
- The month's notice, 30 days, is the build's choice.
- A letter sealed to open later than the 12 months holds the removal until 30 days after it opens, since it would otherwise be deleted unread. This goes beyond the rule as given.
- Addresses no mail is sent to (a demo's example addresses) are never told, and so never removed. Staff accounts are never removed.
- Tests (the build's choice): the notice, once, a month before, naming the day; the removal on the day and not before; never without a month's notice; keeping, and taking it back; kept after being told; part-way, staff and made-up addresses left alone; a later letter holding it.
- Manual check: `docs/manual-checks.md`, "18 Dec: data is removed twelve months after finishing".

## Decision Required

- **Should a letter sealed to open after the 12 months hold the removal until it has opened?** Built as yes. _To be confirmed by the developer, with the adviser._ The other way, the letter is deleted unread at 12 months unless the participant chose to keep their data, and the notice would have to say so.
- **How long before the day is the notice sent?** Built as 30 days. _To be confirmed by the developer._
- **Someone who starts and never finishes:** _To be answered by the controller (ticket 62)._ Their data is kept until they withdraw.
