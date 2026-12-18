# 132: The coach check treats "not sure" more gently

**What to build:** A few "not sure" answers about a possible coach gave "Try someone else", which "feels a bit too directive an answer for just 'not sure'", with no way to choose the person anyway (feedback, "24-26 Nov feedback", image 60). "Not sure" on whether they share the faith should still stop; other "not sure" answers should get a more neutral response, and an amber result should let the participant go ahead.

**Blocked by:** None (can start immediately)

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Implementation Decisions › Coach

- [ ] The check's result follows the rule decided below, worked out from which questions the pathway marks critical, in both pathways or in *Whatever You Do* alone as decided
- [ ] A result that is not a stop lets the participant choose the person anyway, after showing which answers gave pause and why
- [ ] A stop still offers no way to choose the person
- [ ] The result's new heading and sentences are in the wording changes document

**Context**

- Today: any No to a critical question, two or more Nos, or three or more answers that are not Yes, stops ("Try someone else"). Any other answer that is not Yes asks for a second thought, which can be overridden; all Yes proceeds. The screenshot is three "not sure" answers, none of them critical.
- The rule is the coach-selection prototype's, so a change departs from it; the faithful port keeps the prototype's unless decided otherwise.

## Decision Required

- **What stops ("red")?** _To be answered by the content owner._ A suggestion: any No or "not sure" to a critical question, or two or more Nos. Which questions count as critical for "not sure": the faith question alone, as the feedback says, or every critical one?
- **Do any number of "not sure" answers to the other questions stay amber?** _To be answered by the content owner._ (Today three stop.)
- **The amber result's wording, in place of "Try someone else":** _To be written or approved by the content owner._ A suggestion: heading "Worth a second thought", buttons "Choose [name] anyway" and "Think about someone else".
- **Does the faithful port change too?** _To be answered by the developer._
