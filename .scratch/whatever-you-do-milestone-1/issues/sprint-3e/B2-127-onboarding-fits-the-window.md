# 127: Onboarding fits the window

**What to build:** On the content owner's iPad the photo and the five questions of "Where are you coming from?" both had to be scrolled, and "Welcome" sat partly out of view (feedback, "24-26 Nov feedback", images 55 and 56). Each onboarding page fits the window where its content can, and on a narrow screen the photo is a strip that keeps what matters in view.

**Blocked by:** 112 (Before we begin's reasons and photos)

**Status:** resolved

**Handed over:** the hand check on a real iPad, to 138

**Sprint:** 3e (built 1 Dec, before its ticket)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice

- [x] On an iPad the onboarding pages are as tall as the window, and no longer slide up beneath the demo strip
- [x] Below 900px wide the photo is at most a quarter of the window's height, and each photo keeps what matters in view by a focal line of its own, the file unedited
- [x] Spaces between a step's parts grow only into height left over, so they never make a page scroll
- [x] "Where are you coming from?" fits a large screen, and an iPad on its side, without scrolling
- [ ] The pages are checked by hand on a real iPad, where Safari's toolbars can't be tried in a test (… carried to 138)

**Context**

- Written after the build, on 18 Dec, from the commits `532e07f`, `e54baca`, `bb9c36b`, `9713660` and `6bf2c92` on the branch `feedback-1-dec`; each commit's message gives the window sizes tried, in Chromium and WebKit.
- Still scrolls, by design or by a little: "Before we begin" and the ratings on a phone; the ratings at 1024 x 700, by under 60px.
- Manual check: `docs/manual-checks.md`, "1 Dec: the onboarding's layout".

## Decision Required

None.
