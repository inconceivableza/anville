# 125: The sign-up page says why an email address can't be used

**What to build:** An address typed with "/" for "." was refused, rightly, with nothing to say why (feedback, "24-26 Nov feedback", "signup page"): the browser's own bubble showed and went. The page says what is wrong and keeps saying it until the address is corrected.

**Blocked by:** None (can start immediately)

**Status:** resolved

**Sprint:** 3e (built 1 Dec, before its ticket)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice

- [x] An address the browser refuses gets the site's own words above the field, the focus in the field and nothing typed lost; they go once the field is left with an address the browser accepts
- [x] An address the browser accepts and the site can't use is refused by the server in the same words
- [x] Without JavaScript, and for an empty field, the browser's own message is unchanged
- [x] The message's example address is not one a demo suggests (ticket 113)
- [x] The changed wording is in the wording changes document

**Context**

- Written after the build, on 18 Dec, from the commit `d5fc1ac` on the branch `feedback-1-dec`.
- Manual check: `docs/manual-checks.md`, "1 Dec: Go further, the waitlist's question and the sign-up page's email".

## Decision Required

None.
