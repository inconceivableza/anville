---
status: accepted
---

# Data is removed twelve months after finishing, unless the participant keeps it

A participant's data is removed 12 months after they complete the pathway, unless they opt in to keep it, and they are told by email beforehand (the developer, 18 Dec). This is the retention rule the spec had parked, for a participant who finishes.

> ✨ Drafted with AI assistance.

## Decisions

- **Finishing** is completing every section the hub counts, dated by the last of them.
- **Removing** is what withdrawing consent does (ADR 0028): the account and everything kept because of it, at once. Nothing records that it happened.
- **The notice** is one email, 30 days before the day, saying what will be removed, when, and how to keep it. The 30 days is the build's choice.
- **Nobody is removed without that notice** having been sent at least 30 days earlier. If the daily job misses days, the notice goes when it next runs and the removal follows 30 days after, so a removal can be late and is never unannounced. An address no mail is sent to, such as a demo's example addresses, is never told and so never removed.
- **Keeping** is a choice on "Your consent", "Keep my data", which holds until the participant takes it back. Taking it back clears any earlier notice, so a fresh one is sent and 30 days pass before anything is removed.
- **A sealed letter that opens later** than the 12 months holds the removal until 30 days after it opens. A letter can be sealed for up to 24 months, and the participant asked for it to be kept until its day; removing at 12 months would delete it unread. This is the build's addition to the rule as given, for the developer and the adviser to confirm.
- **An account that runs the service** is never removed by the job.
- **Pausing does not stop it**: a paused account's data would have been deleted by this rule anyway, which is the one thing that ends a pause (ADR 0028).

## Consequences

- A daily job, `remove_old_data`, sends the notices and then removes what is due; the chart runs it, on by default.
- "Your consent" says the rule, the day once the participant has finished, and offers the choice either way. The consent text and the privacy notice say it too, within version 4, which had not been deployed.
- Not covered, and still open (ticket 62): someone who starts and never finishes, whose data is kept until they withdraw; the "Stay in touch" list; and how long backups hold what has been removed (ticket 76).
