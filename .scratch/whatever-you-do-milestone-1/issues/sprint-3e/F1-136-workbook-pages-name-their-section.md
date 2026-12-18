# 136: Workbook pages name their section, without its number

**What to build:** A section's page offers "Download Workbook 3" above "I've finished Section 4", and the two numbers clash (feedback, "24-26 Nov feedback", image 68: "can we get rid of the section numbers and use the names (other than on the hub…)? Here and for the other 'download the workbook' screens").

**Blocked by:** None (can start immediately)

**Status:** resolved

**Sprint:** 3e (built 18 Dec)

**Spec:** Sprint 3e: the 24–26 November feedback and the legal advice; Sprint 3c: the content owner's feedback

- [x] On each page that offers a workbook, the finish button and the line above it name the section, with no section number, in the wording decided below
- [x] The hub and "Your pathway" keep their numbers
- [x] Wherever else a section's own words said "Section N" ("…and Section 5 opens", Sections 1's and 6's finish buttons, the welcome), it names the section; the notes the hub and "Your pathway" show for a locked or waiting section keep "Section N", as those two keep their numbers
- [x] A new pathway version carries it, and the changed wording is in the wording changes document

**Context**

- Sections 2 to 5 carry Workbooks 1 to 3 (Workbook 2 runs over two sections), so the numbers can never agree.

**Built**

- Built on 18 Dec, once the decisions below were answered. All of it is the pathway's own wording: a new pathway version, so load the pathway again. No engine code changed.
- Each workbook's short title is its section's: Workbook 1, "Your gifts, seen together"; 2, "The shape of your life"; 3, "Putting your calling into words"; 4, "Growth plan".
- The lines the engine words about a locked or waiting section ("Opens once you've completed Section 3", "Section 3 opens once your coach has accepted") are shown on the hub and in "Your pathway", which keep their numbers, so they are unchanged.
- Tests agreed with the developer (18 Dec): no section's own words call a section by its number. That the hub numbers its sections was tested already.
- Manual check: `docs/manual-checks.md`, "18 Dec: sections go by name away from the hub".

## Decision Required

- **The finish button's words:** "I've finished this section".
- **Do the workbooks keep their numbers, or take names too?** They should keep their numbers but have an additional short descriptive title based on the existing content names displayed with their links.
- **Besides the finish buttons, three other kinds of line away from the hub said "Section" with a number: the line above a finish button ("…and Section 5 opens."), the finish buttons of Sections 1 and 6, which have no workbook, and the welcome at the end of Before we begin. Keep the number, or name the section?** (Reworded 18 Dec; the first wording was unclear.) Name them all (the developer, 18 Dec): no section numbers anywhere but the hub and "Your pathway".
