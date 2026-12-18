# 135: The first pages someone asked to rate a participant sees

**What to build:** "You've been invited" opens with four dense paragraphs in a box: "This isnt very appealing UX for the first thing the trusted contact sees". On the next page "Bookmark this link, it's yours" sits above the sort and "distracts from the UX" (feedback, "24-26 Nov feedback", images 61 and 62). Both get out of the way of the task without anyone being told less than they must be.

**Blocked by:** None. It was to wait on 139 (H1), since the note is what an observer is told before answering; built first at the developer's word, on 18 Dec, keeping everything the note said, so 139 changes its words where the advice asks

**Status:** resolved

**Handed over:** the content owner's check of the one clause changed in "In brief", and the email's words, to 138

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Observers (ADR 0005); Legalities are parked, not forgotten

- [x] The landing page opens with who is asking, what is asked and how long it takes, in a few lines, above the button
- [x] What must be said before answering is still said before answering, in the form decided below, and nothing an observer is told today is lost from the privacy page
- [x] The observer's own link is offered where decided below, and can still be copied at any time before and after sending
- [x] The changed wording is in the wording changes document

**Context**

- The note was tidied in ticket 109 and set in paragraphs on 19 Nov; this is its third raising.
- The observer's own link replaces the one they were sent, which stops working once opened, so it is the only way back to an unfinished evaluation and, without a reminder email, to withdrawing.

**Built**

- Built on 18 Dec, once the decisions below were answered. Needs `migrate`; a new pathway version, so load the pathway again; rebuild the frontend.
- The landing page shows the document's `invitation` and `in_brief` in the page's own text, and its `privacy_notice`, everything an observer was told before, as a pop-up that "More details" opens. With JavaScript off the link shows it in place, so it is there to read before the button either way. A document that gives the notice alone, as the faithful port, shows it whole in its box as before.
- These two passages may mark up italics and two kinds of link (`_words_`, `[words](privacy)`, `[words](details)`); everything else in them is plain text.
- One clause of the content owner's "In brief" was changed, since it said less than is true: the participant sees each person's answers without a name as well as the average. The sentence from the old first paragraph about sending "Haven't seen this" for everything is kept, in the pop-up.
- The observer's own link is a line under the sort, with "Copy it", and "have it emailed to you" where the participant gave an address for them that mail can reach. The email goes only to that address, which no page shows, at most once in ten minutes, and the page is not reloaded, so cards placed are kept. Once they have sent, the "Bookmark this link" box shows above the thanks as before, as it is then the way to withdraw.
- The email's words are the engine's, not the pathway's, as "Withdraw my answers" is.
- Tests agreed with the developer (18 Dec): the landing page links to the privacy notice and holds the fuller notice; the own link is under the sort and still there to copy; it is emailed only to the address given, which no page shows; not twice in quick succession; not offered or sent with no address or a made-up one.
- Manual check: `docs/manual-checks.md`, "18 Dec: the first pages someone asked to rate a participant sees".

## Decision Required

- **What stays on the first screen, and what moves behind "What happens to my answers?" or to the privacy page?** The first screen's first paragraph should explain what is being asked and what happens with it, without addressing privacy concerns: remove ", with nothing to adjust afterwards" as the observer doesn't know about that historic change. Change "quoted text" to _italics text_ throughout. Change the wording of the second-last sentence: "If you don't feel you have enough experience of Ed to place any of them, then just choose _Haven't seen this_ for all of them." Then a second paragraph should explain: "This feedback is confidential but for the process to work Ed needs to see summaries of it. How it is handled, and how it is processed in terms of privacy law is described in detail in our [privacy policy](link...). In brief: Ed will only see a summary of the average answers given by multiple people, when a few people have answered, and won't be told who answered what for each question. If you change your mind and want to withdraw your answers, you can do so. [More details](link to pop-up with fuller explanation including mechanisms to withdraw...)".

- **Where does the observer's own link go?** _To be answered by the developer._ A single line under the sort ("Need to come back later? This link will open this page up again; [have it emailed to you](link to pop-up to confirm email and send it...)").
