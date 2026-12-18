# 144: The few answers kept for analysis, with the participant's consent

**What to build:** The content owner wants to see how the course is working (ticket 138, 18 Dec): each participant's starting and closing ratings, how long they took from start to finish, how many of the people they asked gave feedback, declined or said they hadn't seen enough, and whether a coach accepted. It rests on consent (ticket 139, the developer, 18 Dec): a switch at the bottom of the rating screens, which the participant can turn off.

**Blocked by:** 139 (The privacy notice says the legal bases, the rights and the safeguards), H1, for the notice's words; the decisions below

**Status:** needs-info

**Sprint:** 3e (end not yet set)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Legalities are parked, not forgotten; Participants, access and consent (ADR 0004)

- [ ] The starting ratings' page and the closing ratings' page each end with the switch, in the wording and starting position decided below; changing it on either changes it for both, and it is recorded with when it was last set
- [ ] The people who run the service can copy out, for participants whose switch is on and no others, one row each: the five starting and five closing ratings, the days from start to finish, the counts of people who answered, declined and said they hadn't seen enough, and whether a coach accepted, with no name, address or other answer
- [ ] Turning the switch off takes the participant out of the next copy; pausing or withdrawing consent does too
- [ ] The privacy notice and the consent text say what is analysed, on what basis and how to stop it, the consent version is raised, and the DPIA (ticket 141) covers it
- [ ] An ADR records it; the wording is in the wording changes document

**Context**

- Nothing is analysed or copied out today but the "Stay in touch" list.
- "Declined" and "hadn't seen enough" are today one thing: someone who puts every card in "Haven't seen this" is counted as having declined (ticket 120). The copy can give that one count, and those who never replied as another.
- Ratings are about the participant's faith and sense of calling, so special category data: explicit consent (Article 9(2)(a)).

## Decision Required

- **Does the switch start on or off?** _To be answered by the developer, with the adviser._ The developer asked that the participant "be able to opt out", with the use "marked consent". Those pull apart: consent under UK GDPR must be an action the person takes, so a switch that starts on and must be turned off is not consent (Article 4(11); recital 32, "pre-ticked boxes or inactivity should not constitute consent"). Options: **start off, and ask** (valid consent; fewer will switch it on); or **start on, as an opt-out**, which needs a basis other than consent (legitimate interests), and an Article 9 condition for special category data that legitimate interests does not give, so it would only work on data made anonymous before anyone looks. Suggested: start off, with one plain sentence asking.
- **The switch's words:** _To be written or approved by the content owner._ A suggestion: "Let Whatever You Do use my ratings, without my name, to see how the course is working."
- **Who may copy the list out, and where:** _To be answered by the content owner._ Suggested: the admin's export, as for "Stay in touch", for those who can sign in there.
- **Is a row ever tied back to a person?** _To be answered by the content owner._ Suggested: no; no name, address or account id in the copy.
- **Does it start counting for people already part-way, or only for new participants?** _To be answered by the developer._
