# 126: "About you" without "What this means"

**What to build:** "About you" showed the consent text in a "What this means" box under a tick that already links to the privacy notice (feedback, "24-26 Nov feedback": "Do we need both 'what this means' and privacy policy separately?"). The box goes; the text stays on the consent page, where people review it, withdraw and agree again.

**Blocked by:** None (can start immediately)

**Status:** resolved

**Handed over:** the four things the box said that the privacy notice doesn't, to 139

**Sprint:** 3e (built 1 Dec, before its ticket)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Participants, access and consent (ADR 0004)

- [x] "About you" has the tick and its link to the privacy notice, and nothing under it
- [x] What is recorded is unchanged: the version stands for the consent text and the privacy notice together and stays at 3, so nobody is asked again (notes on ADRs 0004 and 0021)
- [x] A press on a page drawn before the version changed is still refused, saying that what is agreed to has changed, with a link to the notice
- [x] The changed wording is in the wording changes document
- [ ] Whether the privacy notice should say the four things only the box said is answered (… carried to 139)

**Context**

- Written after the build, on 18 Dec, from the commit `09c1896` on the branch `feedback-1-dec`.
- The four things, listed in the wording changes document under "Onboarding: "What this means" (1 December)": that agreeing is up to you; that someone who doesn't agree has only their account kept; that they can agree later; and a version number.
- Manual check: `docs/manual-checks.md`, the consent lines amended on 1 Dec.

## Decision Required

None for what was built. The open question is ticket 139's.
