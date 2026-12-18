# 142: The demo notice says how to find the demo shortcuts

**What to build:** The demo shortcuts (ticket 113) are hidden until Alt is held for a second, or the page's title is pressed and held, which the first testers have no way to know: the content owner asked for "a backdoor" without having found them (feedback, "24-26 Nov feedback"). The demo notice says how, and offers a press that does it.

**Blocked by:** None (can start immediately)

**Status:** resolved

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Sprint 3d: the code review and the 30 October feedback

- [x] On a page that has a hidden demo control (the hub, a participant's sort, an observer's sort), the demo notice ends with a short sentence saying to hold Alt (Option), or to press here, for the demo shortcuts, and pressing it reveals them as holding the key does
- [x] The sentence shows only where demo tools are on and only on a page with something to reveal; no other page's notice changes
- [x] It works on a tablet or phone, where there is no key to hold, and is reached and pressed by keyboard
- [x] The new wording is in the wording changes document

**Built**

- Built on 18 Dec. The sentence is in both forms of the demo notice and comes hidden, as the shortcuts do; the page's script shows it only where there is a shortcut to reveal, so with JavaScript off, when holding the key does nothing either, it never shows.
- Tests (the build's choice, as the developer asked to proceed once a ticket's questions are answered): a demo's notice carries the sentence and its press, hidden; with no notice set, nothing does. Tried in Chromium on the hub: the press shows "Open a section (demo only)".
- Manual check: `docs/manual-checks.md`, "18 Dec: the demo notice says how to find the demo shortcuts".

## Decision Required

None. Answered in ticket 138 (the content owner, 18 Dec): "Add a brief sentence to the demo header: Hold <key> or click here for demo shortcuts."
