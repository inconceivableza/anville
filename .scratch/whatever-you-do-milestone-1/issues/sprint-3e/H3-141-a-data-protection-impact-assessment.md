# 141: A data protection impact assessment

**What to build:** Legal advice (`dpia.md` at the repository root, 18 Dec) asks whether a data protection impact assessment will be done before launch, and thinks one "may well be required" (Article 35): several features of the platform are ones the ICO's guidance treats as signs of high risk, and "even if one is not strictly required, it would be a good place to record the decisions above." Write it, before any real participant.

**Blocked by:** 62 (Before real participants: the minimum for data protection), for retention and the agreements; the controller and the suppliers are named (18 Dec), so a draft can start

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten

- [ ] A DPIA exists, kept with the project's documents, following the ICO's template: what is processed and why, necessity and proportionality, the risks to people, the measures that reduce each, and what risk remains
- [ ] It covers each feature the advice names: special category data about faith, health and hard times; evaluating people, through the strengths evaluation and the ratings from others; data about raters and coaches who never signed up; results shared with a coach, where the participant chooses; and the people running the service being able to reach everything stored, sealed letters included
- [ ] It records the decisions of tickets 139 and 140 (the legal bases, with a balancing test for each use resting on legitimate interests, and what withdrawal means), and what changes once the platform is offered to other churches
- [ ] The controller has signed it, with a date to review it, and the adviser has seen it; if high risk remains that can't be reduced, the ICO is consulted before launch
- [ ] The spec's parked legal items are updated, and ticket 62's one-page assessment is replaced by this one

**Carried from 62**

- It treats everything a participant writes as possibly about faith or health

**Context**

- The advice counts five signs of high risk; "where more than one of these applies, a DPIA is usually expected, and the scale will grow once the platform is offered to other churches".
- A draft can be written by an agent from the privacy page, the ADRs on consent, observers and the coach, and the code, for the controller to correct. The judgements in it are the controller's.

## Decision Required

- **Will a DPIA be done before launch?** Yes: a DPIA will be conducted prior to launch (the developer, 18 Dec).
- **Who is the controller, and who signs it?** New Community Church is the controller. There will be an agreement outsourcing the processing to Inconceivable R and D, as its processor (the developer, 18 Dec). _Who signs the DPIA for New Community Church: to be answered by the controller._
- **Is there a data protection officer, or someone whose advice the DPIA records?** _To be answered by the controller; the adviser, if they agree._
- **Should participants, raters or coaches be asked for their views, as Article 35(9) suggests where appropriate?** _To be answered by the controller._ (The first testers could be.)
- **Can staff access to everything stored, sealed letters included, be reduced** (letters encrypted until their day, access logged, fewer people)? _To be answered by the developer and the controller; any change is a ticket._
- **How long each kind of data is kept:** A finished participant's, for 12 months, unless they choose to keep it (the developer, 18 Dec; ticket 145, ADR 0030). _An unfinished journey's, the "Stay in touch" list's and backups': still open (tickets 62 and 76)._
