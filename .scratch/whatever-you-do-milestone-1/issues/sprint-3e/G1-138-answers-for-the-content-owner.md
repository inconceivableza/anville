# 138: Answers for the content owner, and the questions back

**What to build:** Seven points of the 24–26 November feedback ask how something works rather than for a change. Each is answered to the content owner in one go, with the decisions tickets 129 to 137 and 139 to 141 wait on put to them at the same time, and each reply recorded where the work that needs it will find it.

**Blocked by:** None (can start immediately)

**Status:** ready-for-human

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice

- [ ] The content owner has the answers under Context, and has said of each whether it stands; any change asked for is a ticket
- [ ] The developer's double-check of the quick check and the tie-break coming up one after the other (comment of 1 Dec on the feedback document) is done, and its result told
- [ ] What the content owner wants to analyse from onboarding's and other answers, and who may see it, is answered, and the work ticketed (see below)
- [ ] Each "Decision Required" of tickets 129 to 137 and 139 to 141 is put to whoever it names, the reply written into that ticket, and its status moved on from `needs-info`
- [ ] The content owner has seen the 1 December wording changes, and the checklist's "24-26 Nov feedback" section is ticked to match

**Carried from 135**

- [ ] The content owner has checked the clause changed in the observer's "In brief" (the participant sees each person's answers without a name, as well as the average), and the words of the email that sends an observer their link

**Carried from 145**

- [ ] The content owner has seen the email that says data is due to be removed and the words on "Your consent" about keeping it (the wording changes document, 18 December)

**Carried from 137**

- [ ] The content owner has rewritten or approved the invitation a finished participant can share, the share button's and feedback link's words, and given an address for feedback (until then it goes to the address the site's email comes from)

**Carried from 140**

- [ ] The content owner and the adviser have seen the draft wording for pausing and withdrawing (the wording changes document, 18 December), and their changes are made; with the adviser: whether any record that someone withdrew should be kept (none is), and what a pause means for consent

**Carried from 130**

- [ ] The content owner has confirmed with the spiritual director that enquiries may go to their own email address, before the homepage's "Go further" is published; the more formal address replaces it when there is one

**Carried from 127**

- [ ] Onboarding's four pages are checked on a real iPad, upright and on its side, with Safari's toolbars showing and hidden: none slides under the demo strip, and "Where are you coming from?" shows all five statements without scrolling

**Context**

The answers, as the build stands on `feedback-1-dec`:

- **A back door through stages 2 to 5** (feedback: "It's a right faff to test stages 2 through 5"). It exists on the demo site (ticket 113): on the hub, hold Alt (Option) alone for a second, or press and hold the page's title on a tablet or phone, then "Open a section (demo only)" and "Complete what it needs". To ask: is that easy enough to find, or should it show without the hold on the demo site?
- **The matched-pairs check never comes up for trusted contacts.** By design: the quick check is for the participant's own sort only. To ask: should people rating someone get it too?
- **"Which is more true of you?" after the matched-pairs check** (image 58). They are two different things. The quick check shows pairs of the participant's own answers that sit far apart, to change if they look wrong. The tie-break comes after scoring, when the top results are too close to call. Both can come up in one evaluation. To do first: the developer's double-check.
- **Section 3 stays locked after the evaluation** (image 59). Deliberate: it opens once the coach has accepted, not once one is invited (ADR 0019). To ask: "are we happy with that?"
- **How people know to come back for their letter** (image 69). On the day they picked, an email to their own address says it is ready; the email never carries the letter (ticket 104). The daily job that sends it was off on staging until 18 Dec, when the developer switched it on in staging's settings; it sends from the next deploy, each morning, and not to addresses at example domains.
- **Whether the closing questions show the starting scores** (image 70). No: they start empty, and the screenshot shows the tester's own new answers. Ticket 56 (before-and-after ratings, untriaged) would show the two side by side, after answering; to ask whether that is still wanted, and triage 56 to match.
- **Where "Before we begin" and other data goes** ("I don't know where this (or any other) data goes, in terms of being able to access and analyse it later?"). It is in the app's database, reachable only by the people who run the service, and only directly: the admin lists and copies out the "Stay in touch" sign-ups and nothing else, so nothing a participant answers is copied out or analysed today. Any analysis is a new use of the data, so it belongs in the privacy notice and the DPIA (tickets 139 and 141) before it is built.

## Answer

Where each reply of 18 Dec went:

- The demo shortcuts' sentence in the demo notice: ticket 142.
- No quick check for people rating someone: nothing to build; the design stands.
- Section 3 no longer waiting for the coach, with a reminder from Section 3 onwards: ticket 143, which asks where the reminder goes.
- The starting and closing ratings side by side, from the finished hub: ticket 56, now in this sprint.
- What is analysed: ticket 144, with the consent switch asked for in ticket 139.

## Decision Required

- **Is the demo shortcut's hold-to-reveal acceptable for the first testers?** Add a brief sentence to the demo header: Hold <key> or click here for demo shortcuts.
- **Should people rating someone get the quick check?** No
- **Is Section 3 waiting for the coach's acceptance still right?** This shouldn't be enforced, but any section from 3 onwards should contain a reminder that you're still waiting for the coach to connect, propose options as to where.
- **Should the starting and closing ratings ever be shown side by side (ticket 56)?** Yes, on the finished screen: "If you're interested, have a look at how you answered the questions about calling at the beginning and end of this process" linking to a page showing them.
- **What should be analysable, by whom, and in what form** (a copied-out list, counts only, with or without names)? The minimum analysis required for now:
* Answers to the starting and closing ratings, along with:
  - How long the process took from start to finish
  - How many observers gave feedback / declined / said they hadn't seen enough
  - Whether a coach accepted

