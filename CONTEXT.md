# Anville

> ✨ Produced with AI assistance during a design interview; terms were agreed with the team.

Anville is a configurable coaching-pathway engine and studio. Its first pathway is
*Whatever You Do*, a Christian vocational-calling journey.

This document is a glossary and nothing else. Decisions live in [docs/adr/](docs/adr/).
Behavioural reference for the prototype lives in [docs/prototype/](docs/prototype/).

## Language

### The product

**Anville**:
The engine that renders a pathway to a participant, and the studio in which a pathway is authored.
_Avoid_: the platform, the app, the workbook system.

**Studio**:
The authoring surface in which an author edits a pathway, previews it as a participant would see it, and publishes a new pathway version.
_Avoid_: admin, CMS, backend, builder.

**Whatever You Do**:
The first pathway. A Christian vocational-calling and discernment journey. Its copy calls the pathway a **journey**, a participant's self-assessment their **strengths evaluation** and an observer assessment an **evaluation**, and gives the name **workbook** only to a section's printable PDF, worked through on paper.
_Avoid_: WYD, the workbook, the calling workbook, the assessment (in its copy).

**Prototype**:
A client-side HTML sketch by the content owner of all or part of a pathway. A behavioural and content reference, never production architecture.
_Avoid_: v1, the old app, the demo, mock-up.

**Original prototype**:
The first prototype, covering the whole of *Whatever You Do*, from which the engine and the faithful port are built.
_Avoid_: the prototype (when another prototype could be meant).

### Pathway structure

**Pathway**:
A configured coaching experience: ordered sections and their content, rules and result behaviour.
_Avoid_: course, programme, questionnaire, workbook, journey (*Whatever You Do*'s copy word for it, not ours).

**Pathway version**:
An immutable snapshot of a pathway, and the exact thing a response is answered against.
_Avoid_: revision, release.

**Pathway document**:
The single versioned document holding a pathway version's content, instrument, measurement and presentation.
_Avoid_: config, schema, definition file.

**Faithful port**:
The pathway document that reproduces the original prototype without the content owner's later changes, kept complete alongside the pathway so the two can be compared.
_Avoid_: v1, original version, baseline document.

**Section**:
A top-level division of a pathway, presented to the participant as one unit of work.
_Avoid_: pillar, chapter, step, module.

**Part** (of a section):
A section that belongs within another, as the strengths evaluation belongs within Section 1. The sidebar lists it under that section and the hub doesn't list it. It has no completion of its own (it is complete once its gate passes), and leads back to that section.
_Avoid_: subsection, child section.

**Track**:
A participant-chosen, ordered list of a pathway's sections with its own hub. A section may belong to more than one track, and a participant's answers persist when they switch.
_Avoid_: journey, path, route.

**Block**:
A configured unit of content or interaction within a section. Some blocks capture a response; some do not.
_Avoid_: element, field, widget, component.

**Page**:
One of the parts an author may split a section into, reached by the participant one after another; the hub shows the section as one. A section not split is a single page.
_Avoid_: screen, step, sub-section.

**Hub**:
The engine-derived overview of a participant's track: its sections, their status, which are locked, and the next step. A section may carry its own heading and sentence, which the hub shows in place of the section's title while that section is the next step; nothing else in it is authored.
_Avoid_: dashboard, home, menu.

**Next step**:
The one section the hub points the participant at, the first neither complete nor locked, shown with its title and time estimate, or with the heading and sentence the section carries for when it is the next step.
_Avoid_: spotlight, banner, call to action.

**Hub side card**:
A section the hub shows as a card beside its list of sections (below it on a phone) rather than in the list, such as Walk with a coach. It is complete from the first time its gate passes, with nothing to press, and stays complete if its gate later fails.
_Avoid_: hub card, side section, right column, sidebar (the pathway's list beside a page).

**Wizard**:
A section a participant completes before first seeing the hub, shown page by page without the hub or the sidebar. Unless it is also once-only, it is afterwards listed in the hub as any other section.
_Avoid_: opening section, onboarding (one section's identifier), steps ("Step 2 of 3" is only the participant's counter).

**Welcome** (of a wizard):
The page a participant sees once they complete a wizard, greeting them by first name before it leads on to the hub. It is the wizard's last step, not a section or a page of one.
_Avoid_: landing page, thank-you page, home.

**Entry page**:
The engine's page every participant passes once, before any of a pathway's own pages, giving their first name, that they are 18 or over, and their consent. It belongs to the account, not to a pathway, and is neither a section nor a page of one; consent asked for again later is asked on its own page.
_Avoid_: the wizard's first page, first page, About you (its heading), sign-up step, onboarding.

**Once-only section**:
A section a participant completes once and never sees again: once complete, it leaves the hub, the sidebar and the count of sections, and its answers can be neither seen nor changed there. Before we begin is one.
_Avoid_: hidden section, one-time section, locked (it is not waiting on anything).

**Opening condition**:
Something other than a required section that must hold before a section first opens, such as the participant's coach having accepted, each with its own authored message. Once the section has opened it stays open, whatever happens to the condition later.
_Avoid_: gate (which governs completing a section, not opening it), prerequisite, unlock rule, waiting on the comparison (a block's, not a section's).

**Locked section**:
A section whose required sections are not yet complete, or whose opening conditions do not yet hold, so it cannot be opened. Being locked comes from section order and opening conditions; gates come from a section's own requirements for completing it.
_Avoid_: lock (as a noun), gate, padlock, block.

**Gate**:
A predicate that must pass before a participant may complete a section, together with the authored copy explaining which clause failed.
_Avoid_: check, validation, locked section. (The prior plans used "Gate" for delivery milestones; in this repo a milestone is a *milestone*.)

**Recap**:
A block that shows a participant's earlier answers back to them through a named view, with an authored message for when there is nothing to show yet.
_Avoid_: summary, snapshot, derived block.

**Signpost**:
A block that points to another part of the pathway, says where that part stands, and has one button that goes there. A **section signpost**, such as Section 1's card for the strengths evaluation, leads to a section. A **comparison signpost**, such as the one in Section 2, leads to the comparison. Its button does what the results page's button to the comparison does, and the hub and the Five trusted voices card each offer the same button and status.
_Avoid_: link, section link, comparison link, comparison card, dynamic card, "How others see you" (one pathway's title).

**Coach brief**:
The authored guidance for the coach's conversation with the participant about what they share: its purpose, length, questions to ask, what to look out for and what to avoid. The participant may read it too.
_Avoid_: mentor brief, briefing pack, session guide.

### Measurement

**Instrument**:
The scored set of items belonging to a pathway, distinct from the prose around it.
_Avoid_: assessment, test, survey, quiz.

**Item**:
A single scored statement within an instrument, carrying a permanent identifier.
_Avoid_: question, card, statement.

**Construct**:
A named quality an instrument measures. Items load onto constructs; items never carry a score themselves.
_Avoid_: dimension, axis, trait, category, pillar.

**Bucket**:
One of a pathway's named, ordered piles items are placed into, from weakest to strongest: five in the faithful port, seven in *Whatever You Do*.
_Avoid_: pile, band, tier.

**Assessment**:
One person's answer to the instrument, made by *placing* each item in a bucket and, where the pathway has it, then *fine-tuning* its value. A participant's own is their **self-assessment**; an observer's about them is an **observer assessment**.
_Avoid_: sort, sorting (for the answer or the step), ratings, test.

**Placement**:
One item's bucket and value within an assessment: its fine-tuned value, or, where the pathway has no fine-tuning, its bucket's own.
_Avoid_: rating, card.

**Haven't seen this**:
The eighth place an observer can put an item, beside the buckets, for something they have not seen the participant do. It is not a bucket and is not scored: an item placed there is left out of that observer's results, as if it had not been shown. An observer who sends with any item in a bucket still counts toward the minimum number of observers; one who placed every item here has nothing to add, so counts toward no minimum and is left out of the comparison, though what they sent is kept and can be withdrawn.
_Avoid_: skip (the tie-break's word), not sure (the middle bucket's), unscored bucket.

**Compositional score**:
A score expressed as a share of a grand total, so only relative shape survives and absolute strength is discarded. The prototype's profile is compositional; the plans call the same property *ipsative*.
_Avoid_: normalised score, percentage score.

**Tie-break**:
The few "Which is more true of you?" pairs a participant answers straight after their self-assessment, before their results, when it leaves the leading constructs of one framework or both too close to call. Any pair may be skipped ("Neither is more true of me") or answered "Both are right"; either leaves it tied, and each is kept as given. Observers never get one.
_Avoid_: tiebreaker, decider, play-off.

**Too close to call**:
A framework whose leader's share is no more than a small percentage above another construct's share. Only a framework too close to call gets a tie-break.
_Avoid_: tied (alone, for the whole profile), level.

**Flat**:
A framework in which every construct's standing is "Present" or "Strong": none leads and none is little used.
_Avoid_: even, balanced (the tie-break's word for an outcome).

**Generalist**:
A participant whose result, as shown, is flat on both frameworks: a sort flat on both, which gets no tie-break, or a result the tie-break re-weighted flat on both with no framework separated. They are told so in their results, after the prototype's "Two flat profiles is itself a finding".
_Avoid_: all-rounder, flat profile (for the person).

### People

**Participant**:
The person completing a pathway, who owns their responses and controls what is shared.
_Avoid_: user, client, respondent, coachee.

**Display name**:
The name a participant gives at sign-up, kept on their account, by which their own results, their observers and their coach name them. Never unique, and never used to find anyone. An account without one is named by the part of its email before the @.
_Avoid_: username, first name (the sign-up form's label, not the concept), nickname.

**Observer**:
An invited person who answers the pathway's instrument *about* a participant, in wording addressed to them, without an account.
_Avoid_: trusted contact, respondent, rater, referee.

**Invitation**:
A participant's revocable, expiring grant to one named person to act as an observer, or to their coach to accept or decline the coach's commitments, carried by a link unique to that person. Each kind of link works only for its own. Once accepted, a coach's link also shows the participant's results and comparison while the participant consents.
_Avoid_: invite link, survey link, access code.

**Reminder**:
The system's weekly email to an observer who has not sent, while their invitation's link works and answer collection is open, until they send or ask to stop. The only message the system sends an observer; the participant shares every link themselves.
_Avoid_: nudge, chaser, invitation email, notification.

**Coach**:
A person the participant names to walk alongside them, who draws out the participant's own conclusions rather than passing on their own experience, and who receives only what the participant chooses to share.
_Avoid_: mentor, guide, supervisor.

**Content owner**:
The person who owns the content and direction of *Whatever You Do*, and who writes its prototypes.
_Avoid_: client, product owner, prototype builder.

**Author**:
The person who writes and edits a pathway. Assumed non-technical.
_Avoid_: admin, editor, content manager.

### Groups

**Deployment**:
One running Anville, with its own host, database, domain, users and pathway. Should tenancy come, it separates deployments, never organisations.
_Avoid_: instance, tenant (for an organisation), site.

**Operator**:
Whoever runs a deployment, with access to its database and the operator's admin. Creates organisations and grants admin rights, and can read everything a deployment holds.
_Avoid_: admin, superuser, platform owner.

**Organisation**:
A church or ministry that gathers participants into groups within a deployment and follows their progress. A participant may belong to several.
_Avoid_: tenant, client, account.

**Organisation admin**:
A person given rights over an organisation and all its groups: to make groups, share their join links, and see their members' progress and combined results.
_Avoid_: admin (on its own), organiser, owner, leader.

**Group admin**:
A person given the same rights over one group only.
_Avoid_: admin (on its own), group leader, facilitator.

**Group**:
A set of participants gathered within an organisation, of one type: a **cohort**, who work through the pathway together over a season, or a **team**, who serve together. A participant may be in several groups, and keeps one response across them all.
_Avoid_: class, course, team (for a group of any type).

**Member**:
A participant who has joined a group. Belonging to an organisation means being a member of one of its groups.
_Avoid_: enrollee, student, user.

**Join link**:
A group's link, shared by its organisation or group admins, by which a person signs up to the deployment and joins that group in one go, or joins it if they already have an account.
_Avoid_: invite link, invitation (the participant's link to an observer or coach), enrolment code.

### Responses

**Response**:
A participant's or observer's persisted set of answers to one pathway version.
_Avoid_: submission, result, entry.

**Answer**:
One block's captured value within a response, keyed by that block's permanent identifier.
_Avoid_: field value, datum.

**Sealed letter**:
The letter a participant writes to their future self at the end of the pathway, held back from the moment they finish that section until a date they pick, three months to two years on. From that day it opens in place for them to read, and an email to their own address says it is ready. Sealing holds it back from the participant, not from the operator.
_Avoid_: time capsule, scheduled letter, delayed email, locked (a section's word).

**Result**:
The scores and presentation computed from an assessment against the pathway version it was answered on. A **self-result** comes from a self-assessment and is persisted once rather than recomputed. An **observer result** comes from one observer assessment and is worked out when needed, never stored or shown on its own. The comparison's spread shows each observer's standing and a dot at their share for one construct at a time, each construct's in ascending order on its own, so no observer result can be put back together from it.
_Avoid_: report, profile, profiling, outcome.

**Re-weighted result**:
A self-result with the tie-break's answers applied, by a second named scoring method, once every pair is answered or skipped. It is stored beside the self-result, which is kept, and is what the participant's results and comparison show.
_Avoid_: rescored result, adjusted result, final result.

**Retake**:
A participant's sorting the strengths evaluation again, from their results. It deletes their sort, its result and its tie-break and every observer assessment of them, and opens answer collection again; the sections they finished stay finished and the comparison stays viewed.
_Avoid_: redo, reset, start over.

**Standing**:
Where a construct's share sits against an even share of its framework, said in a word from the pathway document, such as "Leading", "Strong", "Present" or "Less used". Results and the comparison show standings, never percents. In the document, a standing's thresholds are its `bands`, as the agreement's are; on the page it is always a standing.
_Avoid_: band (the agreement's word, and a bucket's synonym to avoid), level, rating.

**Observer average**:
The observer results for one participant averaged, with every number hidden below the minimum number of observers.
_Avoid_: aggregate, observers' result, others' profile.

**Comparison**:
A participant's self-result beside their observer average: each construct's two standings, and whether others see it higher, lower or much the same.
_Avoid_: gap analysis, 360.

**Answer collection**:
The period in which a participant's observers may send their observer assessments. It **freezes** when the participant first asks to see a comparison with at least the minimum number of observers' answers in (pressing the button, not loading the page), after which no observer assessment is accepted, and unfreezes if withdrawals leave fewer than the minimum number of observers, until the next such press.
_Avoid_: collection (on its own), answer window, lock, closing.

**Viewed**:
What a participant's comparison is once they have pressed through to it with at least the minimum number of observers' answers in. It stays viewed whatever answer collection does afterwards, and after a retake. The first such press also freezes answer collection, but the two are separate: when collection unfreezes, the comparison is still viewed. Any press through to the comparison, including one below the minimum, is a **visit**, and sharing with the coach depends on a visit. Opening the comparison's address directly counts as neither.
_Avoid_: seen, opened, unlocked, visited (for viewed), frozen (for viewed).

**Waiting on the comparison**:
What a block is while the participant can see it but cannot answer it because the comparison has not been viewed yet, as with Section 2's reflection. Once the comparison is viewed, the block can be answered from then on. When the only open work in a section is waiting this way, the hub's next step skips that section. The participant's copy says such a block "opens", but its section is not locked.
_Avoid_: opening condition, locked, opens (outside the copy), held back (what a section signpost can do to the blocks after it, which it hides).

**Enrolment code**:
A shared code that admits a person to sign up to a deployment, required unless the deployment turns it off or the person arrives by a join link. It grants access only and never stands in for consent.
_Avoid_: invite code, access code, password.

**Consent**:
A participant's explicit, withdrawable agreement to how their answers are processed, recorded against the version of the text they agreed to and kept separate from enrolment. **Withdrawing** it deletes the participant's account and everything kept because of it, at once (ADR 0028).
_Avoid_: opt-in, agreement, terms.

**Pause**:
A participant's choice to close their pathway while keeping everything: the pathway waits on the consent page, their coach's and observers' links are closed and nothing is emailed, until they resume. It is not a withdrawal of consent, and nothing ends it but the participant (ADR 0028).
_Avoid_: withdrawal, suspension, deactivation.
