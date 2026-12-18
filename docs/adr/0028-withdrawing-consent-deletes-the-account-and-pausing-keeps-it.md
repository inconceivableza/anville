---
status: accepted
---

# Withdrawing consent deletes the account, and pausing keeps it

Consent is the only basis for holding what a participant has written, so once it is withdrawn nothing is kept: withdrawing deletes, at once, everything they wrote, what others sent about them, and their account. What withdrawing did before, closing the pathway and keeping every answer, is now a separate choice called a pause. This replaces what ADR 0004 left open ("what withdrawal does to stored answers") and reverses the spec's "withdrawing closes the pathway and keeps every stored answer".

From legal advice of 18 Dec (Articles 7(3) and 17: "once it is withdrawn we should not keep it. If you want people to be able to pause, I would offer that as a separate option, and make withdrawal mean deletion"), with the developer's decisions the same day, written in ticket 140.

> ✨ Drafted with AI assistance.

## Considered options

**Keep the answers on withdrawal, as before.** Rejected by the advice: with consent gone there is no basis for holding them.

**Delete after a period in which the participant can change their mind.** Rejected (the developer): deletion is immediate. A delay keeps data after consent has gone. The pause is what someone unsure is offered instead, and three deliberate presses stand in for the delay.

**Delete the answers and keep the account, so the person can sign in and start again.** Rejected (the developer): withdrawing deletes the account too. Someone who wants to begin again signs up afresh.

**Keep the names and addresses of the people asked, with nothing attached.** Not done. The developer allowed that they "can be retained", and asked that anyone connected to other participants be kept. Coaches and observers have no account, profile or login: each is a name, and for an observer an address, on one participant's own list, held only for that participant's journey. Keeping them would mean details with no participant they belong to and no rule for removing them. The same person on another participant's list is another row, and is untouched.

**Record that a consent was withdrawn, for evidence.** Not done: the record would be about someone whose account has just been deleted at their request. Nothing is kept, not even that an account existed. To revisit if the adviser asks for evidence of withdrawal.

**End a pause after a time.** Rejected (the developer): a pause ends only when the participant resumes, or when a retention rule would have deleted the account anyway. There is no retention rule yet (ticket 62), so today nothing ends one.

## Consequences

- "Your consent" offers "Pause my pathway" while consent stands, and "Withdraw my consent and delete my account" whatever the participant's consent: agreed, paused, out of date or never given, since each has an account.
- Withdrawing is three presses from that link. The page says what is deleted and that it can't be undone, and offers the pause instead; "Continue" needs its tick; the last step needs DELETE typed, exactly. A refusal deletes nothing and says so. Afterwards the person is signed out, on a page saying it is done.
- What goes is everything that hangs from the account, by the database's own cascade: the name and when 18 or over was ticked; every consent; the responses with their answers and results; sealed letters; the people asked, with their addresses, links and what they sent; the coach, with their link and answer; group memberships and permissions; and what sign-in keeps. Every session signed in as them is deleted too, wherever it was opened. A test lists every table and fails if any row is left.
- What stays: the "Stay in touch" list, which belongs to no account and has its own consent; and copies in backups until those expire, which the page and the privacy notice say. How long a backup lasts is ticket 76's.
- A coach's or observer's link to a withdrawn participant is refused as any dead link is, naming nobody. An observer who had sent answers can no longer withdraw them through their link, since they are already deleted.
- A pause keeps everything. The pathway waits on the consent page, the coach's and observers' links are closed, and neither reminders nor the letter's email are sent, exactly as a withdrawal behaved before (ticket 45). Resuming is one press, "Resume my pathway", which records a fresh consent to the current text; if the text has changed since, the page asks them to read it and agree. The stored field is `Consent.paused_at`, renamed from `withdrawn_at`.
- An observer's own withdrawal (their answers deleted, their name left on the participant's list) and a coach's (deleted altogether, ADR 0024) were checked against the same advice and are unchanged: the answers and the acceptance rest on what is withdrawn, the name on the participant's legitimate interest in their own list.
- An account that can sign in to the admin is not deleted from this page, so a slip cannot leave the service with nobody to run it. An organisation's only admin can withdraw, which leaves it with none: open, for when organisations are set up.
- The consent text and the privacy notice say all this, and the consent version is 4, so anyone who agreed to version 3 is asked again. No real account existed at the change.
- The wording is a draft by the agent, for the content owner and the adviser (ticket 138).
