# 137: The end of the pathway congratulates

**What to build:** With all six sections complete the hub says "Nothing is waiting for you right now. You've completed everything that's open. Check back soon.", which "feels a bit off as a final screen - shouldn't it be a bit more 'congratulations' and 'share this with a friend' type messaging?" (feedback, "24-26 Nov feedback", image 71).

**Blocked by:** None (can start immediately)

**Status:** resolved

**Handed over:** the invitation's and the feedback link's words, and a feedback address, to 138

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Engine: sections, tracks, gates, progress

- [x] Once every section is complete, the hub's panel congratulates the participant, in the pathway's own words, and says when their letter opens if one is sealed
- [x] It offers the sharing decided below
- [x] "Nothing is waiting for you right now." still shows where sections remain and none is open
- [x] The wording comes from the pathway document, in a new version, and is in the wording changes document

**Context**

- Ticket 22 (Sections 4 and 5 and the closing summary, unassigned) plans a closing summary; this is only the hub's panel.

**Built**

- Built on 18 Dec, once the decisions below were answered. The wording is the pathway's (`presentation.finished`), so a pathway that words none keeps "Nothing is waiting for you right now."; a new pathway version, so load the pathway again.
- It shows once every counted section is complete. The letter's sentence shows only while a letter is sealed and not yet open. It says the letter "opens" on its day and that an email will say it is ready, since the email never carries the letter.
- Sharing is three ways under one button, which open without JavaScript: an email the participant sends themselves, the homepage's link to copy, and an invitation to copy. The link is the homepage's, the same for everyone. The site sends nothing.
- Feedback is an email of the participant's own, to the deployment's feedback address (`ANVILLE_FEEDBACK_EMAIL`, `email.feedback` in the chart), or else the address the site's own email comes from (the developer, 18 Dec).
- The share button's label, the invitation, the email's subject and "Email us your feedback" are the agent's drafts, on the wording changes document.
- Tests agreed with the developer (18 Dec): the finished hub congratulates and says the letter's day, and says nothing of a letter where none is sealed; it does not show while a section remains; sharing and feedback carry nothing of the participant; feedback falls back to the from address.
- Tried in Chromium at 1280 and 375px against a database of the agent's own.
- Manual check: `docs/manual-checks.md`, "18 Dec: the hub once everything is finished".

## Decision Required

- **The congratulation's heading and sentence:** You've finished working through Whatever You Do. Well done for putting in the effort, we hope this was helpful to you!
- **What does "share this with a friend" do?** A standard Share-style button that offers to share via email, copy a link, or copy a text invitation to share on other social media.
- **Does it say anything of what comes next** (the coach, the letter's day, their church)? Yes; explain that the letter will be sent and the day it's going to be sent on, and "we hope that this process and the conversations with your coach and other people in your community were rewarding and will continue in the future. Let us know if you have any feedback or suggestions on how Whatever You Do could improve!" with an email link to send feedback.
