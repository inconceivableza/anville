# 130: The spiritual direction enquiry says who is coming, why and from where

**What to build:** "Enquire about spiritual direction" opens an email with only a subject (ticket 123). The content owner wants "something ever so slightly more to make the referral work (so Mike knows who he's getting and why and where from) but no more than that", and a more formal address in time (feedback, "24-26 Nov feedback", its first point).

**Blocked by:** 123 (The homepage: "at least 95%" and Go further), A1

**Status:** resolved

**Handed over:** confirming the address with the spiritual director before publishing, to 138

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice

- [x] The enquiry reaches the spiritual director saying it comes from Whatever You Do, and prompts the visitor for who they are and why they are asking, in the wording agreed below
- [x] The site still sends and keeps nothing itself, unless the decision below says otherwise, in which case the privacy page says what is kept
- [x] The address is kept in one place, so the more formal one replaces it with one change
- [x] The new wording is in the wording changes document

**Context**

- Built on 18 Dec, once the decisions below were answered. The site still sends and keeps nothing.
- The address is in one module and in no template. The homepage links to an address of our own, which sends the browser on to the `mailto:`, so the page holds no email address and no `mailto:` for a program to collect, and the link works without JavaScript. A program that follows the link is still given the address: this hides it from reading the page, no more.
- Tests agreed with the developer (18 Dec): no page holds the address or a plain `mailto:`. The enquiry's own test now follows the link and reads the subject and the opening words.
- Still to do before publishing: the content owner confirms with the spiritual director that their own address may be used (carried to 138).
- Manual check: `docs/manual-checks.md`, "18 Dec: the church's website and size, and the enquiry's opening words".

## Decision Required

- **What should the enquiry say or ask?** The email opens with a short body the visitor completes, "Hi Mike, I found you through Whatever You Do. My name is … I'm asking about spiritual direction because …".
- **Is an email the visitor sends themselves enough, or should the site take the enquiry in a form?** The email the visitor sends themselves is enough
- **The more formal address:** Keep the personal email address for now; this should preferably be obfuscated so that it's not obviously scrapable from the page.
- **Has the spiritual director agreed to their address being on a public page?** Assume yes, will be confirmed before publishing.
