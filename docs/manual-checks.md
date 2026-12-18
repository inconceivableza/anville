# Manual checks

> ✨ Written with AI assistance.

The tests stop at HTTP: nothing here runs a browser, so anything JavaScript, CSS or assistive technology does is checked by hand. This list says what to check and how. It is also the starting point if browser tests are added later. Add to it whenever a change does something in the browser that a test cannot see.

Run `npm run build` in `frontend/` first, so the browser gets the current JavaScript and CSS.

## How to check

| What | How, in Chrome (Firefox and Safari have equivalents) |
|---|---|
| Without JavaScript | DevTools, then ⌘⇧P, "Disable JavaScript", and reload. Turn it back on the same way. |
| Keyboard only | Put the mouse aside. Tab and Shift-Tab move between controls; Space or Enter presses a button; the arrow keys move a slider. The focused control should always be visible. |
| Screen reader | On macOS, VoiceOver: ⌘F5 turns it on and off, and Control-Option with the arrow keys reads through the page. Listen for what is announced when something changes without the page reloading. |
| Reduced motion | DevTools, the ⋮ menu, More tools, Rendering, then "Emulate CSS media feature prefers-reduced-motion: reduce". |
| Phone width | DevTools' device toolbar (⌘⇧M), at a width around 375px. |

## Buttons and colours (every page, beside a build from before the styles were tidied)

- With the sprint's previous build open in a second window, the homepage, hub, onboarding wizard, a section page with its way on, the coach checklist, results, comparison, invitations, consent, the account pages and the organisation pages look the same, at a wide screen and at phone width: the same colours, and each button the same size, colour and place.
- Expected differences, and only these: a button that was a link ("Go to your pathway", "← Previous page", "← Back to the hub", "Invite people who know you →") has no underline; an outlined button on the page's cream shows the cream through it, where it had a paler fill, and darkens a touch on hover, where it turned cream; and the wizard's "Continue" is in the page's typeface.
- A full-width button ("Mark complete", "I agree", "Join") has its words centred; a pill that spans a hub card (the next step's "Begin") keeps its words at the left, as before.
- Keyboard only: each button and pill, the homepage's included, shows a dark green ring when Tab reaches it.
- With a mouse, the homepage's, hub's and wizard's pills lean towards the pointer as before; a button on any other page stays still.
- Without JavaScript, the Copy buttons on the invitations, coach and organisation pages are still hidden.
- In the faithful port, a disabled "Mark complete" is grey with muted words, and the pointer shows it can't be pressed. *Whatever You Do* disables none (ticket 83).
- Phone width: the header's "Your pathway" and "Sign out", and (without JavaScript) the page's "Save" beside its way on, are the small size and fit on one line.

## The homepage (`/`, signed out and signed in; beside v3's, `Prototypes for reference/whatever-you-do-site-hackethon-artifact-v3/index.html`)

- Top to bottom: the landscape video under a top bar, with "Everyone has a purpose. Do you know yours?"; "Whatever You Do is a pathway for discerning your purpose." with its five pillars; "How it works" with its five steps and the coach's line; "The difference it makes"; For churches; the Impact story from a parent; the callings carousel; the footer. Nothing offers a newsletter, donations or a contact address.
- The top of the hero holds the "/whateveryoudo" logo alone, centred where the old mark and name sat (ticket 91, fix-5): no link or button but the logo, which scrolls to the top of the page. It is not fixed: it scrolls away with the hero.
- The landscape video (a field of wheat, ticket 101) plays muted and loops, with no sound and no controls. With the video blocked (DevTools, Network, right-click `hero-landscape.mp4`, "Block request URL", then reload), the still frame shows in its place.
- Reduced motion, and without JavaScript: the still frame shows from the start and the forest never moves, not even for a moment.
- "How it works": STEP 01 to STEP 05, each with its title and summary alone (no bullets, no "In your journey" box); the tabs and ← → move between them. Without JavaScript, the five steps show one under another, each with its title and summary. The tabs and the carousel are checked in detail under fix-14 and fix-17 below.
- Without JavaScript, the footer's links still scroll to their parts.
- Keyboard only: Tab reaches the top bar's logo with a visible focus ring, and Enter follows it.
- DevTools, Network, reload: every request goes to this site (no Google Fonts, nothing else).
- With `ANVILLE_DEMO_NOTICE` set in `.env` (as every staging environment has it), the amber "Demo" notice sits under "Begin your journey" over the video, easy to read at phone width and on a wide screen, and at the top of the sign-up and sign-in pages. With it unset, neither shows.
- The footer's How it works, Impact and For churches links scroll to their parts, Privacy opens `/privacy/`, and Credits opens `/credits/`.
- Phone width: the headline and the top bar's logo fit without sideways scrolling, and the Begin buttons are easy to tap.
- Signed out, Begin and every "Begin your journey" button open sign-up; signed in, they open the hub. Signing in, and agreeing to consent, both land on the hub, not the homepage.

## The demo notice beyond the homepage (ticket 46; `ANVILLE_DEMO_NOTICE` set in `.env`)

- The hub, an observer's link before starting, and the coach's link show the full amber "Demo" notice at the top of the page, as the sign-up page does, and no thin strip.
- Every other page (a section, results, the comparison, invitations, credits, the observer's own page after starting) shows a thin amber strip at the very top, "DEMO Use made-up details, not your own.", and not the full notice.
- Phone width: the strip stays on one or two lines, easy to read, and covers nothing: the header and the page's first lines sit below it, not under it.
- With it unset, no page shows either.

## Sign up

- There is no "I am 18 or over" box: it is asked on the entry page, after the account is made (ticket 92).
- "First name" comes first, with "e.g. Ed" as its placeholder, and the browser offers nothing saved for it.
- With `ANVILLE_ENROLMENT_REQUIRED=false` there is no enrolment code field; with it left out, the field sits after the email.

## Google sign-in (ticket 28b; needs a development OAuth client, `deploy/README.md`, "Set up Google sign-in", step 8)

- With neither `ANVILLE_GOOGLE_CLIENT_ID` nor `ANVILLE_GOOGLE_CLIENT_SECRET` in `.env`, or only one, sign in and sign up look exactly as before: no "or", no Google button.
- With both set and `runserver` restarted, sign in and sign up each start with an outlined "Continue with Google" across the form's width, then "or", then the email-and-password form, at a wide screen and at phone width.
- Pressing it goes straight to Google's account chooser, with no Anville page asking again first, even when the browser is already signed in to a Google account. Cancelling there comes back to an Anville page, not an error.
- A Google account new to Anville goes straight in, with no form, to the entry page ("About you"), where "First name" holds Google's first name; where the enrolment code is asked for, it first comes back to a sign-up form asking only for the code, with its email filled in, and no password (ticket 93).
- Signing out and pressing "Continue with Google" again signs straight in to the hub.
- An address that already has an email-and-password account is refused on that form, and no second account is made.

### Ticket 93: Google sign-up goes straight in

Needs the Google pair set; any participant will do, with no need to load the pathway again.

- With `ANVILLE_ENROLMENT_REQUIRED=false`, "Continue with Google" with a Google account new to Anville: no Anville form, straight to "About you", step 1, "First name" filled in with the Google account's first name and changeable, at a wide screen and at about 375px.
- With the enrolment code asked for: "Sign up with Google", "You're signing up with your Google account. One last step: please fill in this form.", the greyed address, "Enrolment code" and "Sign up", and no "First name". A wrong code is refused; the right one leads to "About you" with Google's first name.
- With a Google account at an address that already has a password account, and the code off: the page arrives showing the refusal (ticket 77's wording, "Sign in · Forgot your password?" under the address) without anything being pressed, and its lead line is "You're signing up with your Google account." alone.

### Ticket 77: Google sign-up: Google's own address, the account chooser, and a refusal that says what to do

- Sign up and sign in, at a wide screen and at about 375px: "Continue with Google" comes first, under the line about signing in or up, then "or", then the form, with room between each. With the Google pair unset, both pages are the form alone, with no "or".
- In a window already signed in to a Google account, "Continue with Google" shows Google's account chooser rather than going straight back.
- A Google account new to Anville: the sign-up form's "Email" shows the address Google gave, greyed, and clicking into it lets you select the text but not change it. Google itself may first say "You're signing back in to Whatever You Do", even for an account never used here: Google remembers the sign-in against the Google Cloud project, which every environment shares, so a sign-in on staging counts. Anville's own sign-up form still follows.
- Sign up by email at an address, sign out, then "Continue with Google" with a Google account at that address (since ticket 93, the refusal shows on arrival, with no form to send): just above "Email", "There's already an account with this email address, made with a password. Sign in with your email and password instead.", and under the address "Sign in · Forgot your password?", each leading to its page. No account is made, and nothing mentions connecting a Google account.

## Password reset (sign in's "Forgot your password?")

- Sign in shows "Forgot your password?" under the password field, and it opens the reset page, styled like sign in, with the demo notice when that is set.
- Asking for a reset of your own account's address: the page says an email is on its way. Locally, with no `EMAIL_URL`, the email is printed in the `runserver` terminal; open its link in the same browser. Setting a new password there, then signing in with it, reaches the hub; the old password is refused.
- Asking for a reset of an address with no account shows the very same page, and nothing is printed in the terminal.
- On staging, the reset email reaches a mailbox you own and carries the test-system disclaimer at its top and the mark on its subject.
- Opening the same link a second time says it is no longer valid.
- Phone width: the reset pages and the new-password page fit without sideways scrolling, and their buttons are easy to tap.

## Consent

- After signing up, and at a first sign-in, the entry page ("About you", ticket 92) comes before the hub, and `/consent/` leads there too until it is passed.
- Passing it as a new participant opens onboarding, with the reason first, not the hub (in Whatever You Do, as the wizard, with no way to the hub until it is done).
- The checks below are of the consent page itself, which offers "I agree" and "I do not agree" only to someone asked again after a change to the text (raise `CONSENT_TEXT_VERSION` by one locally to see it). Since 18 Dec a pause is ended by "Resume my pathway" alone.
- "I agree" and "I do not agree" are stacked with a gap between them and look like equal choices: neither is hidden, greyed out or smaller.
- "I do not agree" says nothing will be stored, and "Read the text again" goes back to the page.
- Without JavaScript, both buttons work: the page is a plain form.
- Keyboard only: Tab reaches both buttons in order, and Enter presses the focused one.
- Phone width: the text wraps and the buttons fill the width.
- "Your consent" sits quietly at the foot of the hub, including on the empty "Nothing to begin yet" hub.
- Once agreed, "Go to your pathway" and "Pause my pathway" look alike in size, stacked as the first two buttons were ("Withdraw my consent" until 18 Dec; withdrawing is now the link below them).
- With a section open in one tab, pause in another, then type in the first tab: the page goes to the consent page rather than showing "Saved" or an error.
- With an observer's link and the coach's link open in a private window, pause: both now show the same refusal as a wrong link, naming nobody, also at phone width. The observer's "withdraw" page still opens. Resume: both links work as before.

### 18 Dec: pausing, and withdrawing, which deletes (ticket 140; `migrate` and rebuild the frontend first; a participant with an answer, a coach's link and an observer who has sent; wide screen and about 375px)

- Everyone is asked to agree again on their next page, as the text is version 4: under "Your choice" it says you can pause or withdraw, what each does, and that copies may remain in backups.
- "Your consent", once agreed: "Go to your pathway", "Pause my pathway", a paragraph beginning "**Pausing** closes your pathway until you resume it.", one beginning "**Withdrawing** deletes everything you have written…", and the link "Withdraw my consent and delete my account".
- "Pause my pathway": the page says "You paused your pathway on [today].", that everything is kept and that the links don't work until you resume, with one button, "Resume my pathway", and the link to withdraw. The hub leads back here. "Resume my pathway" opens the hub again with every answer as it was.
- The link to withdraw: "Withdraw your consent" lists five things that are deleted, then "**This can't be undone.**", the line about backups with a link to the privacy notice, and the line about "Stay in touch". While consent stands, "Not sure? You can pause instead." and a green "Pause my pathway instead", which pauses and returns to "Your consent"; while paused, that offer is not shown.
- "Continue" without the tick: "Tick the box to say you understand.", and nothing has changed. With the tick: "Delete everything?", "Type DELETE below to withdraw your consent and delete all your data.", a box, "Withdraw my consent and delete all my data" and a green "Keep my account".
- Type "delete" and press: "Type DELETE, in capitals, to go on. Nothing has been deleted." "Keep my account" returns to "Your consent" with everything as it was.
- Type DELETE and press: "Your account has been deleted", with a link to the homepage and no top bar. The hub asks you to sign in, and signing in with the old address and password fails. In another browser that was signed in as the same person, the next page asks to sign in. The coach's and the observer's links show the refusal a wrong link gets. In the admin, the user and their response are gone; an address left under "Stay in touch" is still listed.
- Signed in as an account that can open the admin: the page says it can't be deleted from here, and offers only "Back to your consent".
- `/privacy/`, "How to withdraw": says what withdrawing deletes, that it is asked for twice before anything is deleted, that copies may remain in backups, and that pausing is the other choice.

## The header and the pathway sidebar (every participant page)

- The hub, each section page, results, the comparison and invitations have the header: the logo (leading to the hub) on the left, and "Your pathway" and "Sign out" on the right. The coach's page and the observer's pages have none of it, even in the participant's own signed-in browser.
- "Your pathway" opens a panel down the right listing what the hub lists (ticket 80): its sections, the comparison's row and its side cards, with their statuses; the section you are in is highlighted, and a locked section is greyed and not a link. Below them: invitations, the coach page once Section 1 is open, and results and the comparison once the sort is in. Pressing "Your pathway" again closes it.
- Without JavaScript, the panel opens and closes just the same.
- Keyboard only: Tab reaches "Your pathway", Enter or Space opens it, and Tab then moves through its links, with the focus ring showing on each.
- Screen reader: "Your pathway" is announced as collapsed or expanded, and the step you are on as the current page.
- Phone width: the header fits on one line or wraps tidily, the panel fills most of the width without sideways scrolling, and a long list scrolls inside the panel.
- Phone width (ticket 53b): every section in the panel that isn't locked is a link, and so are the links below them; none is missing, as they were on a phone before.
- "Sign out" lands on the homepage, signed out.
- The footer's "Credits" shows the header while signed in, and the plain page once signed out.
- With `ANVILLE_SIDEBAR=false` in `.env` and the server restarted, "Your pathway" is gone; the logo and "Sign out" remain.

### Ticket 91: A fixed top bar, and the new logo (rebuild the frontend first; signed in at a wide screen and at about 375px; no pathway reload needed)

- Scroll a long page (a section page, the results) and the hub: the header, with the logo, "Your pathway" and "Sign out", stays at the top of the window, and the page's text passes under it. With `ANVILLE_DEMO_NOTICE` set, the thin demo strip stays with it, above the header on every page but the hub.
- Open "Your pathway", then scroll: the panel stays hanging from the header, and a long list scrolls inside it.
- Follow a link to a place on a page, or press a refused button (a refusal reopens the page at its message): the place lands below the bar, never under it.
- The logo reads "/whateveryoudo", dark on the cream, and leads to the hub. It replaces the written name in the header and, on the homepage, the old mark and name in the top bar and the footer.
- The homepage has no fixed bar since fix-5 (see its checks below); the footer's logo is light on the black.
- At about 375px, the header keeps to one row: the logo, "Your pathway" and "Sign out" side by side, none wrapping, the logo still readable.

### Ticket 98: The homepage's top half (rebuild the frontend first; wide screen and about 375px; no pathway reload or new participant needed)

- Hero: the summary, then "Begin your journey" alone (no "For coaches"), then "Learn more" with a down arrow below it; pressing it scrolls to the overview.
- Overview: the heading, the five pillars, the logo and "A calling journey for every season of life", the paragraph beginning "Along the way, you'll come to understand…", then its own "Begin your journey" button, which opens sign-up (signed in, the hub).
- "How it works" has no "Five steps…" line; each of the five steps shows its title and summary, with no bullets and no box beneath. Each step's picture changes with the tabs: a drawn screen of the site for steps 1, 2 and 5, a photograph for steps 3 and 4 (since 30 Oct, ticket 110). With JavaScript blocked, the five steps show one under another with the same words, each with its picture (fix-3; screens since 29 Oct).
- No "Space to reflect on what matters" section and no "Impact" link in the footer.
- At about 375px, all of it reads in order, nothing cut off or scrolling sideways.

### Ticket 99: The homepage's lower half and footer (rebuild the frontend first; wide screen and about 375px; no pathway reload or new participant needed)

- After "How it works": "The difference it makes" with 71%, 86% and 100%, each over a green bar of that length, counting up as they scroll into view (fix-3; these figures are unconfirmed; they come out before release unless the content owner confirms them), then "For churches" with the heading "Releasing and equipping your members to do whatever they do for the glory of God.", the lede with "95%" in bold, four points (Run it together, Invite trusted voices, Raise up coaches, Free for participants) and "Join the waitlist". The photo's foot is level with the text's foot. "Join the waitlist" scrolls down to the "Stay in touch" form (ticket 74).
- No "Ideas to explore" and no articles. The story is labelled "Impact", its quote at one smaller size throughout (no larger first lines), words unchanged.
- The five callings (Teacher, Electrician, Parent, Church planter, Student) each show a photo above their caption and line. Block JavaScript (DevTools, Command menu, "Disable JavaScript") and reload: the five still show their photos, one under another at phone width. Turn on reduced motion (DevTools, Rendering) and reload: the same, with no carousel. With both off, the carousel turns and its arrows and pause button work as before.
- Black footer: the logo with "Whatever you do, work at it with all your heart, as working for the Lord." Colossians 3:23 (NIV) on the left, one column on the right: How it works, Impact, For churches, each scrolling to its part, then Contact us, scrolling to "Stay in touch" (ticket 74) with "Get in touch with me" ticked (ticket 111), then Privacy (ticket 100). No "Note" column, "The evaluation" or "Writing". "© 2026 Whatever You Do" and "Credits" remain.
- At about 375px, all of it reads in order, nothing cut off or scrolling sideways.

### Ticket 74: Stay in touch (rebuild the frontend first, and `migrate`; wide screen and about 375px; no pathway reload or new participant needed)

- Between the story ("Impact") and the callings: a dark panel as wide as the others (fix-3), "Stay in touch" and "Thoughtful writing on vocation, faith and work, and news of Whatever You Do for churches, delivered occasionally." beside a field reading "Your email" and a green "Sign up" ("Subscribe" until ticket 111, which adds the choices above them), with "We'll use your email only for what you tick, and you can ask us to stop at any time. See our privacy notice." under it, "privacy notice" opening `/privacy/`. Nothing refused on arrival.
- "Join the waitlist" (For churches) and the footer's "Contact us" each scroll to the card (with their own choice ticked since ticket 111).
- Tick a choice (ticket 111) and press "Sign up" with the field empty: "Add your email address." under the field, its border a soft red, the page not reloading or moving. Type "sam@" and press: "Check your email address.", what you typed still there. Type a real-looking address and press: the thanks in the form's place (its wording is ticket 111's), the page still where it was.
- Reload and sign up the same address in capitals, with a choice ticked: the same thanks. In the admin (`/admin/`, signed in as the operator), "Sign ups" lists the address once, with its time and wording version 2 (1 before ticket 111).
- In the admin, tick the sign-ups, choose "Export selected sign-ups as CSV" and press Go: a `stay-in-touch.csv` downloads with a header row and one row per sign-up. Delete one from the admin: it is gone from the list.
- Block JavaScript (DevTools, Command menu, "Disable JavaScript") and reload: with a choice ticked, pressing "Sign up" empty, then with an address, reloads the homepage opened at the card, with the refusal and then the thanks.
- At about 375px, the copy sits above the field, and the field and button fit, nothing cut off or scrolling sideways.

### Ticket 111: Stay in touch with a choice (rebuild the frontend first, and `migrate`; wide screen and about 375px; no pathway reload or new participant needed)

- On arrival, above the field: "What would you like?" over three boxes, none ticked: "Put my church on the waitlist", "Send me occasional writing and news by email" and "Get in touch with me". Clicking the words ticks the box; a ticked box is green and easy to see on the dark panel, and each can be reached and ticked by keyboard.
- "Join the waitlist" (For churches): the page jumps to the box, without reloading (the hero video doesn't restart), with "Put my church on the waitlist" ticked and the focus in the email field (sprint-3d-r1-fix-4, in place of the box). Then the footer's "Contact us": "Get in touch with me" ticked too, the first still ticked and anything typed still there.
- Type an address, tick nothing and press "Sign up": "Tick what you'd like." under the button, the page not reloading or moving. Empty the field and press again: "Tick what you'd like." and "Add your email address.", each once, in that order. Nothing is refused on arrival.
- Tick "Put my church on the waitlist" and "Get in touch with me" and sign up: in the form's place, "Thank you." in green, then "Your church is on the waitlist. We'll email you about next steps." and "We'll get in touch with you by email.". Reload, tick only the news and sign up another address: "Thank you." and "You're subscribed to our news. Look out for our next note."
- Sign up the first address again in capitals, ticking only the news: the same kind of thanks, for the news alone. In the admin (`/admin/`), "Sign ups" lists the address once, its Choices "Church on the waitlist, News by email, To be contacted"; open it: each choice with when it was ticked and wording version 2, the first two keeping their earlier time. A sign-up from before this change (as on staging) lists "-" as its Choices, with version 1, and opens with none.
- "By choice" on the right, "News by email": only the sign-ups that ticked it. "Select all", "Export selected sign-ups as CSV", Go: `stay-in-touch.csv` has the columns Email address, Signed up at, Wording version, Church on the waitlist, News by email, To be contacted, the last three holding when each was ticked, or empty.
- Block JavaScript (DevTools, Command menu, "Disable JavaScript") and reload: "Join the waitlist" and "Contact us" each reload the homepage opened at the box, with only their own choice ticked and the focus in the email field (sprint-3d-r1-fix-4). Pressing "Sign up" with nothing ticked reloads it opened at the box, the refusal in view under the button, at about 375px too; with a choice and an address, the thanks.
- The privacy page (`/privacy/`), "If you leave your email address on the homepage": what is kept (the address, what was ticked, when, the wording's version), then the three choices, each with what it leads to, and that signing up again adds and keeps. "What we send by email" says only what was ticked is sent.
- At about 375px: the copy, then the three boxes one under another, each line wrapping beside its box, then the field and "Sign up", the refusal or the thanks, and the small print; nothing cut off or scrolling sideways.
- At about 800px and wider: "Sign up" on one line beside the field, never "Sign" over "up" (hand check of 17 Nov).

### sprint-3d-r1-fix-4: "Join the waitlist" and "Contact us" focus the email field, and bring the form back after the thanks (rebuild the frontend; no pathway reload or new participant needed; wide screen and about 375px)

- **With JavaScript, before signing up.** Open `/`. Press "Join the waitlist" (For churches): the page scrolls to the box without reloading (the hero video doesn't restart), "Put my church on the waitlist" is ticked and the cursor is in the email field: type an address and it appears there. Reload `/` and press the footer's "Contact us": "Get in touch with me" is ticked and the cursor is in the email field. Press both one after the other: both boxes are ticked, and what was typed is still there.
- **With JavaScript, after signing up.** Reload `/`, tick any box, type an address and press "Sign up": the thanks shows in the form's place. Press "Join the waitlist": the form is back in the thanks' place without the page reloading, with only "Put my church on the waitlist" ticked, the email field empty with the cursor in it, and the box at the top of the window. Type an address and sign up again, then press "Join the waitlist" a second time, then a third: the form comes back each time, as the first. Do the whole of this again with "Contact us", pressing it three times in a row, each time from the thanks: only "Get in touch with me" is ticked each time. Then alternate, "Contact us", "Join the waitlist", "Contact us", each from the thanks: each time the form is back with only that link's box ticked. The address bar reads `/` throughout, with no `?stay=` added.
- **Without JavaScript** (DevTools, Command menu, "Disable JavaScript"; reload `/`): press "Join the waitlist": the page reloads at the box, with only "Put my church on the waitlist" ticked and the cursor in the email field. Reload `/` and press "Contact us": the same, with "Get in touch with me". Tick a box, type an address and press "Sign up": the page comes back opened at the box with the thanks. Press "Join the waitlist": the page reloads at the box with the form, only that box ticked, the email field empty with the cursor in it. Sign up again and press "Contact us", then "Contact us" once more after another sign-up: each time the form comes back with only "Get in touch with me" ticked.
- **No focus unasked.** Open `/` and then `/?stay=nonsense`: each opens at the top, with nothing in the box focused, and at about 375px no keyboard raised. Type an address, tick nothing and press "Sign up": "Tick what you'd like." shows under the button, and the cursor does not jump into the email field.
- At about 375px, both links, from the form and from the thanks: the box is in view with the cursor in the email field (the keyboard rising is expected) and nothing scrolls sideways.

### 1 Dec: Go further, the waitlist's question and the sign-up page's email (rebuild the frontend first, and `migrate`; wide screen and about 375px; no pathway reload or new participant needed)

- In ticket 74's and 111's checks above, choose what best describes you wherever the waitlist is ticked. New sign-ups and choices now have wording version 3, and the export has a last column, "Role".
- "For churches" says "at least **95%**".
- After "Stay in touch", before the green callings: a pale "Go further" panel, "One-to-one spiritual direction" and three paragraphs beside a card, "What to expect", with four points, each with its picture, then "Enquire about spiritual direction". At about 375px the card is below the paragraphs, and nothing is cut off or scrolls sideways. The button opens a new email to Mikegarf@hotmail.com with the subject "Referral from Whatever you Do" (spaces, not plus signs).
- "Stay in touch": "What best describes you?" is hidden on arrival, shows under "Put my church on the waitlist" when that is ticked, and hides when it is unticked. It shows too after "Join the waitlist", from the form and from the thanks, and with JavaScript blocked. Tab and the arrow keys reach and choose each answer.
- With the waitlist ticked, nothing chosen and the field empty, press "Sign up": "Choose what best describes you." then "Add your email address.", each once. Choose one and press again: only the second shows, and your choice is kept. Add an address and press: the thanks. In the admin, "Sign ups" shows the role, filters by it, and exports it.
- Sign up the same address for the waitlist again with another answer: the admin still shows the first. Tick the waitlist, choose an answer, untick it, tick the news and sign up another address: no role.
- `/privacy/`, "If you leave your email address on the homepage": says the answer is kept, what it is used for, and that the first answer is kept.
- Sign up (`/accounts/signup/`): fill in every field, with "sam@example/com" as the email, and press "Sign Up": above the email box, "We can't sign you up with this email address. It should look like name@example.org: …", in view, with no browser bubble, the cursor in the box and the passwords still there. Press again: it shows once. Correct the address and press Tab: it goes. Check in Safari and on a phone too. With "sam@example": the page reloads with the same words. With JavaScript blocked, "sam@example/com" shows the browser's own bubble.

### 18 Dec: the church's website and size, and the enquiry's opening words (tickets 129 and 130; rebuild the frontend first, and `migrate`; wide screen and about 375px)

- "Stay in touch", with "Put my church on the waitlist" ticked: under "What best describes you?" are "Your church's website (optional)", a box drawn as the email box is, and "About how many people come on a Sunday? (optional)", a list reading "Choose…", then "Fewer than 50", "50 to 99", "100 to 249", "250 to 499" and "500 or more". Both hide with the question when the waitlist is unticked, and show with it after "Join the waitlist". With JavaScript blocked they behave the same.
- Join the waitlist with neither filled in: thanked, not refused. Join with both: the admin's list shows them in two last columns, filters by "Church size", and the export's last columns are "Church website" and "Sunday attendance". A website beginning "=" is exported with a "'" before it.
- Sign up the same address for the waitlist again with another website and size: the admin still shows the first of each. Fill both in, untick the waitlist, tick the news and sign up another address: neither is kept.
- New sign-ups and choices have wording version 4. `/privacy/`, "If you leave your email address on the homepage", says the website and size are kept if given, and used only for the waitlist.
- "Go further": press "Enquire about spiritual direction" with an email program set up. A new email opens, to the spiritual director, with the subject "Referral from Whatever you Do" and the body "Hi Mike," then a blank line and "I found you through Whatever You Do. My name is … I'm asking about spiritual direction because …". The homepage stays where it was. View the page's source: the address isn't in it, and nothing there begins "mailto:".

### Fix-5: The homepage's logo back in place, a calmer top bar, and the logo everywhere (rebuild the frontend first; wide screen and about 375px; no pathway reload needed)

- The homepage (signed out): no bar stays at the top while you scroll. The new logo sits centred at the top of the hero, where the old mark and name were, light on the video, and scrolls away with it. Following "How it works" or another link in the page lands with no gap left for a bar.
- The homepage's overview section ("Whatever You Do is a pathway for discerning your purpose.") ends with the new logo, dark, where the old mark was.
- Onboarding (the first steps' pages): the old mark at the top right of the step header is the new logo.
- Sign out page (`/accounts/logout/`) signed in: the same top bar as the other pages (logo, "Your pathway", "Sign out"). Sign in and sign up (signed out): no bar.
- Signed in, scroll a long page until a heading is half behind the bar: the bar is a shade darker than the page, so the heading reads as passing under it. The bar is a little less tall than before.

### sprint-3c-r3-fix-3: the homepage against v3 (rebuild the frontend first; wide screen and about 375px; no pathway reload or new participant needed)

- The hero fits the window, beside v3's at the same window size: heading, summary, "Begin your journey" and "Learn more" all in view with no scrolling (with the demo notice on, too, at a window about 800px high), the heading in two lines, "Everyone has a purpose." over "Do you know yours?", from about 700px up. The hero's tint is as it was.
- Overview: "Along the way, you'll come to understand…" sits directly under "A calling journey for every season of life", in the same small grey type and centred, with "Begin your journey" below it.
- "How it works": "Begin your journey" is centred on "A guided journey / How it works" beside it; below about 700px it sits under them, at the left, not hanging below the heading's foot at any width.
- "The difference it makes": scroll it into view and the three figures count up from 0 to 71%, 86% and 100% while their bars fill (about a second and a half). With JavaScript blocked, or reduced motion on (DevTools, Rendering), they show at once, full.
- Impact: as v3's "A story from a parent": the label and the quote centred in one column, the words coming up as you scroll, the caption under it. The label still says "Impact".
- "Stay in touch" is as wide as the other panels, its text and form in the same column and side margins as theirs; at 375px the copy, the form and the small print stack.
- "For churches" lists four points: Run it together, Invite trusted voices, Raise up coaches, Free for participants.
- With JavaScript blocked, "How it works" shows its five steps one under another, each with its tab's picture below its words (drawn screens from 29 Oct; photographs for steps 3 and 4 from 30 Oct, ticket 110).

### sprint-3c-r3-fix-6: the homepage's hero margin and "For churches" (rebuild the frontend first; wide screen and about 375px; no pathway reload or new participant needed)

- Scroll to the very top at a window about 800px high, and again at about 650px (a laptop's): the hero ends about 12px above the window's foot, as v3's does at the same size, not touching it, with the demo notice and "Learn more" still inside it (fix-10: the hero used to grow past a window under about 740px high; the heading, the notice and the hero's foot padding now shrink with the window's height). A phone held at about 667px high still runs a little past the window.
- "For churches" is shorter than before, nearer v3's: a smaller heading, less padding, the four points closer together with a line above each and one under the last. Nothing is cut off, and at about 375px it still stacks photo above text.
- "Invite trusted voices" reads: "Participants can ask people who know them well to share their perspective, drawing the church community into walking alongside them."

### Ticket 110: The homepage's arrow, overview heading, testimonial and How it works (rebuild the frontend first; wide screen and about 375px; no pathway reload or new participant needed)

- "Learn more" in the hero: its arrow points straight down, not down and to the right. Hover it (a mouse): the arrow moves a few pixels straight down.
- Overview: "Whatever You Do is a pathway for discerning your purpose." breaks into lines of even length, about "Whatever You Do is a pathway" over "for discerning your purpose." on a wide screen, never a long line over a short one, and at about 375px, and at a width between (try about 800px and 1000px).
- Impact: the quote is three paragraphs with a gap between them, the first ending "…the choices weren't obvious at all.", the second "…some of the Whatever You Do questions.", and the third beginning "Now, he's gearing up…". The opening quotation mark is only at the start of the first and the closing one at the end of the last. The words still come up as you scroll, across all three.
- How it works, steps 3 and 4: each shows a photograph (a notebook with a pen and coffee; an open Bible beside a lake), with no browser window around it, in place of the drawn screens. These are stand-ins: they show no people journalling, and the final photos are the developer's to choose (ticket 115 shows them to the content owner). Step 3's text says it is a workbook worked through on paper, and step 4's that it is in two more workbooks. Clicking tab 3 and tab 4 does not make the panel jump in height by more than a little, and at about 375px the photograph sits above the words and fits the width.
- With JavaScript blocked, steps 3 and 4 each show their photograph below their words in the list, like the other steps' screens.
- A screen reader (VoiceOver or NVDA) on "How it works": each tab's picture is read with a description, not skipped: the sort ("The strengths evaluation: a card reading…"), Five trusted voices, the notebook, the Bible, the letter. With JavaScript blocked, the same descriptions are read in the list.
- `/credits/`, with courtesy credits on: it lists the notebook and Bible photographs (by Andres Molina and Aaron Burden on Unsplash).

## The hub's layout (the hub, beside the prototype's: `Prototypes for reference/whatever-you-do-site-hackethon-artifact-v3/index.html#hub`)

- The page is deep brown, and the hub, header included, is cream with rounded corners, inset a thin brown border from every edge. "Credits" sits below it on the brown, easy to read.
- On a wide screen the hub is about as wide as the prototype's: the next step and the sections in a wide left column, and the coach and trusted voices cards in a narrower right one, in the prototype's proportions. No section's title wraps that would fit on one line in the prototype.
- Sections 1 to 6 show "01" to "06" (ticket 87), each in small grey type to the left of the title; Before we begin shows no number, and its title lines up with the others. The Strengths evaluation, within Section 1, shows no number.
- The header says "0 of 6 sections complete" once Before we begin is done, and counts up as the six numbered sections are completed, never the Strengths evaluation or a side card (ticket 87). There is no "Where you started" card, even once the sort is in.
- "Your consent" sits below the hub, lined up with its left edge, with no "Your groups" beside it (ticket 95).
- Phone width: one column, the cards below the sections; the brown border still shows, and nothing scrolls sideways.
- Walk with a coach and Five trusted voices, side cards since ticket 50, show in the right column as cards with their title, sentence and status, and not in the list; "Your pathway" lists them after the sections (ticket 80). Each title leads to its page. The old "Walk with a mentor" card is gone (ticket 51b), and so is the hub's own "Five trusted voices" card (ticket 51a).
- Walk with a coach's tag (ticket 51b): "Locked" before Before we begin is done, then "Not started"; once Sam is saved, "Link issued"; after Sam accepts or declines on the link, "Accepted" or "Declined"; reissuing the link goes back to "Link issued"; revoking it, "Not started". It reads, in bold, "A coach helps you test what you're discovering with someone who knows you and your faith." and then "You'll need one before the later sections open." (ticket 95), with no briefing pack. At phone width the tag fits beside the title.
- Five trusted voices (ticket 51a) is a dark card, as the prototype's, with no names and no name box: "Not started" before anyone is added; with one person, "2 more needed" and "You'll see how others see you once 3 people have answered."; with three, "Complete" (ticket 52), as the section completes once three people have links. "Invited" counts people with a working link (revoking one counts down) and "Answered" counts assessments sent (starting from a link does not count), each "n / 5". "Invite people" and the title lead to the section's page. Once the section is complete, a revoke, an expiry or someone taken off the list that leaves fewer than three with working links makes the tag ask for more people again ("1 more needed"), with "You'll see how others see you …" only while fewer than three have answered; the card stays complete and what it opened stays open (ticket 81). Phone width: the meters fill the card.

### Ticket 97: Lock notes on "Locked" (rebuild the frontend; no need to load the pathway again or start a new participant)

- On the hub, with Before we begin done and nothing else: no locked section has a line under its title (since the hand check of 18 Nov, except the one section waited on once nothing listed is left to do: see below). Each "Locked" pill looks as before, at the right of its row; hovering it shows its note in a small box below it ("Opens once you've completed Section 1." on Section 2; "…, and enough of the people you invited have answered." since ticket 106, and "…, and at least 3 people you invite have answered." since the hand check of 18 Nov), which stays while the pointer moves into the box and goes once it leaves both.
- Keyboard only: Tab reaches each "Locked", with a focus ring, and its note shows while it has the focus; Escape closes the note, the focus staying on "Locked"; Tab on, and the next one's note shows.
- In the sidebar ("Your pathway"), a locked entry's "Locked" shows its note floating just below the pill, as on the hub, on hover, focus or a tap (fix-7). With the note open, Escape closes the note and leaves the sidebar open; a second Escape closes the sidebar.
- Without JavaScript (switched off in the developer tools): hovering or tabbing to "Locked" still shows the note, and moving away or tabbing on closes it.
- Screen reader: "Locked, button" is followed by its note, as its description.
- Phone width (about 375px): a tap on "Locked" shows the note, and a tap elsewhere closes it; the note stays within the screen, wrapping, with nothing scrolling sideways, on the hub and in the sidebar. A locked side card, if any, works the same.
- Faithful port: its locked sections behave the same, their notes reading as before ("Opens once you've finished *Before we begin*.").

### Hand check of 18 Nov: the hub says what it is waiting on (rebuild the frontend and load the pathway again, version 8; phone width too)

- *Whatever You Do*, Section 1 finished and nobody invited, no coach chosen: Section 2's entry has a line under its title, above "How others see you": **"Opens once at least 3 people you invite in *Five trusted voices* have answered."**, in italics, "Five trusted voices" upright against them, in the colour of its title, set as close under it as "About 30–40 minutes" is under Section 3's, within the title's width, wrapping before "Locked", never touching it. Its "Locked" is a plain pill, with no box on hover or a tap. "How others see you" within it, Section 3 and every later section keep their notes on "Locked", with no line.
- Choose a coach and give three people links: Section 3 opens and is the next step, and the line goes; Section 2's note is on its "Locked" again. Finish Section 3: the line is back under Section 2, beside the next step's "Waiting on answers".
- Three answer: Section 2 opens, and nothing has a line. With Sections 1–3 finished and the coach yet to accept, the line is under Section 4: "Opens once your coach has accepted. If they decline, choose someone else."
- Phone width (about 375px): the line wraps across the row's width, under the "Locked" pill, starting below it, not in the title's narrow column, with nothing scrolling sideways.
- The sidebar shows no lines, as before: every locked entry's note opens from its "Locked".
- Any other pathway, by its own requirements and opening conditions: the faithful port, whose sections each open from the one before, never shows a line while the section before is open.

### Fix-7: The sidebar's lock note floats; the strengths evaluation signpost's lines are even (rebuild the frontend; no need to load the pathway again or start a new participant)

- Open "Your pathway" with Before we begin done and nothing else: hover "Locked" on Section 2 (a section entry), then on a locked entry in the side cards at the foot of the panel. The note floats in a small box just below the pill, over the entries beneath, which do not move. It is not cut off by the panel's edge or by the side card it sits in, even on the last entry at the foot of a scrolled panel. The pointer can move into the box and it stays; it goes when the pointer leaves both.
- Keyboard: Tab to a "Locked" in the sidebar, with a focus ring: the note shows. Escape closes the note and leaves the sidebar open; a second Escape closes the sidebar. A tap on a phone shows the note, and a tap elsewhere closes it. Phone width (about 375px): the note stays within the screen, wrapping, on a part's indented entry too, with nothing scrolling sideways.
- Section 1 in *Whatever You Do*, the Strengths evaluation card: "Sort your strengths into buckets, in two quick rounds – then invite at least 3 trusted people to evaluate you too" (ticket 109) breaks into lines of about the same length, at a wide screen and at phone width, with no long line over a short one.

### sprint-3c-r3-fix-1: Part rows' pills and arrows line up with their section's (rebuild the frontend)

- On the hub at a wide screen (about 1280px), after Section 1: the Strengths evaluation's "Complete" pill and arrow (its arrow alone in *Whatever You Do* since ticket 106) end at the same right edge as Section 1's, and "How others see you"'s as Section 2's, not a few pixels left of them.

### Ticket 106: Sections 1 and 2 on the hub and their pages

Rebuild the frontend, load *Whatever You Do* again and use a participant started after that (one started before keeps the version they began on). Wide screen and about 375px.

Changed by ticket 119 (under Results): once the sort's evaluation ends, pairs and all, Section 1 is complete with nothing pressed, and "I've finished Section 1" below the card is a link to the hub; before then there is nothing below the card. So Section 2's first "Locked" note, before Section 1 is finished, shows only while a tie-break pair is left.

- Before we begin done: Section 1's row has one pill, "Not started"; the Strengths evaluation's row within it has none, only its title, "Activity" and its arrow. The sidebar the same. Once the sort is begun Section 1 reads "In progress", and "Complete" once finished; the Strengths evaluation never shows a pill of its own. The faithful port's Strengths assessment keeps its pill.
- Section 1's page before the sort: the passages, "Your activity" and the Strengths evaluation card, and nothing below the card: no "I've finished Section 1", no line, no greyed button. Once the sort is in, the card reads "You've completed the strengths evaluation…" and "I've finished Section 1" is below it, as on the results page. (Since the hand check of 18 Nov, the card says so only once every "Which is more true of you?" pair is answered or skipped too: until then it keeps "Open the strengths evaluation →", which leads to the next pair, and nothing is below it.) The faithful port's Section 1 offers its "Mark complete" as before.
- Before Section 1 is finished, Section 2's "Locked" note reads "Opens once you've completed Section 1, and at least 3 people you invite have answered."; finished, with or without a coach chosen and people given links, "Opens once at least 3 people you invite in *Five trusted voices* have answered.", the title in italics, on the hub and in the sidebar (hand check of 18 Nov: it said "enough of the people you invited", which told someone who had invited nobody nothing of inviting anyone), and "How others see you" within it is locked with it. The next step is Section 3, "The shape of your life". Typing `/sections/others/` or `/results/strengths-sort/comparison/` lands on the hub.
- Finish Section 3 too: the next step reads "Waiting on answers" / "Section 2's Workbook 1 opens once at least 3 of the people you invited have answered and you've seen how others see you.", with a "Five trusted voices" button to its page.
- Two answer (their links in private windows): still locked. A third answers: Section 2 opens ("Not started"), and the next step reads "How others see you", "Enough of the people you invited have answered…", a green "Compare with how others see you →" and under it "Everyone you invited has replied. Once you look, you can't add anyone else." (with a fourth person invited, "3 of the 4 people you invited have replied. Once you look, …"), in the panel's light text, easy to read over its photo.
- Section 2's card: the same sentence is the line under its two buttons, in place of "Ready to view", in slightly larger, darker type than a status line. On the hub, "How others see you"'s row, the sidebar's entry and the Five trusted voices card's "How others see you →" each open Section 2 at that card and press nothing (the row still washes on hover, with its arrow).
- Press "Compare with how others see you →", on the card or in the next step: the comparison opens at once, with no "Before you look". Back on Section 2 the card reads "Viewed" and is lime; the row, the sidebar's entry and the voices card's pill now open the comparison directly. With JavaScript turned off, the same. The faithful port's results page still opens "Before you look".
- Section 2's page: below Workbook 1's download, the rule, then "When you've finished Workbook 1, come back here to say so." and "I've finished Section 2" under it, clearly apart from the download; the workbook's text ends "…one for each of Sections 2 to 5.". Once Section 2 is finished, the line goes with the button.
- An observer withdraws, leaving two: Section 2 stays open.
- A long pill wraps within its place: from the results page, "Retake the strengths evaluation" and "Delete and retake", then look at the hub before sorting again. The comparison row's "Finish your evaluation first" wraps over three lines at the right of the row, centred, never running over "How others see you", at a wide screen and at about 375px, in a box whose corners are rounded as a one-line pill's are, clear of its first and last lines; the other rows' pills still end at the same right edge, and look as before. The sidebar's chip says the same on one line. (Hand check of 18 Nov: it was "Finish your strengths evaluation to compare.", over four lines, its fully rounded ends cutting into the first and last.)

## The participant's pages in the hub's look (ticket 53b; each page signed in, at a wide screen and at about 375px)

On every page below, check:
- The page is deep brown, as the hub is. The header and the page sit on cream with rounded corners, inset a thin brown border from every edge, and "Credits" is below them on the brown, easy to read. With `ANVILLE_DEMO_NOTICE` set, the thin amber strip is the top of the cream, its top corners rounded, and the header follows straight on beneath it.
- The cream runs across the whole width of the frame, but the page's words keep the narrow column they had, centred. On a phone the words sit about 16px in from the cream's edges, and nothing scrolls sideways.
- The page's title is in the heading face, light and large, as the hub's "Welcome" is; a title that wraps breaks into lines of similar length.
- The hub itself looks exactly as it did before this ticket. That includes its wide layout and its "Welcome, …" heading.

Page by page:
- **A section page** (Section 1, then a paged section such as Before we begin opened from the hub): "← Back to the hub", the title, "Page 1 of 2" where it has pages, and no "Whole section: …" (fix-16). The scripture passages, the long-text questions and the contact list are the same cards as before, on the cream; the 1–10 scales are rows under a fine line, as the wizard's (fix-11).
- **The gate:** under "Mark complete" (or "Continue →"), each requirement still waiting is a pale box with a grey bar on its left; each one met is plain, with a green tick and bar. "← Previous page" sits beside the way on as before.
- **Section 1's Strengths evaluation card:** its status ("Not started", "Complete" …) is a small rounded tag in grey capitals, as the hub's tags are. Once the strengths evaluation is done, "View my results →" leads to the results as before (ticket 61).
- **The pages of Sections 3, 4 and 5** (done on paper): "Download Section 3 (PDF)" and "I've finished Section 3" are in the same look as Section 1's buttons; the same for 4 and 5.
- **Walk with a coach and Five trusted voices** (the hub's side cards, opened): what each waits on is listed as the gate's pale boxes are, with no "Mark complete".
- **The hub's locked sections:** a locked section's row shows its title in grey and what opens it ("Opens once you've …", with any section titles in italics) in grey beneath it, as before; a locked side card's title is grey and not a link.
- **The card sort and fine-tuning** (Section 1's strengths evaluation): the thin progress bar, the card and the five buckets, "↩ Undo last", the all-sorted screen with its counts (the faithful port's; Whatever You Do's shows none since ticket 108), and the sliders look as they did. They now sit on the cream inside the frame. At phone width the buckets stack one above another and nothing scrolls sideways, even as a card flies off. The observer's sort, in a private window, looks the same but stays plain cream, with no frame.
- **The tie-break's pairs** (a participant tied on a framework): the pairs sit centred in the frame, and each option fills the column. At phone width the options are easy to tap.
- **Results:** each framework is a card. Each construct's name sits on the left and its standing on the right, with a gap between them even at phone width, where a long name wraps rather than running into its standing. Every drawing, the generalist's box and a framework's tie-break box are as D5-59b left them, each construct in its standing's colour (fix-16). Centred below: in *Whatever You Do*, Section 1's finish with an outline button beside it (ticket 88); in the faithful port, "Compare with how others see you →".
- **"Before you look"** (the freeze warning): its pale green box, then "Compare with how others see you →", centred. The faithful port's alone since ticket 106: *Whatever You Do* has the warning beside the press.
- **The comparison:** the illustrative note is amber with its right-hand corners rounded. "You" is green and "Others" blue as before. The largest gaps and the questions to reflect on are cards, with no way back at the foot (ticket 96). At phone width each construct stacks: its name, then the drawing, then the words.
- **Removing a contact** (without JavaScript, a person's "Remove" on the contact list): framed like the rest, with its form and buttons as before.
- **Credits:** signed in, framed with the header; signed out, plain cream with no frame and no header.
- **Not framed:** the wizard (Before we begin as new), the observer's pages, the coach's link, sign in, sign up, consent, and the organisations pages (Your groups, Your organisations, leaving a group, replacing a join link, and "This page is for admins") all stay plain cream, with no brown frame (their look is checked below, ticket 53c).

### Ticket 96: A back button at the top of every participant page

Rebuild the frontend. No need to load the pathway again: a participant started on ticket 87's version will do.

- In *Whatever You Do*, each of these opens with an outline button above its title, the first thing on the page, and nowhere else on it a way back: Section 1, Section 2 and a section on paper ("← Back to the hub"); Walk with a coach and Five trusted voices ("← Back to the hub", a button, not the quiet grey link it was); the Strengths evaluation before the sort ("← Back to How you've been designed – your strengths"); the results ("← Back to How you've been designed – your strengths"); and the comparison ("← Back to Your gifts, seen together" once Section 1 is finished, Section 1's button before then). Each lands where it says.
- The results page, once Section 1 is finished, has no "Back to the hub" below the results; the comparison has no "← Return to …" at its foot and no "← Back to results" at its top (once it shows, it ends with a green "On to your reflection →", fix-18; it is never open while Section 2 is locked, fix-19).
- "Before you look" (the faithful port's alone since ticket 106; its button now leads to the hub, fix-21), the retake page, removing a contact without JavaScript, a refusal page and the credits page (signed in) have their way back as the same button, leading where it did.
- Walk with a coach has no "Back to the hub" in its lower button row, whatever the screen (fix-13); the button at the page's top is its way back.
- At about 375px the long "← Back to How you've been designed – your strengths" wraps inside its button, with no sideways scroll. With JavaScript turned off, every one of these buttons works the same.

## The observer's, coach's and account pages in the new look (ticket 53c; each at a wide screen and at about 375px)

On every page below, check:
- The page is plain cream from edge to edge: no brown frame, no header. "Credits" is at the foot.
- The page's title is in the heading face, light and large, as a participant page's title is (ticket 53b); a title that wraps breaks into lines of similar length.
- On a phone the words sit about 16px in from the edges, the buttons fill the width and are easy to tap, and nothing scrolls sideways.

The observer's pages (an observer's link, in a private window):
- **The landing page:** "You've been invited" as the title, the privacy notice in its pale green box, then "I'm answering for …  →". With `ANVILLE_DEMO_NOTICE` set, the full amber notice is above the title.
- **The observer's own page:** "Answering for …" as the title, the link to bookmark in its box with "Copy", then the relationship drop-down and the sort as before.
- **The thank-you** (after sending): a card with "Thank you" in the heading face, then its sentence; below the card, "Withdraw my answers" as a small grey line (ticket 109).
- **Withdrawal:** "Withdraw your answers" as the title; a card with its sentence and, with room above it, the button. After pressing it, "Your answers have been withdrawn" in the heading face, then its sentence.
- **A dead link** (a wrong, expired or revoked link), **a used one** (the landing page's link again, after starting from it) and **a frozen one** (answer collection frozen, ticket 55): the first two are a title and a sentence; the frozen landing page and own page show the card with its heading in the heading face.
- **Stop reminders** (a reminder's stop link): the title, then a card with the sentence and, with room above it, the button; once pressed, "Reminders stopped" in the heading face.
- **An error page** (`/no-such-page/` with `DEBUG` off): the title, the message, then "Go to the homepage" a clear gap below it.

The coach's page (the coach's link, in a private window):
- Before answering: "… has asked you to be their coach" as the title, then the card of commitments, "What you'd be agreeing to" at the size of the participant's coach checklist headings, not as large as the title.
- Accepted ("Thank you — … will be told", or later "You're …'s coach") and declined ("That's a good answer"): the green or amber box with its heading at that same card size.
- Once shared: the guide, then "…'s results" and "How others see …" (in the faithful port, "How others experience …") as titles the size of the participant's results title, with the results and comparison beneath as the participant's own pages draw them, and at phone width the comparison stacks as theirs does.

The account pages (signed out unless said):
- **Sign in, sign up, password reset** (and its email's new-password page): the title, the line beneath it, the form in its pale box, the button across it.
- **Sign out** (`/accounts/logout/` opened directly): the question, then "Sign Out" alone, with no empty box round it.
- **Consent:** "Before you begin" as the title; "What is stored", "Who sees what" and "Your choice" smaller than it, each with room above. "I agree" and "I do not agree" as before. **Consent not given:** "Read the text again", then "Sign out" a line below it, not touching it.
- **Joining a group** (`/join/<token>/`): "Join …?" as the title, what the admins see, "Join", then "Not now, go to your pathway" a line below. "You're already in this group" and "This link no longer works" are a title with their button or sentence.

The organisations pages (signed in; these keep the participant header, the one difference from the checks above):
- **Your groups** (at `/groups/`; the hub no longer links it, ticket 95): plain cream with the header and no brown frame; "Your groups" as the title, then each group's name, its organisation, what its admins see and "Leave this group". With none, "You're not in any groups."
- **Leaving a group** ("Leave this group"): "Leave …?" as the title, its sentence, then "Leave this group" and "Stay in this group" across the width, one beneath the other.
- **Your organisations** (signed in as an admin, from the hub's foot): "Your organisations" as the title, each organisation's groups with their join links, and the "New group" form as before.
- **Replacing a join link** (an admin's "Replace link" under a group): "Replace the join link for …?" as the title, its sentence, then "Replace link" and "Keep this link" as leaving's buttons are.
- **This page is for admins** (`/organisations/` opened directly, signed in as someone who is not an admin): the title, its sentence, then "Go to your pathway".
- At about 375px, each of these: the header fits, the words sit about 16px in from the edges, the buttons fill the width, and nothing scrolls sideways.

Google sign-in's own pages (needs the Google client pair, as above):
- **Finishing a sign-up** (only where the enrolment code is asked for, ticket 93): "Sign up with Google", then "You're signing up with your Google account. One last step: please fill in this form.", the form, and "Sign up". Not "You are about to use your Google account to login to example.com".
- **Going on to Google** (`/accounts/google/login/` opened directly): "Sign in with Google", "You're about to sign in with your Google account.", then "Continue" alone, with no empty box round it.
- **Cancelled** (cancel at Google's account chooser): "Sign-in cancelled", then "You cancelled signing in with your Google account. If you didn't mean to, you can sign in again.", "sign in" leading to sign in.
- **Failed** (`/accounts/3rdparty/login/error/` opened directly): "Signing in with Google didn't work", then "Something went wrong while signing you in with your Google account. You can try again.", "try again" leading to sign in.

The homepage (`/`):
- The headline is "Everyone has a purpose. Do you know yours?", as v3's is; so is the heading of the callings carousel near the foot.
- Beneath the hero, "Whatever You Do is a pathway for discerning your purpose." then a row of small cream pills: Scripture, Strengths evaluation, Peer feedback, Coach oversight, Journey. At phone width they wrap onto two or three centred lines.
- Nothing offers what does not exist yet: no newsletter card, no "Get in touch" card or email address, no "Support our work" section or donation, and no "Ask us about coaching", "Talk to us" or "Ask about supporting the work". The coach band in "How it works" is its icon and sentence alone, and the churches section ends with its three points.
- There is no "Ideas to explore" section; the story from a parent, labelled "Impact", follows the churches section (ticket 99).

### Ticket 109: What participants and the people they ask are told (rebuild the frontend, load the pathway again, and use a participant started after that; wide screen and about 375px)

- **The observers' note** (a new link, in a private window): "You've been invited", then the note in its pale green box with no "[Draft: …]" line; its first paragraph describes two quick rounds with nothing to adjust, "Haven’t seen this" and about 7 minutes, and its third ends with what a retake does. Each paragraph is its own, set apart from the next by a small gap, as in the pathway's own green boxes (hand check of 19 Nov: they ran together), and at phone width the box's words sit inside it with nothing scrolling sideways.
- **The thank-you after sending** (the same observer, after sending): the "Thank you" card holds only its heading and sentence; "Withdraw my answers" is a small grey line below the card, a clear gap from it, and leads to "Withdraw your answers" as before. Hovering turns it green.
- **A coach's page after accepting** (the coach's link, in a private window, then "Accept →"): below the green "Thank you — … will be told" box (and its "What happens next"), "Withdraw my data" is a small grey line, quieter than the box's text, as in the feedback's picture of 30 October but no longer full size; it leads to "Withdraw your data" as before. Once the participant shares the results, it is the last line of the page, below them.
- **Five trusted voices:** above the first row, a small grey line, "Adding someone doesn't email them: send each person their link yourself.", the size and colour of "Five is a good number, but you can add more." below the rows. At phone width it wraps within the card.
- **The sidebar** ("Your pathway"), with Section 1 finished and enough people answered: the links below the entries read "Your results", "How others see you", "Five trusted voices" and "Walk with a coach", each opening the page it names, the comparison headed "How others see you" since sprint-3d-r1-fix-1 ("How others experience you" before). In the faithful port (load it again): "Your results", "How others experience you" and "Invite others to assess you", as before.
- **The time** (a new participant): the welcome at the end of Before we begin and the hub's next step say the strengths evaluation takes about 7 minutes, (the hub had a row for it reading "About 7 minutes" until 1 Dec); Section 1's card says "in two quick rounds", with nothing about fine-tuning.
- **Consent** (`/consent/`; the entry page showed it too until 1 Dec): under "Who sees what", "You see everything you write, except your letter to your future self once you seal it: …", wrapping as one paragraph. Someone who agreed before this is not asked to agree again.
- **The privacy page** (`/privacy/`): "If someone asks you to rate them" ends its second paragraph with what a retake does.

## Before we begin as a wizard (ticket 50; load the pathway again first, then sign up as someone new)

- After the entry page, Before we begin opens as the wizard, beside a photo (a different one on each page: ticket 101): no header, no "Your pathway", no link to the hub; "Step 2 of 3" with three bars at the top, two of them filled, the entry page being step 1 (ticket 92). Page 1 is the reason alone; "Continue →" leads to page 2, the five ratings, with "← Previous page" beside the way on.
- Going to `/hub/` part-way lands on the page reached. The last "Continue →" lands on "Welcome, [name]" (sprint-3c-r3-fix-7), whose "Continue →" leads to the hub, Before we begin listed as complete, and the hub never sends you back. Its entry opens it as an ordinary section page, header and sidebar included, the ratings fixed.
- `/credits/` lists "Photograph of a figure facing the sun, by Andreas Rasmussen on Unsplash, Unsplash License." among the site's photographs (ticket 101; linked since sprint-3d-r1-fix-5).
- Phone width: the photo sits above the page, the ratings fit without scrolling sideways.
- The photo is as tall as the window on both pages, at a wide screen and at a tall one (over 900px high): no bare dark strip beneath it, whether at the top of the ratings or scrolled to their end, and the photo the same size and crop on page 2 as on page 1, never zoomed. At about 375px it sits above the page as before (fix-10).
- Pressing Enter in an answer (with a rating's point focused, chosen or not, or a reason's card) does nothing: the page stays as it was, never "Not saved. No answer was sent." on a page of its own (fix-7).

### 1 Dec: the hub lists sections alone (rebuild the frontend first; no pathway reload needed; wide screen and about 375px)

This replaces every earlier check of the hub's "Strengths evaluation" and "How others see you" rows. Their entries in "Your pathway" are as they were.

- On the hub, nothing is listed under "01 How you've been designed – your strengths" or "02 Your gifts, seen together": each is one row, as Sections 3 to 6 are, with its pill and arrow in line with theirs. Hovering anywhere on an open row washes the whole row and moves its arrow. "Your pathway" still lists "Strengths evaluation" under Section 1 and, once the evaluation is done, "How others see you" under Section 2.
- The ways to each: before the evaluation, the hub's next step opens Section 1, whose "Open the strengths evaluation →" leads to it; after it, Section 1's "View my results →"; and once Section 2 is open, its "How others see you" card, the Five trusted voices card and, when nothing else comes first (such as walking with a coach), the hub's next step.
- After "Delete and retake", with no cards placed: Sections 1 and 2 still read "Complete", and the hub's next step is "Strengths evaluation", leading to the sort. In "Your pathway", "How others see you" reads "Finish your evaluation first" and leads there too.

### 1 Dec: the onboarding's layout (rebuild the frontend first; sign up as someone new; no pathway reload needed)

- **On a real iPad, in Safari, turned sideways** (this can't be tried in a desktop browser): on each page, "Log out" and the logo are in view at the top and "Credits" and "Privacy" at the foot, and dragging the page up doesn't slide it beneath the demo strip. "Welcome, [name]" doesn't scroll at all. Try it with several tabs open, so the tab bar shows.
- **Below 900px wide**, on each page: the photo is never more than a quarter of the window's height (Chrome's iPhone SE, 375 x 667, is the one first tried), with all of its verse and reference inside it and the box straight beneath it. On a tablet held upright the word ("Begin") is under the verse; it isn't in a window 800px high or less, or at phone width. On a phone on its side the reference follows the verse on its line.
- **Drag the window from 900px wide down to about 260px**, on each page: what matters in the photo stays in the middle of what shows of it, with no bare strip at its top or foot: both musicians' faces and the violin on "Where are you coming from?", the head on "About you" (the sun out of view or at the very top), the hand and the grass on "Before we begin", the cup and the notebook on "Welcome". The verse is easy to read on each. Over 900px wide, the photos look as they did.
- **At 375 x 667**: the spaces are small: the heading close under the step bar, "What's bringing you to the course?" close under "Before we begin", and "Continue →" close under the last card. "About you" and "Welcome" fit without scrolling. **In a tall window** the same spaces are wider, and the step sits in the middle; drag the window's height up and down, and they grow only while nothing scrolls, and are at their smallest once something does. Press "Continue →" with something missing: the refusal shows beneath it, over nothing.
- At about 260px wide, no words run off the right-hand side.
- **"Where are you coming from?" on a large screen** (1440 x 900 and up) and on an iPad on its side: all five statements, "← Previous page", "Continue →" and the links at the foot show without scrolling. "Strongly disagree" and "Strongly agree" are at either end of each row of buttons. At 1920px wide each statement is on one line; at 1440 and on an iPad only the fourth, the longest, takes two. The page's edges line up with "Log out" and the logo. Choose points by mouse, touch and keyboard (Tab, then the arrow keys): each saves as before. Below 900px wide the two ends are above the buttons, as before, and so are the letter's closing questions in Section 6 at any width.

### Ticket 83: Messages only after a press, and Before we begin's "Log out" (rebuild the frontend, load the pathway again, and use a participant started after that)

- Page 1 of Before we begin, on arrival: no message under "Continue →", and the button is green, not grey. Press it with no reason chosen: "Choose what's bringing you to the course to continue." shows beneath it, alone (fix-2). Choose a reason and press "Continue →" straight away: page 2 opens.
- Page 2: no "Answer all five to continue" on arrival, and choosing a point shows no "Saved" beside it. Press "Continue →" with one rating unanswered: "Answer all five to continue" shows once, unticked, and nothing ticked is listed.
- Section 1 ("I've finished Section 1"): no "Complete the…" lines on arrival, and the button is green; pressed before the work is done, only the missing ones show.
- Walk with a coach and Five trusted voices: no "Choose a coach and send them their link." or "Add at least 3 people." on their pages, at any time.
- Five trusted voices, with JavaScript: "Get link" on an empty row is an outline; typing a name turns it green, and clearing the name back to an outline. Press it with no name: the row says what is missing. With JavaScript off, every "Get link" is green.
- Top left of both pages of Before we begin: "Log out", in place of "Exit". Pressing it lands on the homepage signed out (the homepage offers sign-in, and `/hub/` asks you to sign in). The same with JavaScript off.
- At about 375px: "Log out" sits on the left of the step bar, on one line; the messages under "Continue →" wrap within the page.
- The faithful port is unchanged: its onboarding lists every requirement beneath a grey "Continue →" from the start, ticked once met.

### Ticket 92: The entry page: first name, 18 or over, and consent (after `migrate`, rebuild the frontend and sign up as someone new; no need to load the pathway again)

- Signing up by email lands on "About you" in the wizard's layout: "Log out" top left, "Step 1 of 3" with one of three bars filled, the figure facing the sun as its photo, the Ephesians 2:10 quote on it. The sign-up form had "First name" and no "I am 18 or over".
- "First name" shows the name given at sign-up and can be changed; below it "I am 18 or over", then "I agree to Whatever You Do storing my answers, including personal things I choose to share, such as my faith or my health, as set out in the privacy notice." (sprint-3c-r3-fix-7), each beside its box, "privacy notice" a link to the privacy page (ticket 100), and nothing under it ("What this means" went on 1 Dec).
- The consent page (`/consent/`, after agreeing) has the consent text, with "Draft wording" at its top, no paragraph on a group's admins, "Agreeing is up to you." with nothing about an enrolment code, nothing about staying in groups after withdrawing, its paragraph ending "You can withdraw at any time from “Your consent”, linked at the foot of your hub." (never "from this page", fix-3), and "Version 3 of this text." at its end.
- On arrival no refusal shows. Press "Continue →" with the name cleared and both boxes unticked: "Add your first name.", "You need to be 18 or over to take part." and "You need to agree to take part." each under what it refuses, the field and boxes outlined in red, and what was typed or ticked kept. `/hub/` still comes back to this page. With JavaScript the page neither reloads nor moves, and the focus stays on "Continue →"; without, the page comes back opened at the form, not at the top (fix-2).
- With all three given, "Continue →" opens Before we begin at "Step 2 of 3". After finishing it, the hub greets you by the name given on the entry page, and "Your consent" at its foot shows "You agreed to version 3 of this text".
- Withdraw there, then open `/hub/`: it goes to the consent page, not "About you", and `/about-you/` leads to the hub. A participant who agreed to version 2 before is asked again on the consent page too, never on "About you".
- At about 375px: the field fills the width, each long label wraps beside its box, and "Continue →" sits on the right (sprint-3c-r3-fix-4; it filled the width before).

### sprint-3c-r3-fix-4: the onboarding wizard against v3 (rebuild the frontend; sign up as someone new; beside v3's onboarding, `Prototypes for reference/whatever-you-do-site-hackethon-artifact-v3/index.html#onboarding`)

- "About you" and both pages of Before we begin fill the window beneath the demo strip, edge to edge: no cream page footer below the box, no side margins, the brown showing only as the thin edge round the photo and the box. "Credits" and "Privacy" sit inside the box at its bottom right and open their pages.
- Page 1: the reason's seven options are cards in two columns, as v3's, each its label in the heading face; clicking one turns it dark with light text. Since ticket 112 clicking another chooses it too, rather than moving the choice, and the keyboard is as below, under Ticket 112. A chosen reason is still chosen after a reload. With JavaScript off, choose one and press "Save": the page comes back with it chosen.
- No dark panel behind the heading and questions on any page, and no line above "Continue →". "← Previous page" on page 2 is a plain underlined link on the left, readable, and "Continue →" a pill on the right.
- Page 2: the five statements are rows under fine lines, in the heading face, not white cards. On a short window the ratings scroll within the box, the photo staying in view, and nothing shows below the box at their end.
- At about 375px: the photo sits above the page, the cards in one column, and the page scrolls as any other, the demo strip held at the top, ending at the box with nothing below it.
- The homepage's five steps, with JavaScript off, are still dark panels with light text.
- The faithful port's onboarding (a section page, not a wizard) still asks the reason in a drop-down, with the page footer below.

### sprint-3c-r3-fix-7: the onboarding wizard's verses, labels, welcome and consent tick (rebuild the frontend, load the pathway again, and sign up as someone new; beside v3's onboarding)

- "About you": on the photo, "For we are his workmanship, created in Christ Jesus for good works, which God prepared beforehand, that we should walk in them." with "Ephesians 2:10" under it, and "Begin" large at the photo's foot. The tick reads "I agree to Whatever You Do storing my answers, including personal things I choose to share, such as my faith or my health, as set out in the privacy notice."
- Page 1 (the reason): "Commit your work to the LORD, and your plans will be established.", "Proverbs 16:3" and "Choose"; the heading still "Before we begin".
- Page 2: "Having gifts that differ according to the grace given to us, let us use them", "Romans 12:6" and "Reflect"; headed "Where are you coming from?", a little smaller than page 1's heading. The five ratings sit closer together, with no empty gap under each; a refused rating still says why under it. "← Previous page" is at the far left of the foot, "Continue →" at the far right.
- The last "Continue →" opens "Welcome, [the first name given]", large and centred, "You’re all set. Section 1 starts with the strengths evaluation, which takes about 7 minutes." (ticket 109) and "Continue →", which opens the hub. "All set" beside the counter, all three marks on; on the photo (the notebook), "Whatever you do, work heartily, as for the Lord and not for men", "Colossians 3:23" and "Welcome". `/sections/onboarding/welcome/` before the wizard is done leads to the page reached.
- At about 375px: each of these reads, the photo above the page, its large word hidden as before.
- A participant who agreed before this change is not asked again: the consent page still shows "You agreed to version 3 of this text".
- The faithful port (no wizard): "About you" shows the Ephesians 2:10 verse in full, with no word under it.

### sprint-3c-r3-fix-11: the 1–10 ratings stay put, and the letter's match the wizard's (rebuild the frontend, load the pathway again, and use a participant started after that; wide screen and about 375px)

- "Where are you coming from?": press a number on the first statement. Its number fills and shows top right; the next statement does not move. Change it to another number: nothing below jumps, not even for a moment. Do both on the last statement too, and once with the network slowed (DevTools, "Slow 3G"): "Saving…" may take a row then, as a slow save says so.
- "A letter to your future self": the five closing ratings are rows under a fine line, the prompt in the heading face and the chosen number top right, the ten buttons as the wizard's, no card around them; pressing one fills the points below it. Since sprint-3c-r3-fix-15 they say nothing on a save (below).
- The letter has no "This part: …" above its task or above the closing ratings' introduction.
- The faithful port's ratings (its onboarding and letter) take the same rows, and still say "Saved".

### sprint-3c-r3-fix-15: the letter's ratings save quietly (rebuild the frontend, load the pathway again, and use a participant started after that; wide screen and about 375px)

- "A letter to your future self": press a number on each of two closing ratings. No "Saved" shows under either, no empty row sits under them, and nothing below moves, as on "Where are you coming from?". Reload: both numbers are kept.
- Writing the letter itself still shows "Saved" under it.
- With the network off (DevTools, Offline), press a number: "Not saved." with its reason shows under that rating.
- Without JavaScript: the page's one "Save", beside the seal, saves every rating chosen, coming back with each number chosen (sprint-3d-r1-fix-6, in place of a Save under each rating).
- The faithful port's letter ratings still say "Saved".

### Ticket 112: Before we begin's reasons and photos (rebuild the frontend, load the pathway again, and sign up as someone new; wide screen and about 375px)

- Page 1: under "What's bringing you to the course?", on its own smaller line, "Choose as many as apply. There's no wrong answer.", then the seven cards. Click three: each turns dark with light text and stays so. Click one of them again: it turns light again, the other two staying dark. Reload: the same two are dark.
- Untick every card, then press "Continue →": "Choose what's bringing you to the course to continue." shows beneath it, alone, and page 2 does not open. Tick one and press "Continue →": page 2 opens.
- Keyboard only: Tab reaches each card in turn, with a green outline on the focused one, and Space ticks or unticks it, saving each time. With JavaScript, Enter on a card does nothing.
- With JavaScript off: tick two cards and press "Save": the page comes back with both dark. Untick both and press "Save": none is dark, and "Continue →" is refused as above.
- At about 375px: the cards are one column, the note wraps within the page, and the photo sits above the page.
- Each page of the wizard shows the same photo as before this change (the figure facing the sun on "About you", the grass on the reason, the woman in the wheat on the ratings, since sprint-3d-r1-fix-5 the musicians in the wheat, the notebook on the welcome), filling the panel with no bare strip, the verse readable on it, the photo staying in view while the ratings scroll. `/credits/` still lists each of their credits once, among "Video and photographs on the site". New photos are for ticket 115.
- A participant who started before the pathway was loaded again still sees the reason as before: one choice, a second click moving it.
- The faithful port's onboarding still asks the reason in a drop-down.

## The hub's next step and its photo (load the pathway again first; ticket 49b)

- Once Section 1 is next: "Start with your gifts." and "Start with the strengths evaluation, which takes about 7 minutes." (ticket 95; ticket 109), over the grass photo, shaded so the words read clearly, the panel taller, as the prototype's. "Begin" leads into Section 1.
- `/credits/` lists "Photograph of grass, by Oliver Pacas on Unsplash, Unsplash License." under "Photographs", after the scripture notices (linked since sprint-3d-r1-fix-5).
- Without a photo of its own from the pathway, a step is drawn over the stylesheet's photo for it (sprint-3c-r3-fix-8).
- Phone width: the photo fills the panel without stretching, and the words stay readable.

### 18 Dec: the hub's next step and the voices card once answers are in (ticket 131; five people added on Five trusted voices)

- Once everyone with a link has answered, the Five trusted voices card's pill reads "3 answers received" (the number that answered), in lime, with "You can still invite more people." under the card's title. It read "All answers received".
- With five people's answers in and a coach chosen (answered or not): the hub's next step is "Your gifts, seen together", ahead of "The shape of your life".
- With five answers in and no coach chosen: the next step is "Walk with a coach".
- With three or four answers in: as before, the next step is whatever else is open, and Section 2 is not pressed on anyone.

### 18 Dec: rating screens end with two buttons (ticket 144; `migrate`, load the pathway again and rebuild the frontend first; someone new)

- Before we begin, "Where are you coming from?": in place of "Continue →", a grey line, "Sharing these ratings with Whatever You Do is done anonymously and allows us to report on how effective the process is.", then "Save my answers privately" (outlined) and "Save my answers" (green), side by side on a wide screen. With a rating missing, either press is refused as "Continue →" was. Either leads on to the welcome.
- Section 6, "Where are you now?": the same line and buttons in place of "Save my answers and seal my letter", with a line above them: "When you save your answers here, your letter will be sealed and no longer visible to you until the date you picked, when we'll email you that it's ready to open." Either press seals the letter.
- "Your consent" after "Save my answers" on either screen: a paragraph "Sharing your ratings." and "Stop sharing my ratings". Pressing it removes both. After "Save my answers privately" on both, neither shows.
- `/privacy/`, "Why we are allowed to use it": the second point says ratings are shared only by "Save my answers", without a name, and can be stopped from "Your consent".
- With JavaScript off both buttons work, and Enter in a field presses "Save", never either of them.

### 18 Dec: the starting and closing ratings side by side (ticket 56; load the pathway again and rebuild the frontend first; a participant with all six sections complete)

- The finished hub has a link above "Email us your feedback": "If you're interested, have a look at how you answered the questions about calling at the beginning and end of this process". It opens "Where you were, and where you are now": a table of the five questions, each with its number "At the start" and "At the end", and "← Back to the hub".
- Before everything is finished, the hub has no such link, and `/ratings/` leads back to the hub.
- The faithful port has neither the link nor the page.

### 18 Dec: the demo notice says how to find the demo shortcuts (ticket 142; rebuild the frontend first; `ANVILLE_DEMO_NOTICE` set)

- The hub: the notice ends "Hold Alt (Option), or press here, for demo shortcuts.", "press here" underlined. Pressing it shows "Open a section (demo only)" under "Welcome", with the focus in its list. Tab reaches "press here" and Enter presses it. On a phone or tablet it is the way in.
- The same sentence ends the thin "Demo" strip on a participant's sort and on the sort of someone rating a participant, and its press shows "Load a demo profile (demo only)".
- On a page with nothing to reveal (a section's page, the homepage, sign-up), the notice is as it was. With JavaScript off the sentence never shows.

### 18 Dec: the hub once everything is finished (ticket 137; load the pathway again and rebuild the frontend first; a participant with all six sections complete and a letter sealed; wide screen and about 375px)

- In place of "Nothing is waiting for you right now.": "You've finished working through Whatever You Do.", then "Well done for putting in the effort, we hope this was helpful to you!", "Your letter to your future self opens on [its day]. We'll email you that day to say it's ready.", the two paragraphs of what we hope comes next, an underlined "Email us your feedback", and a green "Share Whatever You Do". With no letter sealed, or once it has opened, the letter's sentence is not shown.
- "Email us your feedback" opens an email to the feedback address (`email.feedback` in the environment's values, or else the address the site's email comes from) with the subject "Feedback on Whatever You Do".
- "Share Whatever You Do" opens three ways under it, with JavaScript off too: "Share by email", which opens an email with no recipient, the subject "Whatever You Do: a course on discerning your calling" and the invitation as its body; the homepage's address with "Copy link"; and the invitation with "Copy invitation". Each Copy button reads "Copied" once pressed. Nothing names the participant.
- At about 375px nothing runs off the side: each Copy button sits under its field.
- A participant with a section still to do sees their next step as before, and one whose open sections are all done but who has locked ones left still sees "Nothing is waiting for you right now."

## Back to the hub and Section 1 (ticket 41b)

- Completing onboarding, and later Section 1, lands on the hub with the next step's card highlighted.
- In the faithful port, before Section 1's reading is confirmed, the Strengths assessment shows "Locked" and is not a link, on the hub and in "Your pathway", and the hub says "Opens from How you've been designed, once you've read the passages."; typing `/sections/strengths/` lands on the hub. Once the reading is confirmed, it opens. In *Whatever You Do* it opens with Section 1, which has nothing to confirm (ticket 87).
- On the hub, the Strengths evaluation sits inside Section 1's card, indented and quieter, on a line of its own; in "Your pathway" it is indented under Section 1. Both read well at phone width.
- A screen reader announces the Strengths evaluation as a list nested within Section 1's entry.
- Before the sort, the Strengths evaluation's page starts with "← Back to How you've been designed – your strengths" and has no "Mark complete". Once the sort is in, its chip reads "Complete" on the hub, in the sidebar and on Section 1's card. (Since ticket 106 *Whatever You Do*'s has no chip of its own on the hub or in the sidebar, Section 1's saying it.)
- Once the sort is in, opening the Strengths evaluation from the hub, from "Your pathway", or by typing `/sections/strengths/` opens your results (or, with tie-break pairs still to answer, the next pair); the page saying only "Your sort is in. See your results" never shows. Same in both pathways.
- The results page's "← Back to How you've been designed – your strengths" lands on Section 1 (the faithful port's "← Back to Section 1: How you've been designed"). The faithful port's comparison has the same at its top; *Whatever You Do*'s always leads to Section 2, the comparison opening only with it (ticket 96, fix-19).
- On the hub, Section 1 and Section 6 read "How you've been designed – your strengths" and "A letter to your future self", with no "Section 1: " or "Section 6: " before them, beside their "01" and "06".
- In a pathway whose Section 1 asks for the coach's or the observers' links (Whatever You Do no longer does, ticket 52), those requirements beneath "Mark complete" are links, to the coach page and the invitations page; once met, each is ticked and plain.

## Autosaved answers (long text, 1–10 scale, single select)

- Typing or choosing shows "Saved"; changing the answer again clears it; a slow save shows "Saving…".
- With the server stopped, a save says "Not saved. Check your connection, then try again."
- A refused answer shows its reason where "Saved" would be.
- Near the 20,000-character limit, the text box says how many characters are left.
- Without JavaScript, the page has one "Save", beside its way on, which saves every answer on the page (sprint-3d-r1-fix-6, below). With JavaScript it is hidden, and no answer has a Save of its own.
- Without JavaScript, pressing the page's "Save" (or Enter in a rating) with nothing chosen comes back to the same page at the "Save", nothing stored. With JavaScript, Enter in an answer never reloads the page (fix-7).
- Screen reader: "Saved" and a refusal are announced.
- Ghost text (Section 1's reflection, the letter): it shows in grey in the empty box, is readable against the background, and disappears as you type. A screen reader names the box by its prompt, not by the ghost text.
- The reason in the faithful port's onboarding (in *Whatever You Do*'s wizard it is cards since sprint-3c-r3-fix-4): it looks like the prototype's account-screen drop-down (a small dark caret at the right, not the browser's arrow), and is amber while "Select..." is showing, turning white once a reason is chosen, with or without JavaScript. The drop-down shows "Select..." until a reason is chosen, and choosing one shows "Saved" with no button press. Going back to "Select..." shows "Saved", turns the drop-down amber again, and unticks "Choose what's bringing you to the course" beneath the button; a reload still shows "Select...". Keyboard only: Tab reaches it, and the arrow keys change it (each change saves). It fills the card's width at phone width.

### sprint-3d-r1-fix-6: Every answer on a page goes with every press (rebuild the frontend; no pathway reload or new participant needed; JavaScript switched off in the developer tools unless a check says otherwise; wide screen and about 375px)

- Before we begin's page 2 ("Where are you coming from?"): no rating has a "Save" of its own. One "Save" sits at the foot, to the left of "Continue →", the same outlined small pill the ratings' Saves were. Choose 3 on the first rating, 5 on the second and 8 on the third, then press "Save": the page comes back at its foot with all three chosen. Reload: still all three.
- Choose the last two as well, without pressing "Save", and press "Continue →": the welcome opens, which it does only once all five are stored. With a new participant, choose three and press "Continue →": the page comes back at its foot with "Answer all five to continue" alone beneath it, and the three still chosen.
- Page 1 (the reason's cards): tick two and press "Continue →" at once: page 2 opens, and "← Previous page" shows both still dark. The "Save" there sits to the left of "Continue →" too.
- Section 6, page 2: choose two closing ratings, change the date beside "Open it on", and press "Save": the page comes back at its foot with both ratings chosen and the date picked, its words beside it. Choose the rest and press "Save my answers and seal my letter": the letter is sealed until that date, every rating kept. On another participant, choose two ratings and press "← Previous page", then "Save my letter and continue →": both still chosen.
- Section 6, page 1: type a letter and press "Save": the page comes back at its foot, the letter as typed; "Save my letter and continue →" sits to the right of "Save".
- A refusal names the answer: open Before we begin's page 2 in the developer tools' Elements panel, change one rating's `value="7"` to `value="11"`, choose it and two others, and press "Continue →". The page comes back at its foot with "Answer all five to continue" and, beneath it, "“…” was not saved. Choose a number from 1 to 10.", naming that rating's statement; the other two stay chosen. The same with "Save": only the named line.
- The faithful port: onboarding's page 1 has one "Save" to the left of the greyed "Continue →". Choose a reason and the four ratings, press "Save": every answer comes back chosen and "Continue →" is no longer greyed, its checklist all ticked. Its letter's page (the letter, its ratings beneath it) and its calling statement's (after its reading) do the same with "Mark complete". A page with nothing to answer (the strengths evaluation's, a workbook's) has no "Save".
- A page whose answers are all fixed (the faithful port's onboarding page 1 once complete has its reason still open, so a "Save" stays; Section 6's page 2 once sealed has none) shows "Save" only while something can still be changed.
- With JavaScript on: no "Save" anywhere on these pages; each rating, reason and the letter save as they change, as before ("Saved" where they said it, nothing in the wizard or under the letter's ratings). Enter in a rating does nothing. "Continue →" and the seal work as before.
- Keyboard only, without JavaScript: Tab from the last answer reaches "← Previous page" (where there is one), then "Save", then the way on (on Section 6's page 2, "Save", the seal, then "← Previous page", as under sprint-3d-r1-fix-3 above); Enter in a rating presses "Save".
- At about 375px: "← Previous page", "Save" and the way on share a row where they fit; the way on wraps to a line of its own rather than the page scrolling sideways.

## The contact list ("Who knows you best?")

- In Whatever You Do it is the Five trusted voices side card's page (in the faithful port, onboarding's last page, reached by "Continue →" from the ratings): a numbered row per person, "First name" narrower than "Email address", the first three marked "Needed" and the next two "Optional" (in the faithful port, five "Needed"). The intro no longer says "anonymous".
- "Get link" on an empty row comes back with that person listed and their link in a dialog, with Copy; once all five rows are filled a sixth empty one appears. A change to a person saves when the field is left, changing only them, and their link keeps working.
- A bad address (`jo`, `jo@`, `jo@example`) or a missing name or email comes back with "Not saved." and why in that row, as typed, the field at fault red. The browser does not stop it first.
- Two tabs: open the page in both, add Priya in one, then in the other (not reloaded) change Jo's email and save. Priya is still listed, and her link still opens "You've been invited".
- After Before we begin is complete, people can still be added and changed. `/invitations/` opens this page.
- Phone width: each row's fields stack, nothing scrolls sideways.
- Screen reader: each field is read as "Person 1, first name" and so on; the row numbers themselves are not read; a marked field is announced as invalid.
- Phone width: each row's name and email stack beneath its number, full width.

## The coach's details (Whatever You Do's coach page)

- Going ahead (all Yes, or "I'm still confident — ask Sam"): within the gold box, beneath "The next step is to ask them properly.", come the tick "I've spoken to this person and they're happy to receive a link from me about coaching me through this course.", then "Save Sam as your coach" and "Choose someone else". No name or email box (ticket 94); the tick sits beside its words, not above them.
- Saving with the box unticked says "Tick the box to confirm you've spoken to them." beneath the tick, and nothing is saved.
- Saving shows "You've chosen Sam", with no email address, Sam's link shown once to copy (see "The coach's link"), then one row: "Make a new link", "Choose someone else" and "Remove", without reloading the page. A reload, or coming back through the hub, shows the same, without the link.
- "Choose someone else" starts the checklist again, with "Sam stays your coach until you save someone else." and "Keep Sam" beneath its "Continue →". Enter in the name box goes on to the questions, not "Keep Sam". On the questions, with an answer chosen, Enter goes on like "Continue →", never back to the intro, and "Back" still shows on the left, at phone width too (fix-12). "Keep Sam" goes back to "You've chosen Sam" (or "Sam is your coach" once they have accepted). A reload before saving anyone new still shows the coach saved before. "Remove" goes back to the intro, and a reload shows the intro.
- Without JavaScript: saving and "Remove" come back to the coach page at the checklist; a refused save comes back as the whole coach page with its reason.
- Screen reader: the refusal is announced; a refused field is announced as invalid when Tab reaches it.
- Phone width: the tick and buttons fill the card's width.

### Ticket 94: Walk with a coach on one screen, with no email address (rebuild the frontend; no need to load the pathway again)

- From the hub's Walk with a coach card, give a first name and answer all Yes: the verdict card, "Sam sounds like the right person", holds the tick and "Save Sam as your coach" itself, with no name or email box anywhere on the way. Tick and save: "You've chosen Sam" replaces it on the same page, with the link shown once, "Make a new link", "Back to the hub", "Choose someone else" and "Remove". "Back to the hub" goes to the hub.
- Answer one question No (not "Can ask questions…"): "Worth a second thought" ends "None of this rules Sam out. When Sam opens their link, they'll be asked to agree to the same six things you've just answered, including asking questions rather than handing out answers." "I'm still confident — ask Sam" leads to the verdict card, as above.
- Across the intro, the questions and each outcome: body paragraphs are all one size, and the small notes (under the intro, under each question, "Sam stays your coach…") are all one size and colour.
- The link dialog on Five trusted voices' page and the link beneath "You've chosen Sam" both say "This link is shown only this once. If you lose it, make a new one here; the old one will stop working.", and once a link exists, each person's button and the coach's read "Make a new link".
- Open Sam's link in a private window: the line above "Accept →" says "We keep only your answer and the name {participant} gave us for you. By accepting, you agree to us keeping that you've accepted, and to {participant} being told you've agreed to all six. You can withdraw your data on this link at any time while it works. If you decline, {participant} is told only that you declined, not which boxes you ticked.", with the participant's first name for {participant}, and nothing about an email address (fix-3, fix-4).
- Without JavaScript: saving from the verdict card comes back to the coach page showing "You've chosen Sam" and the link, and the page's top button leads to the hub.
- Phone width: the verdict card's tick and its two buttons fit the card, and "You've chosen Sam"'s three buttons wrap within it.

### 18 Dec: a few "not sure" answers are a second thought (ticket 132; load the pathway again first; Whatever You Do, on Walk with a coach)

- Answer "Not sure" to three questions other than the first, and Yes to the rest: the amber card, headed "This may be worth a second thought", lists the three with why each matters, then "The answers above indicate it's worth thinking about whether this person is a suitable potential coach for you.", then "Choose [name] anyway" and "Think about someone else". "Choose [name] anyway" leads to "[name] sounds like the right person" without "You've said yes to all six".
- One No to a question that isn't critical (knows you, wisdom, time), with up to two "Not sure": the same amber card.
- "Not sure" to the first question, on their faith, with Yes to the rest: the red "Try someone else", with no way to choose them. The same for four "Not sure" answers, for two Nos, and for a No to the faith, hopes or asking-questions question.
- The faithful port is as it was: three answers that aren't Yes give "Try someone else", and its amber card reads "Worth a second thought" with "I'm still confident — ask [name]".

## The coach's link (ticket 13c)

- Saving Sam (ticket 51b) leads straight to "You've chosen Sam", saying the next step is to ask them properly, with the link shown once beneath, "Copy", "Waiting for Sam to answer. The link works until …", then the row "Make a new link", "Choose someone else", "Remove" and, beneath it, "Lost the link? Make a new one; the old one stops working." (no "Revoke link"), without reloading the page; the link box has focus. "Copy" says "Copied". A reload shows no link, only the status. After "Choose someone else" and saving, the button reads "Get a link for Sam", which shows a new link the same way.
- With Before we begin complete (and later, Section 1 too), saving a coach and "Make a new link" still work.
- Enter in the link box does nothing: the link stays the same and still works (with and without JavaScript).
- Without JavaScript: saving Sam, "Get a link for Sam" and "Make a new link" each come back to the coach page at the checklist, the link shown once after issuing.
- In a private window, the link shows "participant has asked you to be their coach" (the participant's display name), the two authored paragraphs, "What you'd be agreeing to" and the six promises, each with its note in smaller type and a box to its left; the box or its words tick it. The line on what is kept sits above "Accept →" and "I can't commit to all of this".
- "Accept →" with a box unticked says "Tick all six to accept…" with the boxes as they were. All six ticked: "Thank you — participant will be told" and the authored line; a reload says "You're participant's coach" in its place (ticket 25a), and never shows the boxes again.
- "I can't commit to all of this" (any boxes ticked): "That's a good answer" and the two authored paragraphs.
- Back on the coach page after an accept: "Sam is your coach" in the gold card, with "Sam has accepted." After a decline, the card turns amber: "Sam isn't able to be your coach", choosing someone else or carrying on without a coach, "Choose someone else" as the primary button. Neither says which boxes were ticked.
- Saving another coach, or "Remove", then opening Sam's old link: "This link does not work". So too a revoked link, and Sam's link at `/observe/…` in place of `/coaching/…`.
- Keyboard only: Tab reaches each box, then Accept, then decline; Space ticks a box.
- Phone width: the promises wrap beside their boxes; the buttons fill the card's width.

### Fix-4: A coach can withdraw their acceptance on their link (migrate first; no need to rebuild the frontend or load the pathway again)

- In a private window, after Sam accepts: "Withdraw my data" is a link at the foot of the page, after "What happens next" (or after the shared results, once the participant shares them), a small grey line since ticket 109. After a decline there is none (fix-11).
- It opens "Withdraw your data", saying "Withdrawing deletes your acceptance and the name participant gave us for you, and your link will stop working. participant is told only that their coach has withdrawn, so they can ask someone else. This can't be undone." and a "Withdraw my data" button; nothing is deleted yet, and going back leaves Sam's link as it was (fix-11).
- The button shows "Your data has been withdrawn" and "We've deleted your acceptance and the name participant gave us for you, and your link no longer works. participant is told only that their coach has withdrawn." Reloading Sam's link, or opening its withdrawal page again: "This link does not work". In the Django admin or shell, the participant has no coach `Contact` and no coach `Invitation`; their `Response` has `coach_withdrew` ticked (fix-11).
- Back on the participant's coach page: the card is amber, "Your coach has withdrawn", then "Your coach has withdrawn their agreement, so they're no longer your coach, and their link has stopped working." and "You can choose someone else, or carry on without a coach.", with "Choose someone else" as the only button in the row; Sam's name appears nowhere on the page (fix-11).
- Kept until a coach is chosen (fix-11, replacing fix-9's "told once"): reload the coach page and the hub several times: the coach page says the same each time, and the hub's Walk with a coach card's tag stays "Withdrawn", with "Choose your coach", and no line about Section 4 (ticket 95). With nothing else open, the next step says "Your coach has withdrawn" and "They've withdrawn their agreement, so they're no longer your coach. Choose someone else to walk with you. Section 4 opens once your new coach accepts." Other pages' sidebars show "Withdrawn" too. Press "Choose someone else": the checklist's start; leave without saving, and the coach page still says the coach has withdrawn. Choose Jo and save: "You've chosen Jo", the tag "Link issued"; press "Remove": the checklist's start, the tag "Not started", nothing said of a withdrawal.
- With Section 4 already open when Sam withdraws, it stays open on the hub, in the sidebar and at its address, and after another coach is chosen. On the comparison, the coach card says nothing of Sam.
- Phone width: the withdrawal page's button fills the card's width, and its text wraps within it; the coach page's amber card and its two buttons wrap within it.

### 18 Dec: the way on after choosing a coach, and the coach's way to the homepage (tickets 133 and 134; rebuild the frontend first; wide screen and about 375px)

- Walk with a coach, with a coach just saved: under the button row and "Lost the link? …", the card says "Once you've sent [name] the link, that's all for now. [name]'s answer will show here and on the hub, and you can carry on from there while you wait.", then a green "Back to the hub →" on a line of its own, which leads to the hub. The button row is still "Make a new link", "Choose someone else" and "Remove" alone. It shows whether or not "Copy" was pressed, and with JavaScript off.
- Once the coach accepts or declines, the sentence and its button are gone; the page's top "← Back to the hub" is as it was.
- The coach's link, in a private window: under the opening paragraph and above "What you'd be agreeing to", a quiet underlined "Find out more about Whatever You Do (opens in a new tab)". It opens the homepage in a new tab and the coach's page stays open. After "Accept →" it sits under the page's message, just above "Withdraw my data"; after declining, under "That's a good answer".

## The coach sees the results and comparison (ticket 27)

- After accepting, the coach's link shows "What happens next" in a pale box within the gold card, "Sam finishes the strengths evaluation and sends it to you. You'll get the results, how others rate the same strengths, and a short guide to that conversation — what it's for, what to ask, what to watch for. They'll appear on this page, so keep the link." It promises no email.
- On the comparison, with Sam chosen but not yet accepted: "Once Sam accepts being your coach…" with "Your coach page →", in a card at the top, just under the page's heading ("How others see you" in *Whatever You Do* since sprint-3d-r1-fix-1, "How others experience you" in the faithful port), and no box. Once Sam has accepted, in that card at the top: "Give my coach access to my results and this comparison", unticked, and beneath it, lined up under the label's words, "Sam will see your results and the comparison below, which may update if more people answer.", the same however many have answered; no Save button. The tick looks like the coach details' "I've spoken to this person…" tick: same size, normal weight, a gap between box and words, the box level with the first line. Opening the comparison by its typed address, without pressing "Compare with how others see you →" first, shows no box and no empty panel. After Sam declines, the comparison says nothing of Sam. Once Sam's accepted link expires (in the Django shell, set that `Invitation`'s `expires_at` to the past), the comparison says the link has expired.
- Ticking saves at once: "Saved" at the card's foot, as autosaved answers show it, and the line becomes "Sam can see your results and the comparison below, which may update if more people answer. Untick to stop sharing." without a reload. Unticking saves at once too and turns the line back. With the network off (devtools, Offline), ticking says "Not saved. Check your connection, then try again." Without JavaScript, a "Save" button shows and does the same, coming back to the box. In a private window Sam's link now shows, below the gold card and in place of "What happens next", "participant's results", a line saying the participant is happy for them to see this, the results as the participant sees them (item scores included), then "How others experience participant" and the comparison, whose own sentences say "participant" where the participant's say "you", and whose single-person icon VoiceOver reads as "participant: Leading" where the participant hears "You: Leading" (the pathway's authored headings, gaps and questions still say "you"). Below the minimum: "Not enough answers yet" with the count, and no "Invite people who know you →".
- The coach's page has no form, button or link that changes anything of the participant's; its only one, "Withdraw my data", deletes what is kept of the coach (fix-4, fix-11).
- Unticking and saving, then reloading Sam's link: "What happens next" again, and no results.
- Phone width: the shared results and comparison on Sam's link fit as on the participant's own pages.
- As an observer, in a private window: the privacy notice says the participant may also show what they see to a trusted third party (load the pathway again first).

### Ticket 118: The coach's view names the participant

Load *Whatever You Do* again, then use a participant started after that (Ada below), with three people answered, the comparison looked at, a coach accepted and "Give my coach access…" ticked; the coach's link in a private window, wide screen and about 375px. Changes the third bullet above: the pathway's headings, gaps and questions no longer say "you" on the coach's link.

- Under "Ada's results": "Ada is happy for you to see this: the results and comparison Ada sees. It goes from here if Ada stops sharing it."
- The results: "✨ Ada’s Contribution Profile", "The kind of difference Ada tends to make among the people around them. Based on Ephesians 4:11–13.", "⚡ Ada’s Professional Energy Profile (PEP)", "Which types of work energise Ada most, and which drain them?", and the disclaimer's "designed to give Ada a useful starting point". "Show item scores" lists the cards as Ada's observers read them ("…improving it as they go"), not "you".
- The comparison, under "How others see Ada": "🔍 Biggest Gaps" (unchanged), "Where Ada’s self-perception differs most from how others experience them.…", each gap's badge "ADA RATES HIGHER" or "OTHERS RATE HIGHER" with its description about Ada, then "💬 Questions to explore with Ada", "These are for Ada’s honest reflection, and for your conversations with them." and the four questions about Ada ("Where others rate Ada higher than they rate themselves…").
- Nowhere on the coach's link: "Your", "You rate higher", "Questions to sit with", or a "{name}" left unfilled.
- Ada's own results and comparison are unchanged: "✨ Your Contribution Profile", "You rate higher", "💬 Questions to sit with".
- A participant started before the pathway was loaded again: their coach's link still reads as before, "you".
- Phone width: the coach's link fits, with no sideways scroll; the longer badges wrap rather than overflow.

## The coach's guide (ticket 25a; load the pathway again first)

- The comparison, reached by "Compare with how others see you →", with Sam chosen: in the coach card at the top, beneath the "Once Sam accepts…" line, or once Sam has accepted beneath the tick and its line, a pale green panel, closed, "🧭 Session 1 – Their gifts – coach guidance" with "Tap to see what your coach is asked to do." beneath and a ▾ on the right. Clicking it, or Enter or Space on it, opens it (▴): "PURPOSE" and "SUGGESTED LENGTH" in small green capitals, each over its line; "QUESTIONS TO ASK", four bullets; "WHAT TO LOOK OUT FOR", two; then a white box with a red left edge, "AVOID" in red over its sentence. No "Sent with this" and no placeholder note. Clicking again closes it. Without JavaScript it opens and closes the same. Ticking and unticking the consent leaves the panel as it was.
- With no coach chosen, the comparison has no coach card and no guide. Section 1 itself shows no guide.
- Sam's link, in a private window, before answering and after declining: no guide. Accepting lands on "Thank you — participant will be told"; a reload, or opening the link again later, says "You're participant's coach" in its place, with the same authored line beneath. No guide yet. Once the participant ticks "Give my coach access…", a reload shows the guide below the gold card, already open, with its title as a heading and no ▾, then "participant's results"; once they untick, both go.
- Phone width: the panel's title and subtitle wrap beside the 🧭, the ▾ stays at the right, and the bullets wrap within the panel, on the comparison and on Sam's link.
- The faithful port's comparison has no guide.

## The gate and "Mark complete"

- The button fills the width of the page, in every section, apart from "← Previous page" beside it on a page after the first. Onboarding's reads "Continue →"; in *Whatever You Do*, Sections 1–5 read "I've finished Section 1" and so on (ticket 87); every other section's reads "Mark complete".
- Completing onboarding opens Section 1, not the hub. Completing the last open section returns to the hub.

- In the faithful port, every requirement is listed below the button, a met one ticked (✓) and quieter, an unmet one with a dot (in *Whatever You Do*, only a refused press lists anything, and only what is unmet: ticket 83). As you type, an item changes between the two in place: scrolled to the very bottom of the page, nothing moves.
- Screen reader: a met item is read as "Done: …", and the tick and dot are not read.
- A refused completion shows below the button: in the faithful port with "This section was not marked complete…" under the list; in *Whatever You Do* the list of what is missing alone (fix-2).

## Pages within a section (onboarding)

- Onboarding plays as two pages: in Whatever You Do, the wizard's (the reason; the five ratings), and in the faithful port, the reason and four ratings, then "Who knows you best?". In the faithful port each page is headed by the section's title, with "Page 1 of 2" quietly beneath it. A section of one page, such as Section 1, says nothing of pages.
- Every page but the last ends in "Continue →" (the full width on the first page). In the faithful port it is disabled until that page's own requirements are met, which are listed beneath it as the gate's are; in Whatever You Do it is never disabled, and nothing is listed until a press is refused (ticket 83). The last page ends in onboarding's own "Continue →", which completes it.
- "Continue →" goes to the next page, at its top. Pressing it on a page with a requirement unmet (in the faithful port, re-enable the button in DevTools) comes back with what is missing beneath it, and in the faithful port "This page is not finished yet." under that.
- "← Previous page", a secondary button, sits on the left of the way on, level with it, as "Back" sits beside "Continue →" in the coach checklist; the way on takes the rest of the row, and the checklist sits beneath both. It is on every page but the first and goes to the page before, with its answers as left, landing at that page's "Continue →" rather than its top. The first page has none. On a page whose way on is not offered yet (behind an unconfirmed reading), it sits on its own.
- On the coach page, each checklist screen ("Continue →" to "About Sam", then on to the outcome, "Back", "Choose someone else"): if the top of the checklist had scrolled out of view, the new screen opens at its heading, not part way down; if it was in view, nothing moves. Keyboard focus is on the new screen's heading, so Tab goes on from there. The same screen sent back stays put, focus included: "Continue →" on "About Sam" with an answer missing shows its refusal beside the button, still in view; so do "Get a link for Sam", "Make a new link" and "Revoke link".
- In the faithful port, going back and clearing the reason, then going forward again: the last page's checklist also lists "Choose what's bringing you to the course…" unticked, and completing is refused with it.
- Typing `/sections/onboarding/pages/2/` before reaching it lands on the page reached. The hub's "Carry on" and onboarding's entry lead to the page reached, not the first. Once onboarding is complete, its hub entry and its sidebar entry open it at page 1, and "← Back to the hub" at the top of every page goes to the hub.
- Refreshing any page keeps you on it. (A refused "Continue →" is the exception, as a refused completion is: the browser offers to send the form again. In *Whatever You Do* with JavaScript a refusal reloads nothing, so there is nothing to send again: fix-2.)
- Without JavaScript: "Continue →" and "← Previous page" both work, and the coach checklist's buttons come back to the coach page, not the first.
- Keyboard only: after the page's fields, Tab reaches "← Previous page", then "Continue →".
- Screen reader: each page's heading is read on arrival, then "Page 2 of 3"; "← Previous page" is read as a link. A new coach checklist screen reads its heading.
- Phone width: "← Previous page" and "Continue →" share a row at 375px; at 320px "Continue →" drops to its own line beneath, still full width.

### Fix-2: A refused press comes back where it was pressed (no need to rebuild the frontend or load the pathway again)

- In *Whatever You Do*, with JavaScript, scroll to the foot of a wizard page and press "Continue →" with something missing (page 1 with no reason, page 2 with a rating unanswered): what is missing shows beneath the button, the page neither reloads nor moves, and no "This page is not finished yet." under it. The focus stays on the button, so Enter presses it again; a screen reader announces the list. The same for "I've finished Section 1" pressed before the sort is in, and for "I've finished Section 1" on the results page wherever its gate refuses it.
- Answering what was missing and pressing again goes on as before: the next page at its top, or the hub.
- Without JavaScript: the same presses come back with the page opened at the button and the list beneath it, not at the top. The page an accepted press then leads to opens at its top.
- The faithful port is unchanged but for where the page opens: a refused press (re-enable the button in DevTools) reloads the page, opened at the button since sprint-3d-r1-fix-6, with "This page is not finished yet." or "This section was not marked complete…" under the list.
- At about 375px: the list wraps within the page beneath the button.

### Ticket 82: Where pages land

- In *Whatever You Do*, open Walk with a coach from the hub card's title, the sidebar's "Walk with a coach" link below its entries ("Your coach" until ticket 109) and, once Sam is saved, "See your coach" (ticket 95): the page opens at its top, with "← Back to the hub" and the title in view, not scrolled down to the card. Saving Sam without JavaScript comes back to the top too.
- Scroll down the intro, press "Continue →", then "Back", "Continue →" through to the outcome: each new screen shows from the top of the page, title included. The same screen sent back (a refusal) stays where it is. At phone width too.
- In the faithful port, where the coach checklist is part way down onboarding's page, it still opens at the checklist, as above.

## Fixed ratings (after completing onboarding, or the letter: Section 6 in *Whatever You Do*, 5 in the faithful port)

- The chosen point keeps its colour; the other points don't react to hover, and nothing looks clickable.
- "Fixed when you completed this section." shows under each fixed rating, and there is no Save button, with or without JavaScript.
- Keyboard only: Tab moves past the fixed ratings rather than into them.
- Screen reader: a fixed rating is read as its prompt with the chosen point, and announced as unavailable (dimmed).
- A page left open from before completing, in another tab: choosing a new point says "Not saved. This answer was fixed when you completed this section."

## Time estimates (the hub, each section, the letter's two activities)

- On the hub, each entry's estimate is quieter than its title: at the right-hand end of the title's line on a wide screen, lined up down the page, and on a line of its own under the title at phone width. A locked entry's note sits beneath.
- Once something in a section is answered (the sort submitted, one onboarding rating), its estimate has gone from its hub entry and its page.
- A section page shows no estimate under its heading (fix-16), the letter and Sections 3–5 included; the hub's entries keep theirs. No activity shows a "This part: …" of its own (fix-11).
- Phone width: a long title wraps, and its estimate stays on the line beneath it.

## A link to another section (Section 1's Strengths evaluation card)

- The card reads as a way somewhere else: the Strengths evaluation's title, the text, the "Open the strengths evaluation →" button, and no status pill after it.
- In the faithful port, before the sort is in, nothing follows the card: no reflection and no "Mark complete". After the sort, coming back to Section 1 shows the reflection. In *Whatever You Do* the card is the end of Section 1, before its "I've finished Section 1" (there only once the sort is in, ticket 106), and the reflection is Section 2's (ticket 87).
- Keyboard only: Tab reaches the button, its focus is visible, and Enter opens the Strengths evaluation.
- Screen reader: Tab to the button. It is a link styled as a button, since it goes to another page, so VoiceOver reads "Open the strengths evaluation, right arrow, link" and tells you how to follow it. Control-Option-Right arrow then reads the status.
- Phone width: the card's text and button wrap, and no status pill appears (ticket 89).
- Once the sort is in (since the hand check of 18 Nov, and every tie-break pair answered or skipped: until then the card keeps "Open the strengths evaluation →", leading to the next pair), back on Section 1 the card reads "You've completed the strengths evaluation. You can review your results any time." in place of "Sort your strengths into buckets…", and the button reads "View my results →". Clicking it opens your results page (or, with tie-break pairs still to answer, the next pair), never the assessment's start page. The card is marked green (a pale green fill and a deep green edge) and shows no pill. Same in both pathways.
- Phone width: the finished sentence and the "View my results →" button wrap within the card.

## How others see you (ticket 67a; Section 2's card, above its reflection since ticket 87; after `migrate`, rebuild the frontend and load the pathway again, with a participant started after that)

Changed by ticket 106 (above, under the hub's layout): Section 2 also waits for three of the people invited to answer, so below three the card is seen only once a withdrawal leaves fewer after it has opened; and with three, its line is the warning in place of "Ready to view", and its press opens the comparison at once, with no "Before you look".

- Section 2 opens only once Section 1 is finished, which needs the sort. There, the card sits above the reflection, drawn as the Strengths evaluation card is: its title, the "Compare with how others see you →" button, then its status as a plain line of small grey text, not a pill.
- With fewer than three observers answered, the chip says how many of three have answered, "2 of 3 answered" with two in (ticket 81). The card's "Compare with how others see you →" is greyed and opens nothing (fix-8); the hub's row and the sidebar's entry open the comparison's waiting page instead (fix-16, below), and back on Section 2 the chip still says "2 of 3 answered".
- With three answered, the chip reads "Ready to view". Pressing the button opens "Before you look", exactly as from the results page; "← Back to the hub" leads to the hub and changes nothing, and back on Section 2 the chip still reads "Ready to view". Confirming opens the comparison, and back on Section 2 the chip reads "Viewed".
- Typing the comparison's address (`/results/strengths-sort/comparison/`) before pressing anything shows it, but the chip stays "Ready to view".
- An observer withdraws after "Viewed", leaving two: the chip still reads "Viewed".
- With JavaScript turned off, the button still opens "Before you look" and confirming still opens the comparison.
- Keyboard only: Tab reaches the button, its focus is visible, and Enter presses it. Screen reader: VoiceOver reads it as a button, then the status after it.
- Phone width: the title and button wrap within the card, and the chip stays a small pill the width of its words.
- On the faithful port (load `pathways/whatever-you-do-faithful-port.json`): there is no such card.

### 18 Dec: sections go by name away from the hub (ticket 136; load the pathway again first)

In every check in this document, read "I've finished Section N" as "I've finished this section", and "Download Workbook N (PDF)" as "Download Workbook N: [its section's title] (PDF)".

- Each of Sections 1 to 6: the finish button, or Section 1's link on from its results, reads "I've finished this section".
- Sections 2 to 5: the workbook's button reads "Download Workbook 1: Your gifts, seen together (PDF) (opens in a new tab)", "Download Workbook 2: The shape of your life…", "Download Workbook 3: Putting your calling into words…" and "Download Workbook 4: Growth plan…". No page shows a workbook's number beside a different section number.
- Section 4, above its finish button: "When you've finished Workbook 3, come back here to say so, and Growth plan opens." Section 5: "…Workbook 4, come back here to say so, and A letter to your future self opens."
- The welcome at the end of Before we begin: "You're all set. How you've been designed starts with the strengths evaluation, which takes about 7 minutes."
- The hub and "Your pathway" still number the sections 01 to 06, and their lock notes and waiting lines still say "Section N".

## Sections 3–5 on paper (after Section 1, with a coach's link and three people's links made)

- The hub lists Section 1, the Strengths evaluation within it, "Your gifts, seen together", "The shape of your life", "Putting your calling into words", "Growth plan" and the letter, and no "The Workbook".
- Section 1 completes with the sort in, without visiting the comparison and with nobody invited; its checklist lists only the strengths evaluation (ticket 87).
- With Section 1 complete and nobody invited, Section 3's entry says "Opens once you've sent a coach their link in *Walk with a coach* and added at least 3 people in *Five trusted voices*."; once the coach is saved, "Opens once you've added at least 3 people in *Five trusted voices*."; once three people are added, it opens (the wording of ticket 79). Section 3 does not wait on Section 2.
- Walk with a coach's and Five trusted voices' pages have no "Mark complete" and no "Mark as not complete". Neither lists what it waits on, since nothing on them is a press that could be refused (ticket 83). The header's count does not change as each completes, since it counts only the six numbered sections (ticket 87).
- After revoking one person's link, Five trusted voices stays complete, its tag saying "1 more needed" (ticket 81), and Section 3 stays open. Phone width: Section 3's lock note, opened from its "Locked" (ticket 97), wraps within the screen.
- While Section 3 is the next step, the hub's next step shows its title and "About 30–40 minutes". Section 4's entry says "Opens once you've completed Sections 2 and 3, and your coach has accepted." while the coach has not accepted and Section 2 is unfinished, and Section 5's "Opens once you've completed Section 4.".
- In each of Sections 3, 4 and 5, "Download Workbook 2 (PDF)" (3, 4) opens that section's workbook in a new tab, in the browser's own viewer, not a blank page or a download of an HTML error, and saving it keeps the name `whatever-you-do-workbook-2.pdf` (3, 4). Its text reads plainly, with no mention of a draft.
- Section 2, before the comparison is seen: under "How others see you", the workbook's text with the waiting note above it and "Download Workbook 1 (PDF)" greyed below it (29 Oct), which pressing does nothing and has no "(opens in a new tab)"; "I've finished Section 2" is refused with the same note. Once the comparison is seen: the comparison ends on "On to your workbook →", which lands on the workbook, "Download Workbook 1 (PDF)" opens it in a new tab, and "I've finished Section 2" leads to the hub.
- "I've finished Section 3" leads to the hub with Section 4 open as the next step once Section 2 is finished and the coach has accepted; the same for 4 and then 5, after which the letter, Section 6, opens.
- Keyboard only: Tab reaches the button and Enter opens the PDF; Tab then reaches "I've finished Section 3".
- Phone width: the button wraps rather than running off the screen, and the PDF opens in the phone's viewer.

### Ticket 84: The workbook PDFs open in a new tab

- In each of Sections 3, 4 and 5, the button reads "Download Section 3 (PDF) (opens in a new tab)" (4, 5). Clicking it opens the PDF in a new tab and the app's tab stays on the section, not replaced by the PDF. Closing the PDF tab returns to the section as it was.
- With a screen reader (or reading the page's text), the link is announced with "opens in a new tab" as part of its name.
- Phone width: the longer button wraps rather than running off the screen. No participant restart is needed; the wording is in the engine's template.

## Scripture and the credits page (Section 1's reading, the homepage, `/credits/`)

- Section 1's passages show their references with no "(ESV)"; the homepage footer reads "Colossians 3:23 (NIV)".
- In the faithful port, scrolled down to "I've read these passages…" and pressing it: the page comes back with "I have read these ✓" near the top of the window and what it opened beneath, not at the reading's heading above the passages.
- "Credits" sits at the foot of every page, the homepage's among its footer links, and leads to the credits page, signed in or not. It shows the ESV notice beginning "Unless otherwise indicated", then the NIV notice "marked NIV", each under its translation's name and word for word, with "®", "©" and "&" intact. Signed in, "← Back to the hub" is at its top; signed out, it is not.
- Whenever a passage is added or changed, compare its text with the publisher's word for word (for example the ESVUK or NIVUK on Bible Gateway): any cut is marked "…" or by its reference ("7a").
- Phone width: the notices wrap, and the footer link stays clear of the page's last block.

### sprint-3d-r1-fix-5: Photo credits linked, two photographers corrected, and a Creative Commons photo on the ratings step (rebuild the frontend first and load the pathway again; sign up as someone new for the wizard; wide screen and about 375px)

- `/credits/`, under "Photographs": "Photograph of grass, by Oliver Pacas on Unsplash, Unsplash License.", once. "Oliver Pacas" opens his Unsplash profile, "Unsplash" the photo's own page (a hand reaching through tall grass at sunset) and "Unsplash License" Unsplash's licence page.
- Under "Video and photographs on the site", first: "Video of a woman running through a field of wheat, by Marian Croitoru on Pexels, Pexels License.", her name opening her Pexels profile, "Pexels" the video's page and "Pexels License" Pexels' licence page. Then one line for each photo in the same shape, its photographer, "Unsplash" or "Pexels" and its licence each a link. Open a few: each "Unsplash" or "Pexels" shows the very photo the site shows (the farmer's is on Pexels).
- No line credits a woman in a sunhat: the homepage story's background is the video's own poster since 17 Nov, credited by the video's line. On the homepage, the Impact card's background (behind the testimonial) is a still of the video's wheat field, darkened as before.
- "Photograph of a woman in a summer dress looking out over a field of wheat, by Hannah Skelly on Unsplash, Unsplash License.": the orange dress in the wheat, behind the hub's next step while Section 2 is next. No line names Klara Kulikova, and none describes a woman in a floral dress: that photo is shown nowhere now.
- "Photograph of a violinist and a bass guitarist playing in a field of wheat: “A rock band in Iran - Mortaz Band - Canon Photography- Mostafa Meraji 07” by Mostafameraji on Wikimedia Commons, CC BY-SA 4.0.": the title and "Wikimedia Commons" open the photo's page on Commons, "Mostafameraji" his Commons user page and "CC BY-SA 4.0" the licence's deed.
- Load the faithful port, or turn *Whatever You Do*'s `show_courtesy_credits` off and load it again: `/credits/` still lists the violinist and bass guitarist line, under "Video and photographs on the site", and no other photo or the video.
- Someone new, through the wizard: the ratings page, "Where are you coming from?", shows the violinist and the bass guitarist in the wheat, filling the panel with no bare strip, the verse readable on it. At about 375px the photo is a strip above the form, its crop about the players' faces since 1 Dec (the middle of the photo before, which cut them off). The other pages' photos are unchanged: the figure facing the sun, the grass, and the notebook on the welcome.

## The privacy page (`/privacy/`)

### Ticket 100: A privacy page (rebuild the frontend first; wide screen and about 375px; no pathway reload or new participant needed)

- "Privacy" sits beside "Credits" at the foot of every page, and among the homepage's footer links, and opens the privacy page, signed in or not. On the entry page, the consent tick's "privacy notice" opens it too.
- Signed out: plain cream, no header. Signed in: framed with the header and "← Back to the hub" at its top, as the credits page is.
- "Privacy notice", then the "Draft wording" box, then its parts in order: Who we are, If you take the journey (What is kept, Who sees it), If someone asks you to rate them, If someone asks you to be their coach, If you leave your email address on the homepage, What we send by email, Who else handles it, How long it is kept, How to withdraw, How to complain.
- Four placeholders, each beginning "To be confirmed" in square brackets on a pale amber ground with a dashed outline: the controller, the ICO registration number, the hosting company and email service, and how long things are kept.
- Read it against the app: each sentence should still be true. A change to what is kept or who sees it changes this page too.
- The ICO link opens ico.org.uk's complaint page.
- At about 375px, it reads in order, the lists indented, nothing cut off or scrolling sideways.

### 18 Dec: data is removed twelve months after finishing (ticket 145; `migrate` first; a finished participant at an address you can read)

- "Your consent": a part "How long we keep it." saying 12 months after finishing, the email a month before, and, for someone who has finished, "You finished on [day], so yours is due to be deleted on [a year later]." with "Keep my data". Press it: "You chose on [today] to keep yours…" and "Stop keeping my data".
- To see the notice: set the response's completion dates 11 months and a day back in `manage.py shell`, then `python manage.py remove_old_data`: "Sent 1 removal notice; removed 0." The email's subject is "Your Whatever You Do account will be removed on [day]", and it says what goes, how to keep it, with a sign-in link to "Your consent". Run it again: "Sent 0 removal notices; removed 0."
- To see the removal: set the completion dates 13 months back and the account's `removal_notice_sent_at` 31 days back, then run it: "…removed 1." The account, its response and its people are gone from the admin.
- With "Keep my data" chosen, neither the notice nor the removal happens. A participant at an example address is never told and never removed. A participant part-way is left alone.
- `/privacy/`, "How long it is kept": the rule, the letter's exception, and one placeholder for what is still undecided.

### 18 Dec: the waitlist opens unticked, and the sign-up tick covers emails (ticket 139; rebuild the frontend first)

- In every earlier check of "Join the waitlist" and "Contact us": the form opens with nothing ticked. The focus is on that link's own box ("Put my church on the waitlist" or "Get in touch with me"), shown by its focus ring, and Space ticks it. "What best describes you?" shows only once the waitlist's box is ticked. The same from the thanks, and with JavaScript blocked.
- With the form already filled in part, press "Join the waitlist" again: what was typed and ticked is as it was, and the focus is on the waitlist's box.
- "About you": the tick reads "I agree to Whatever You Do storing my answers, including personal things I choose to share, such as my faith or my health, and emailing me about my account and my journey, as set out in the privacy notice."
- "Your consent": a new part, "What we email you", above "Who sees what".
- `/privacy/`, "Why we are allowed to use it": emails rest on consent "given when you agree at sign-up", and "Stay in touch" says "nothing is ticked for you."

### 18 Dec: what is kept from Google, and the bases as answered (ticket 139; `migrate` first)

- Sign up with Google, with a Google account that has a name and a picture: "About you" offers the Google first name, which can be changed. In the admin, the account's social account holds only `sub`, `email` and `email_verified`. Sign out and in again with Google: still only those.
- `/privacy/`, "If you take the journey": Google "tells us who you are there, your email address and your name", the first name is used once, and the picture and Google's copy of the name are not kept.
- `/privacy/`, "Why we are allowed to use it": the account's point now includes being 18 or over and the record of what was agreed; a point on emails says they are sent by consent, on asking; what a rater sends rests on their consent "and yours: by inviting someone to rate you…"; "Stay in touch" says nothing is ticked for you unless you pressed a link that says what it is for.

### 18 Dec: the privacy page's legal bases, suppliers and rights (ticket 139)

- `/privacy/` has three new parts, in this order after "What we send by email": "Why we are allowed to use it", a list of nine uses each with what allows it, the unconfirmed ones marked "to be confirmed with our adviser" as the page's other placeholders are; "Who else handles it", naming Hetzner and Mailjet, a placeholder for the mailing tool, Google apart from them, and "Outside the UK"; and, after "How to withdraw", "Your rights", a list of five with how to use them.
- The first of the nine says "This notice and the text you agree to are version 4."
- The page still opens with "Draft wording", and the controller, the registration number and how long things are kept are still marked "To be confirmed".

## The sort

- The cards come in a different order on each visit. The counter reads "1/36" and counts up.
- A thin gold progress bar runs across the top of the sort, empty at the start. It grows a step with each card, only ever goes back on an undo, is at 80% on "All 36 sorted!" and stays there on fine-tuning. Without JavaScript it is not shown. VoiceOver passes over it.
- Each bucket button places the card, the card flies (left for the weaker buckets, right for the stronger, down for the middle one), and the bucket's count goes up.
- Undo goes back one card at a time, all the way to the first, and is disabled when there is nothing to undo. Undoing the last card by keyboard moves focus to the "Sort your strengths" heading rather than losing it. It also works on the "All 36 sorted!" screen.
- Continuing is offered only once all 36 are sorted.
- The step labels read "Step 1 of 2 — Sort" and "Step 2 of 2 — Fine-tune".
- Fine-tuning groups the items under their buckets, strongest first, leaves out any empty bucket, and starts each slider at its bucket's seed (85, 65, 45, 25, 10 in Whatever You Do).
- Submitting without touching a slider still gives a complete result.
- "See my results" goes to the results page, and cannot be pressed twice while it is sending.
- After a sort is in, the section shows a link to the results instead of the sort. Submitting a second sort from another tab that still shows the sort says "Your results are already in…", not a connection error.
- Without JavaScript, the sort's place says it needs JavaScript.
- Keyboard only: the whole sort and fine-tune can be done. Focus stays on the bucket button just pressed, and moves to the new heading when the screen changes.
- Screen reader: each new card is announced ("Card 2 of 36: …"), and each slider is read with its item's text.
- Reduced motion: cards change without flying.
- Phone width: the bucket buttons stack, and a flying card never makes the page scroll sideways.

### Ticket 108: The strengths evaluation's sort, tie-break and names

Rebuild the frontend and load *Whatever You Do* again, then use a participant started after that, and people they invite (each in a private window); wide screen and about 375px.

- Halfway, after round 1's 36 cards, for the participant and for an observer alike: "Halfway", "Round 1 done" and its paragraph, then "Start round 2" and "Undo last card", with no "How you used the buckets" box and no bars.
- The end, for both: the observer's "All 72 sorted!" has the ✅, "Send my evaluation →" and "↩ Undo last", with no list of buckets and their counts; the participant's goes to the quick check where any pair was placed four or more buckets apart, and otherwise to "All 72 sorted!" with "See my results →", with no counts either.
- The faithful port (load it again): its "All 36 sorted!" still lists each bucket's count above "Continue to fine-tuning →", as before.
- An observer's "Haven't seen this": below the seven buckets and "← Less like …" / "More like … →", a wide, dashed, grey button, **"Haven’t seen this"**, with no dot, centred, and, on a computer, "0" in its corner and the tip **"Tip: press 1–7, or 0 for “Haven’t seen this”"**. Pressing it, or 0, sends the card down and deals the next; "↩ Undo last" brings it back. At phone width it sits under the stacked buckets, as wide as they are, and nothing scrolls sideways. The participant's sort has no such button, its tip is "Tip: press 1–7", and 0 does nothing.
- An observer who sends with some cards in "Haven't seen this" is thanked as any other and counts: with two more people answered, the participant's "How others see you" shows the comparison. One who put every card there is thanked too but counts toward nothing (sprint-3d-r1-fix-1, below under The comparison). Changed by ticket 120: they are asked before sending, and have declined ("Ticket 120", under The observer's evaluation).
- The tie-break (`seed_tie_break --profile tied-apest --answers skip`, or a fresh participant sorted level): under the two statements, **"Neither is more true of me"** and **"Both are right"** side by side, both quiet and underlined; at phone width they stay side by side or wrap, centred, one under the other. Answering "Both are right" to both pairs gives the results' box **"Left as sorted"**: "You didn’t pick one over the other in any “Which is more true of you?” pair here, so Helper and Persuader stay as your sort placed them.", the same as "Neither is more true of me" on both. A participant started before the pathway was loaded again has no "Both are right".
- Colour, in greyscale (Chrome's developer tools, Rendering, "Emulate vision deficiencies", Achromatopsia): the quick check's chosen dot has a pale centre ringed in dark, whichever of the seven it is; each bucket button reads by its name, and each result by its standing's word.
- Names: the gifts read Pioneer, Awakener, Persuader, Nurturer, Explainer and Helper on the results, in the tie-break's box, on the comparison and a coach's link, as "The gifts' everyday names" checks below; nothing else names them.

## Results

- Each construct reads as variant F (`prototype/result-bars`, `?variant=F`) did, without its ratio: its name and persona on the left, its standing on the right in its colour ("Leading", "Strong", "Present" or "Less used"), and beneath, a line across the full width with a dashed tick at an even share and the construct's dot, joined to the tick by a short line in the same colour. No percent anywhere on the page. The line has a short solid tick at each end and the dashed tick exactly in the middle, on every row and on the comparison too: the line runs from 0 to twice an even share (about 33% for six constructs), so a dot right of the middle is above an even share. A construct more than twice an even share sits at the right-hand end with a small arrow just past it in its colour, on this page and the comparison (the observers' arrow goes with their dot while the spread is ticked, and each person past the end gets one in its lane). No real sort is likely to reach it, so to see it set a stored share past the end in the dev database: `python manage.py shell -c "from engine.models import Result; r = Result.objects.latest('id'); r.scores['frameworks'][0]['constructs'][0]['percent'] = 40; r.save()"` makes the newest result's strongest Contribution Profile construct 40%. The description, "Show item scores" (values unchanged) and the disclaimer are still there.
- On both frameworks, each dot, its line and its standing share the standing's colour: Leading dark green, Strong green, Present light green, Less used orange, so constructs with the same standing match whatever their order (fix-16).
- Phone width: each row's line still spans the width, the standing stays on one line beside the name, and no dot is cut off at either end.
- A screen reader reads each construct's name, persona and standing, and passes over the drawing.
- The generalist (Whatever You Do, a fresh participant): sorting every card into the same bucket and sending without moving a slider leaves both profiles level, and the results page opens with a hint box under the title, "You’re a generalist" in small capitals above its sentence, before the Contribution Profile. A participant whose sort has clear leaders sees no such box, and neither does their coach's link. At phone width the box fits without the page scrolling sideways.
- The tie-break's pairs (Whatever You Do, a fresh participant): sort so that two Contribution Profile roles come out level and PEP has a clear leader; sending leads to "Which is more true of you?" with a quiet label above it, two statement cards and "Neither is more true of me" beside "Both are right" (ticket 108). Leave after one pair and open the results from the hub: you return to the next pair. After the last you reach your results. At phone width the cards stack full width without sideways scrolling.
- Tied on both, not flat (ticket 59a; load the pathway again first, then a fresh participant): sort so that two Contribution Profile roles and two PEP energies each come out nearly level at the top, with a few cards in "Definitely not me" so something reads "Less used". Sending leads to the pairs, never the generalist box: the quiet label changes between "Your role among people" and "How you work" from one pair to the next. After the last pair the results show no generalist box.
- No results in Section 1 (Whatever You Do; load the pathway again first): before the sort, after it while a tie-break pair is left, and once the results are in, Section 1 shows nothing below the Strengths evaluation's card (the gifts reflection is Section 2's since ticket 87): no results, no generalist or tie-break box, no "Compare with how others see you →". Once they are in, the card's "View my results →" opens them, and "I've finished Section 1" is under them there, with an outline button beside it (ticket 88). Same at phone width.
- The re-weighted results: finish those pairs choosing the second-ranked role each time; the "Your Contribution Profile" card has a "Separated" box saying the top changed, that role now listed first, its dot only a little right of the one it passed, which keeps much the same standing as before (fix-22), and the comparison lists it first too. With a second fresh participant, choose one role in the first round and the other in the second: the box reads "Genuinely balanced" and names no leader. With a third, skip every pair: the box reads "Left as sorted" (ticket 108; it was "Left as sorted") and the roles stay where the sort put them (ticket 59b). A coach given the results sees the same order but no box. At phone width the box sits inside the card without sideways scrolling.
- Both frameworks re-weighted and drawn unrounded (ticket 59b; load the pathway again first, then a fresh participant): sort as for "Tied on both, not flat", then choose one Contribution Profile role in both its rounds and skip both PEP pairs. The "Your Contribution Profile" card has a "Separated" box and the "Your Professional Energy Profile (PEP)" card a "Left as sorted" box, each speaking only of its own profile, and no generalist box. Two roles that would round to the same percent sit a little apart on their lines, never on the same spot: on the results page, on the comparison (the observers' dot and, with the spread ticked, each observer's too) and on a coach's link. On each of those, the one further right is listed above the other, so no shorter line is ever above a longer one. At phone width the boxes sit inside their cards without sideways scrolling.
- The generalist's sentence (Whatever You Do): the hint box says both profiles are flat, every result "Present" or "Strong", and never that the top results are too close to call.
- A generalist after the pairs (fix-2; load the pathway again first, then a fresh participant): sort so that one Contribution Profile role only just reads "Leading" with another just behind it, every other role and every PEP energy "Present" or "Strong". Choose one of the two in the first round and the other in the second. The "Your Contribution Profile" card has a "Genuinely balanced" box, both roles now read "Strong", and the results open with the generalist's box, its sentence saying both profiles are flat "even after your answers to “Which is more true of you?”". Choosing the same role in both rounds instead gives a "Separated" box and no generalist box. A coach given the results sees neither box. At phone width the box fits without sideways scrolling.
- Seeding the sorts for these checks (fix-15; load the pathway again first): rather than sorting by hand, `python manage.py seed_tie_break --profile <profile> --answers <answers>` makes a fresh participant with the sort already sent, and prints the sign-in details, a link that opens the first pair once signed in, which statement to choose (or skip) for each pair, and what the results should then show. Each run makes a new participant. The starting profile and how to answer the pairs are chosen apart (fix-25): `--profile` is `tied-apest`, `tied-pep`, `tied-both`, `just-leading` or `flat`; `--answers` is `leader`, `behind`, `one-each-way`, `skip`, or, with `tied-both` only, `separate-apest-skip-pep` or `separate-pep-skip-apest`. `flat` takes no `--answers` and every other profile needs one. `--profile flat --answers skip`, `--profile tied-apest --answers separate-apest-skip-pep` and `--profile tied-both` alone each stop with an error saying why, and make no participant. Which pair for which check:
  - The generalist, and the generalist's sentence: `--profile flat`.
  - The tie-break's pairs: `--profile tied-apest` (two Contribution Profile roles level, PEP clear) with any answers; `--profile tied-pep` for two PEP energies level and the Contribution Profile clear, where every pair's quiet label reads "How you work".
  - Tied on both, not flat: `--profile tied-both` with any answers.
  - The re-weighted results: `--profile tied-apest --answers behind` for the "Separated" box with the top changed (Persuader now first and Helper second, both still "Leading", where Helper used to drop to "Present"), `--answers leader` for "Separated" with the same top, `--answers one-each-way` for "Genuinely balanced", `--profile tied-both --answers skip` for "Left as sorted" (on both frameworks). With `--profile tied-pep`, the box is under the PEP profile instead, and the Contribution Profile has none.
  - Both frameworks re-weighted: `--profile tied-both --answers separate-apest-skip-pep`; `--answers separate-pep-skip-apest` gives the "Separated" box under the PEP profile and "Left as sorted" under the Contribution Profile.
  - A generalist after the pairs: `--profile just-leading --answers one-each-way`; `--answers leader` instead for the "Separated" box and no generalist box.
- The tie-break boxes name the roles and energies (fix-26; load the pathway again first, then a fresh participant for each, seeded or sorted by hand as above). Each box keeps its heading and its sentence names the constructs as the profile's labels do (Whatever You Do's gifts by their everyday names, Pioneer to Helper):
  - A new leader ("Separated"): "Persuader now sits on top, in place of Helper, after your answers to “Which is more true of you?”." for `seed_tie_break --profile tied-apest --answers behind`; whichever role is chosen, the first name is the one now listed first and the second the one that led after the sort.
  - The same leader ("Separated"): choose the sort's leader in every pair; the box reads "<leader> stays on top, still ahead of <next>, after your answers to “Which is more true of you?”.", the second name the one listed just below it.
  - A circle ("Genuinely balanced"): "Your answers went in a circle — each option beat one and lost to another. That’s a real result rather than an error: <names> sit equally in you.", naming the tied roles in the order listed, "A and B" for two, "A, B and C" for more.
  - Level ("Genuinely balanced"): "<names> came out level after your answers to “Which is more true of you?”. That’s a real result rather than an error: they sit equally in you." (fix-28: reads the same for two or more, e.g. "Persuader and Helper came out level…")
  - Every pair skipped or both right ("Left as sorted", on each framework skipped): "You didn’t pick one over the other in any “Which is more true of you?” pair here, so <names> stay as your sort placed them." (ticket 108), and the same after "Both are right" on every pair
  - With both frameworks re-weighted, each box names only its own profile's constructs. A coach given the results, and the comparison, show no box. At phone width a longer sentence still wraps inside its card without sideways scrolling.

### Ticket 88: Finishing Section 1 from the results page

Rebuild the frontend. No need to load the pathway again: a participant started on ticket 87's version will do.

Changed by ticket 106: Section 1's own page shows its "I've finished Section 1" only once the sort is in; Section 2 is locked until three people have answered, so its card's phrases below three show only after a withdrawal; and with three, its press opens the comparison at once, the warning beside it.

Changed by ticket 119 (below): Section 1 is complete by the time its results show, so the first two bullets no longer hold; "I've finished Section 1" is a link to the hub, there whenever the results are.

- *Whatever You Do*, the sort in and Section 1 not yet finished: below the results, centred, a green "I've finished Section 1" alone (fix-10 took the comparison and invitation buttons off the page; they are Section 2's card's). Pressing "I've finished Section 1" lands on the hub, with Section 1 "Complete". Section 1's own page still has its "I've finished Section 1".
- Back on the results page: no button below the results; the way back is the button at the top (ticket 96).
- Give three people links: the phrase under "Invite people who know you →" on Section 2's card reads "0 of 3 answered", then "2 of 3 answered" once two have answered (their links in private windows). The button opens Five trusted voices.
- With three answered: Section 2's "Compare with how others see you →" is no longer grey and opens "Before you look" as before; "Invite people who know you →" stays, with no phrase.
- With JavaScript turned off, the finish button works the same.
- Phone width: the finish button is centred, with no sideways scroll.

### Ticket 119: Section 1 completes as the evaluation ends

Load *Whatever You Do* again and use participants started after that, one sorting level so the tie-break asks pairs (`seed_tie_break --profile tied-apest --answers skip` seeds one with them answered) and one sorting clearly (no pairs); wide screen and about 375px.

- Before the sort: Section 1's page has nothing below the Strengths evaluation card, and the hub's next step reads "Start with your gifts." / "Start with the strengths evaluation, which takes about 7 minutes."
- With pairs: after the sort, while a pair is left, the hub still shows Section 1 "In progress" and its next step unchanged, and Section 1's page offers nothing to press. After the last pair, answered, skipped or "Both are right", the results show, and below them, centred, a green "I've finished Section 1".
- Without pressing it, open the hub in another tab: Section 1 is "Complete", the count reads "1 of 6 sections complete", and the next step has moved on from the strengths evaluation (to "Walk with a coach" for someone with no coach yet).
- "I've finished Section 1" on the results is a link: hovering shows `/hub/` as its address, and pressing it opens the hub. Going back to the results, it is still there; the way back at the page's top still leads to Section 1.
- Section 1's own page: the Strengths evaluation card, then "I've finished Section 1" as a link to the hub, in the place of the old button; no "You marked this section complete." and no "Mark as not complete".
- Without pairs (a clear sort): "See my results →" lands on the results with "I've finished Section 1" as above, and Section 1 already "Complete" on the hub.
- Retake the strengths evaluation from the results: Section 1 stays "Complete" on the hub while the sort is redone, the next step leading back to the evaluation, and Section 1's page has nothing below the card until the new results are in, as before.
- The faithful port (load it again, a new participant, then load *Whatever You Do* again after): after the sort and its results, Section 1 is still not complete, and its page offers "Mark complete" as before.
- With JavaScript turned off, the same. Phone width: the link is centred, with no sideways scroll.

### Fix-3: The comparison's other buttons below the minimum

Changed by fix-8 (below): Section 2's card and the results page now show both buttons; only the hub's row, the sidebar's entry and the Five trusted voices card follow this. Changed by fix-16 (below): the row and the sidebar's entry now open the comparison's waiting page, not Five trusted voices. Changed by ticket 106: the row is locked with Section 2 until three have answered, so it shows a count below three only after a withdrawal once Section 2 has opened; with three, until the comparison is looked at, the row, the sidebar's entry and the voices card's "How others see you →" open Section 2 at its card rather than pressing on.

Rebuild the frontend. No need to load the pathway again.

- *Whatever You Do*, the sort in and Section 1 finished (before that the row is locked, fix-19), fewer than three answered: the hub's "How others see you" row and the sidebar's entry show the results page's phrase as their status ("Still need answers from 3 people who know you", or "2 of 3 answered" once three have links) and open the comparison's waiting page (fix-16). (Section 2's card: see fix-8.) The Five trusted voices card has "Invite people" alone, with no "How others see you →" beside it.
- With three answered: the row and the sidebar's entry press on to "Before you look", and "How others see you →" is back beside "Invite people". Each reads "Ready to view", then "Viewed" once pressed through.
- With JavaScript turned off, each works the same.
- The faithful port: the results page keeps its single green "Compare with how others see you →", and Section 1 is finished from its own page.

### Fix-8: The comparison's two buttons, on Section 2's card

Changed by fix-10 (below): the results page no longer has either button, and the card's order is swapped. Changed by ticket 106: the card is reached once three have answered (below three, only after a withdrawal), and its green press opens the comparison at once, the warning beside it.

Rebuild the frontend. No need to load the pathway again.

- *Whatever You Do*, the sort in, Section 1 finished, fewer than three answered: Section 2's "How others see you" card shows an outlined "Invite people who know you →" on the left and a grey "Compare with how others see you →" on the right, with "Still need answers from 3 people who know you" (or "2 of 3 answered") as the status under them. Pressing the grey one does nothing, and Tab skips it; the other opens Five trusted voices.
- With three answered: "Compare with how others see you →" is no longer grey (green) and opens "Before you look" as before; "Invite people who know you →" is still there, quieter than it, with "Ready to view" as the status.
- Phone width: the two buttons wrap one under the other with no sideways scroll. With JavaScript turned off, both work the same. A screen reader reads the grey one as a link that is dimmed.
- The faithful port is unchanged: its results page keeps one green "Compare with how others see you →".

### Fix-10: The results page finishes alone, the card's buttons swap, and the locked field is boxed

Rebuild the frontend. No need to load the pathway again.

- *Whatever You Do*, the sort in, Section 1 not yet finished: the results page has only "I've finished Section 1" below the results, with no "Compare with how others see you →", no "Invite people who know you →" and no count phrase. The back button at the top is still there. Phone width too.
- Section 2, fewer than three answered, the comparison not yet viewed: the "How others see you" card is on a plain cream fill with a grey edge, not lime. It shows "Invite people who know you →" on the left, the grey "Compare with how others see you →" on the right and "Still need answers from 3 people who know you" beneath.
- Have three answer, press "Compare with how others see you →" (and confirm, before ticket 106): back on Section 2 the card turns lime. Before the press, "Ready to view" leaves it plain.
- Section 2's reflection, comparison not yet viewed: "This opens once you've seen how others see you. That needs at least 3 of the people you invited to answer." is a pale band at the top of the field's own bordered box, with the faded field beneath it inside the same box, not a loose line between the card above and the field below. Once the comparison is viewed, the box and band are gone and the field is as before. Phone width: the box fits with no sideways scroll.

### Fix-16: The comparison row opens the comparison, which waits below the minimum

No rebuild and no pathway reload needed.

Changed by ticket 106: the row is locked with Section 2 until three have answered, so the waiting page opens from it only once a withdrawal leaves fewer after Section 2 has opened; with three, until the comparison is looked at, the row opens Section 2 at its card.

- *Whatever You Do*, the sort in, three people with links and two answered: the hub's "How others see you" row reads "2 of 3 answered"; its title opens the comparison (headed "How others see you" since sprint-3d-r1-fix-1), which shows "Not enough answers yet", "2 of 3 answered", "You'll see how others see you once 3 people have answered." and a green "Invite people who know you →", and nothing else: no "Comparing your strengths evaluation…" line, no "You need at least…", no dots, words or percents. The button opens Five trusted voices.
- With fewer than three given links, the page says how many answers are still needed, counting answers, not links ("Still need answers from 3 people who know you" with one link out and nobody answered; "…from 1 person who knows you" with two answered), in place of "2 of 3 answered", as the row's tag does. Five trusted voices' own tag still counts links ("2 more needed").
- The sidebar's "How others see you" entry opens the same page.
- Back on the hub after opening it: the row still reads "2 of 3 answered", Section 2's card is still plain (not lime) with the same status, and Five trusted voices' card is unchanged. Have a third answer: the row reads "Ready to view", not "Viewed", and its title then opens "Before you look" as before.
- The Five trusted voices card still has "Invite people" alone below three; Section 2's card still has both its buttons.
- The faithful port's comparison below the minimum is unchanged: "You need at least 3 people…" and "2 of 3 have answered so far".
- Phone width: the waiting page's lines and button fit with no sideways scroll. With JavaScript turned off, everything above works the same.

### Fix-18: The comparison ends on to the reflection; "Declined" and "Withdrawn" pills grey (rebuild the frontend; phone width too)

- With enough answers (three) and Section 1 finished, the comparison ("How others see you" since sprint-3d-r1-fix-1) ends below its last card with a green button, "On to your reflection →", like "I've finished Section 1" at the strengths evaluation's end. It opens Section 2 scrolled to the reflection field, and marks nothing complete. The top "← Back to Your gifts, seen together" button is unchanged.
- Below the minimum (the waiting page) there is only the top button. (Fix-19 below: the comparison no longer opens while Section 2 is locked, so its end never repeats the top button in *Whatever You Do*; the faithful port's comparison, once it shows, still ends with its top button again.)
- Have the coach decline on their link: the Walk with a coach card's "Declined" on the hub, and its entry in the sidebar, has grey text and a grey outline on the pale grey, like "Locked", not black. A coach who then accepts and withdraws their data: "Withdrawn" looks the same. ("Link issued" and "Accepted" changed in fix-20 below.)
- The dark card's light equivalent: if the coach card shows dark anywhere, its "Declined" is a dimmer light text and outline than "Not started" has.
- At phone width the button at the comparison's end fits with no sideways scroll.

### Fix-24: Section 2 is in progress once its comparison is viewed (no rebuild needed)

- With Section 1 complete and fewer than three people answered, open "How others see you" (the waiting page), then go back to the hub: Section 2 still reads "Not started" on the hub and in the sidebar.
- With three or more answered, press "Compare with how others see you →" and stop at "Before you look" without going on: Section 2 still reads "Not started". (Since ticket 106 there is no "Before you look" in *Whatever You Do*: the press opens the comparison, and Section 2 then reads "In progress".)
- Go on to the comparison, so that its card reads "Viewed", and return to the hub: Section 2 reads "In progress" on its hub row, in the sidebar, and in the next-step panel where it names Section 2, before the reflection is written.
- Write the reflection and finish Section 2: it reads "Complete", as before.
- The faithful port, with a fresh participant: its sections' statuses are as before.

### Fix-23: The comparison's row on the hub is one link like the others (rebuild the frontend; phone width too)

- With Section 2 open and fewer than three people answered, hover "How others see you" under Section 2 anywhere on its row, not only the title: the whole row washes pale green, as the Strengths evaluation's row does, and the `→` at its right turns green. Click anywhere on it: it opens the comparison (the waiting page).
- With three or more answered the same: the wash and the arrow, and a click anywhere on the row presses "How others see you", as before (the warning before collection freezes shows if it should, and the comparison opens; "Viewed" then shows). Since ticket 106, until the comparison is looked at, a click opens Section 2 at its card instead, where the warning sits beside the press.
- Tab through the hub: the comparison's row takes one stop, the link or the press, with the focus ring on the title; a screen reader reads one control, the title (the arrow is not read).
- Hovering a part's row, or Section 2's own row, washes only that row.
- While Section 2 is locked, the comparison's row has no link, no wash and no arrow; its "Locked" button still shows its note on hover or focus.

### Fix-22: The comparison's press pills drift toward the pointer (no rebuild needed; a fine pointer, not touch)

- On the hub, move the pointer over the Five trusted voices card's "How others see you →" (with three or more answered) and the pill drifts toward it and its arrow a little further, as "Invite people" does; moving off, it settles back.
- The same on Section 2's comparison card and on the results page's "Compare with how others see you →". With fewer than three answered where invitations are offered, the greyed signpost press stays still.
- The comparison's row titles on the hub and in the sidebar ("How others see you") stay still.

### Fix-21: "Before you look" goes back to the hub (no rebuild or reload needed; phone width too)

The faithful port's alone since ticket 106 (open it from the results page there): *Whatever You Do* has no "Before you look".

- With three answered, open "Before you look" from the results page, then from the hub's row. At its top the button reads "← Back to the hub" and leads to the hub from either, changing nothing (it read "← Back to results" before). At phone width it fits with no sideways scroll.

### Fix-20: The Walk with a coach pill follows the pill rule (no rebuild needed; phone width too)

- Lime means done, grey text and outline mean locked or waiting, black means open. Walk the Walk with a coach card on the hub and in the sidebar: "Locked" and "Declined" and "Withdrawn" grey; "Not started" black (also after a link is revoked or expires unanswered); "Link issued" (a working link, unanswered, including right after reissuing) grey text and outline on the pale grey; "Accepted" filled lime. Next step or not, the colours are the same.
- The dark card's light equivalent, if the coach card shows dark anywhere: "Link issued" is the dimmer light text and outline "Declined" has; "Accepted" is lime.

### Fix-19: The comparison is part of Section 2 (no rebuild or reload needed; a participant started on the current pathway version)

- A participant with the sort in and Section 1 not yet finished, three people answered (`seed_observers` cannot do this: invite three and answer as them). On the hub, "How others see you" is the first row within Section 2, "Your gifts, seen together", not within Section 1, which lists only the Strengths evaluation. Its title is plain text, and its pill is "Locked"; hover, focus or tap it and Section 2's own lock note shows, word for word as on Section 2's pill. The Five trusted voices card has only "Invite people". The count still reads "0 of 6 sections complete" (or as many as are done).
- The sidebar ("Your pathway") shows the same: "How others see you" within Section 2, "Locked", no link, and no "How others see you" among the links below ("Your results" is still there; "How others experience you" until ticket 109).
- Type `/results/strengths-sort/comparison/` in the address bar: you land on the hub, as you do typing a locked section's address. The results page, opened from the sidebar's "Your results", is unchanged.
- Finish Section 1. The row and the sidebar's entry read "Ready to view" and press on to "Before you look" (fix-16), the voices card's "How others see you →" is back, and the sidebar lists "How others see you" again. (Since ticket 106 Section 2 also needs the three answers, which this participant has; the row, the sidebar's entry and the voices card then open Section 2 at its card, whose press opens the comparison at once.) Confirm through: the comparison's top button is "← Back to Your gifts, seen together" and its end "On to your reflection →", both to Section 2.
- With fewer than three answered and Section 1 finished, the row still opens the waiting page (fix-16). (Since ticket 106 only once Section 2 has opened and a withdrawal has left fewer; before then the row is locked.)
- Keyboard only: Tab reaches the row's "Locked" button, and its note shows on focus. At phone width the locked row and its note fit with no sideways scroll.
- The faithful port: with the sort in and Section 1 unfinished, "Compare with how others see you →" on the results page still opens the comparison, which ends with its top button again.

## The comparison (the results page's "Compare with how others see you →")

- Seed with `python manage.py seed_observers` and sign in as the participant it prints, with the banner saying the comparison is illustrative. Each construct is laid out as variant F (`prototype/result-bars`, `?variant=F`) did: the name on the left in a narrow column, any persona ("The Philosopher") on its own line beneath it and never wrapping, the line in the middle with a dashed tick at an even share, a green dot for you and a blue dot for the others, the stretch between them shaded grey, and on the right "You: Leading" in green, "Others: Strong" in blue, then in small grey "Others place this higher", "Others place this lower" or "Much the same". No agreement words until the spread is ticked (below). Over and above F, a green single-person icon sits just above your dot and a blue group icon just below the others', each centred on its dot, so where the dots overlap (a construct reading "Much the same") both icons still show in full. Only green and blue, in both frameworks. No "You / Others (average)" legend, and no percent anywhere on the page. The tick lines up down a framework's rows.
- With one or two observers (`seed_observers --observers 2`): "Not enough answers yet", no percent anywhere and no banner. In *Whatever You Do*, the waiting page of fix-16 (below): "2 of 3 answered", "You'll see how others see you once 3 people have answered." and "Invite people who know you →" to Five trusted voices. In the faithful port, as before: "You need at least 3 people…", "2 of 3 have answered so far", and "Invite people who know you →" leads to the invitations page.
- "← Back to results" returns to the results page.
- In the faithful port, Section 1, with the sort in and the reflection written, before any visit: the checklist lists "View the 'Compare with how others see you' results to continue." unticked, between the strengths evaluation and the reflections, and "Mark complete" stays disabled. Find the way there from Section 1 alone (the Strengths card, then its results link, then "Compare with how others see you →"). With no observers, that page is "Not enough answers yet"; back in Section 1 the item is ticked and the section completes. Whatever You Do's Section 1 no longer asks for the visit (ticket 52).
- "Compare with how others see you →" is now a button in a form: it looks and sits as it did, works without JavaScript and by keyboard, and VoiceOver reads it as a button. In the faithful port, opening the comparison by typing its address shows it but leaves Section 1's item unticked (with three answered and nothing pressed, it shows "Before you look" in its place: sprint-3d-r1-fix-1, below).
- Phone width (under 600px): each construct stacks, the name, then the line full width with neither icon cut off at either end, then the words, then (while ticked) the agreement; the page never scrolls sideways.
- VoiceOver reads each construct as its name, then "You: Leading", "Others: Strong" and the "Others place this…" words, and skips the drawing. It reads the spread's tick as a checkbox, ticked or not.
- Below both frameworks, "🔍 Biggest Gaps" lists five cards, largest first, each naming its framework. A gap of five or more has a green "Others rate higher (+n)" or red "You rate higher (+n)" badge and its matching description; a smaller one reads "A modest gap…", and a gap of nothing has no badge. The badge's points are the only number on the page, until the content owner decides whether they stay (ticket 38).
- The gaps and agreement from unrounded shares (fix-1; `seed_observers`, as above): within one framework, a construct whose grey stretch is wider is never listed below one whose stretch is narrower. A construct reading "Much the same" beside its drawing never has a gap card with a badge's description: its card, if listed, reads "A modest gap…", even where its badge says "(+5)", which a gap just under five rounds to. No badge ever reads "(+0)": a gap too small to show as a whole number has no badge. With the spread ticked, the agreement words follow how far apart each construct's dots sit: dots close together read "Strong agreement", and a construct whose dots spread wider never reads as agreeing more than one whose dots sit closer.
- The words agree with the standings (fix-11; `seed_observers`, as above): no construct reads "Much the same" unless its "You:" and "Others:" standings are the same word. Where they differ, the words follow the standings even when the dots are close: "You: Strong", "Others: Less used" reads "Others place this lower", and "You: Present", "Others: Strong" reads "Others place this higher". Its gap card, if listed, can still read "A modest gap…", as the largest gaps are unchanged. Two dots on the same standing and close together still read "Much the same".
- "💬 Questions to sit with" follows with four gold-edged prompts, and its introduction says "coach".
- Phone width: a gap card's badge wraps under the construct's name instead of running off the card.
- At the foot of each profile card, under a thin rule, one tick, "Show how the 3 responses were spread", unticked, the same size and green tick as "Give my coach access…". Ticking it (mouse, or Tab then Space), with JavaScript on or off, does it for every construct in that card at once, the other card unchanged: each construct's blue dot, group icon and grey gap give way to a small blue dot per person, your dot and icon staying, and "Strong agreement", "Some variation" or "Divided views" appears in the observers' blue under that construct's line, centred where the group icon stood a moment before (set against the nearer side instead when the icon was near either end, never cut off), the same size at any window width. People at the same place as each other, or as you, never cover one another: the later ones drop into a lane just below the line, and however many share a place, the lanes squeeze closer together to stay inside the drawing, never over the agreement words or the next construct. Ticking and unticking move nothing: the card stays the same height and the tick stays where it is, as the room for the agreement line is kept while it is hidden. Unticking puts everything back. Ticking saves nothing: a reload shows it unticked. VoiceOver, while it is ticked, also reads "Each person's place, lowest first:" and their standings under each construct, which never show on screen. With two observers there is no comparison at all.

### sprint-3d-r1-fix-1: The comparison shows its numbers only once looked (rebuild the frontend; no pathway reload needed; phone width too)

- *Whatever You Do*, Section 2 open, three people answered and nothing pressed yet: the "How others see you" link below the menu's entries, or the comparison's address typed (`/results/strengths-sort/comparison/`), opens the page headed **"How others see you"** (the browser tab too), showing "Ready to view", the green "Compare with how others see you →" and beneath it, a little apart and darker grey than the page's other small lines, the sentence Section 2's card has ("Everyone you invited has replied. Once you look, you can't add anyone else.", or "3 of the 4 people you invited have replied…" with a fourth invited). No dots, no "You:" or "Others:" and no gaps anywhere. Five trusted voices still offers its empty row and its links, as nothing has frozen. Pressing the button shows the comparison, and Five trusted voices then reads "Complete".
- After an unfreeze: have one of the three withdraw (their own link, "Withdraw my answers"), then a fourth person answer. The comparison's address shows "Ready to view" and the press again, not the numbers, and pressing it freezes collection again.
- The faithful port (load it again), three answered and nothing pressed: typing the comparison's address opens "Before you look", with its count and its button, as the results page's press does. Its comparison is still headed "How others experience you".
- A coach shown the comparison: share it with an accepted coach once collection has frozen, then have one person withdraw and another answer, as above. The coach's link shows the results and, under "How others see …" (the faithful port's, "How others experience …"), **"Not looked at yet"** and **"Enough people have answered, but … hasn't looked at how others see them yet. It shows here once they have."**, with no comparison; once the participant presses, the coach sees the comparison again.
- "Haven't seen this" (*Whatever You Do*): someone rating the participant who puts every card there and sends is thanked as any other, but counts toward nothing. With two others answered, Section 2 stays "Locked", the hub's next step still waits on answers, and Five trusted voices' Answered count reads 2. A third answer opens Section 2, and the comparison averages only the three: "Show how the 3 responses were spread" shows three dots a construct. Changed by ticket 120: they are asked before sending and thanked for declining, and Five trusted voices says "1 person replied that they couldn’t answer." ("Ticket 120", under The observer's evaluation).
- Phone width: the "Ready to view" block's button and sentence fit with no sideways scroll. With JavaScript off the press works the same.

### sprint-3d-r1-fix-2: The coach's comparison heading (no rebuild or pathway reload needed; phone width too)

- *Whatever You Do*, with an accepted coach and the participant's tick on "Give my coach access to my results and this
  comparison", after the participant's look: the coach's link shows "[name]'s results" and, over the comparison, **"How
  others see [name]"**, as large as the results title, where it read "How others experience [name]". The participant's
  own comparison page is headed "How others see you", the same words with their name where "you" is. At phone width the
  heading wraps within the page with no sideways scroll, a long first name included.
- The coach's link before the participant has looked (see the sprint-3d-r1-fix-1 checks above): the same heading, with
  "Not looked at yet" beneath it.
- The faithful port (load it again) keeps its words: its comparison is headed "How others experience you" and the
  coach's view of it "How others experience [name]".

## Inviting observers (the contact list's page, from the hub's Five trusted voices card)

- Issuing a link shows it under that person's name, in a read-only field with Copy. Copy puts the whole link on the clipboard and reads "Copied"; pasting it in a private window opens "You've been invited".
- Without JavaScript, there is no Copy button, and the link in the field can be selected and copied by hand.
- With enough people listed that the page scrolls: with JavaScript, issuing, reissuing or revoking a lower person's link changes only their row, and the page does not move; the new link is focused. Without JavaScript, the page comes back opened at that person, not at the top.
- Reloading the page after issuing no longer shows the link (only its hash is kept), asks nothing about resending a form, and issues nothing new (the link from before still opens "You've been invited"), and the person shows "Link works until …" with "Make a new link" and "Revoke link".
- Going Back in the browser after issuing does not bring the link back from the cache.
- Phone width: the link field and Copy stay on one line without the page scrolling sideways.
- The observer's landing (a link opened in a private window): the notice's paragraphs, then "I'm answering for …" naming the participant, with nothing asked before it. Pressing it shows "Bookmark this link, it's yours" with Copy, as on the invitations page; reloading, or Back then Forward, does not bring the link back.
- After starting, the link as sent says "This link has already been used", in that window and in another; the bookmarked link, and `/observe/` in the same window, still reach "Answering for …". In a different browser, the bookmarked link reaches it too, but `/observe/` there says "This link does not work" (only starting sets the cookie). Reissuing from the invitations page stops them all.
- Signed in as the participant in the same browser, opening and starting their own link changes nothing on their hub or sections.
- Each listed person has "Remove", quieter than "Get link". For someone whose link works it opens "Remove Jo?" (in a dialog with JavaScript), saying the link will stop, with "Remove Jo" and "Keep Jo" stacked and alike in size; "Keep Jo" goes back to Jo's row with nothing changed. "Remove Jo" comes back to the list without Jo, the others unchanged, and Jo's link in a private window says "This link does not work". After revoking someone's link, "Remove" takes them off at once. Same with JavaScript off; at phone width the row's buttons wrap without the page scrolling sideways.

### Ticket 78: The observer's pages: no placeholder line, and the start address opened again

- A new link, with `start/` added to its end, opened in a private window: the address bar changes to the link as sent, and the page is its landing, with the notice and "I'm answering for …". Pressing it starts as usual.
- After pressing "I'm answering for …", the sort has nothing under it: no "[Not built yet…]" line.
- Still on that page, click the address bar (it ends `/start/`) and press Enter: "This link has already been used", as the link as sent says, never the browser's "This page isn't working".
- `/observe/made-up/start/`, and a revoked link with `start/` added: "This link does not work", as the address without `start/` says. At phone width these pages look as the plain addresses' do.

## The observer's evaluation (after starting from a link, in a private window)

- The sort widget runs as the participant's does, about them: "Sort …'s strengths", "Choose the bucket that fits … best", buckets "Definitely not …" and "Not really …", the four reworded items ("outlast them", "different from theirs", "matters to them", "they could explain it"), "How strong is each one in …?", sliders from "Not …" to "Real strength", and "Send my evaluation →", in the observer's own voice. Nothing speaks as the participant: no "Not me", "outlast you" or "your strengths".
- Sending shows "Thank you" in place of the widget, without a reload, and nothing of the evaluation sent. Reloading, the bookmarked link, and `/observe/` all show the thanks, never the widget.
- From the bookmarked link in a different browser (no cookie), the evaluation can be sent too, and the page it lands on is that link's.
- With the widget open in two tabs, sending from the second says "Your evaluation has already been sent." beneath its button, not a connection error.
- The participant's own sort widget still reads in the first person, with "See my results →".
- Above the sort (load the pathway again first), "Your relationship to …" names the participant, with "Select..." then Family member, Close friend, Colleague / work contact, Church family / leader, Mentor / teacher and Other. It stays put while the cards are sorted and fine-tuned, and leaving it on "Select..." still sends. At phone width the label and box fit without a sideways scroll.
- After sending, the thanks carries a "Withdraw my answers" link, and nothing else is on the page: no sort, no relationship box, no "[Not built yet…]" line. From `/observe/` and from the bookmarked link alike.
- "Withdraw my answers" opens a page saying what withdrawing does, with a "Withdraw my answers" button; opening it, reloading it or going Back changes nothing. Pressing the button says "Your answers have been withdrawn". Then `/observe/` and the bookmarked link both say "This link does not work", and as the participant the invitations page shows the person as before. At phone width the button fills the width.
- Sending before fine-tuning (load the pathway again first): on "All 36 sorted!", under the bucket counts, "You can send your evaluation now, or fine-tune how strong each one is in … first." and, side by side, "Send my evaluation →" as the filled pill and "Continue to fine-tuning →" as the outlined one, with no slider to scroll past. Pressing send shows the thanks; the comparison (once three have answered) treats it as a sort sent with every slider untouched. Continuing still leads to the sliders and their "Send my evaluation →". Undo still works from that screen. Keyboard: Tab reaches both buttons. Phone width: the two buttons stack, each whole, with no sideways scroll.
- The participant's own "All 36 sorted!" shows only "Continue to fine-tuning →", as before, with no send button and no sentence about sending.

### Ticket 120: An observer who saw nothing has declined

Rebuild the frontend, `migrate` and load *Whatever You Do* again; then a participant started after that (Ada below), past Section 1, with four people given links on Five trusted voices, each link in a private window.

- Before starting, the note's first paragraph has, after "…rather than guessing: it isn't counted.", **"If you haven't seen enough of Ada to place any of them, put every one there and send it: we'll keep only that you couldn't answer, and Ada sees only how many people couldn't."**
- The first person places every card in "Haven't seen this" (0, 72 times). After the last: "All 72 sorted!", with no ✅, then **"You haven’t seen any of these in Ada, so there’s nothing to add to how others see them. If that’s right, send it, and we’ll keep only that you couldn’t answer. To change a card, undo back to it."**, one button **"Send that I couldn’t answer →"** and "↩ Undo last" below it; no "Send my evaluation →".
- "↩ Undo last" brings back the last card. Placed in a bucket, it gives the usual "All 72 sorted!" and "Send my evaluation →"; undone and placed in "Haven't seen this" again, the sentence and its button come back.
- Sending: **"Thank you"** and **"We've kept only that you couldn't answer for Ada, and you won't be reminded again. Thank you for being willing to help."**, with no "Withdraw my answers" and no "Bookmark this link, it's yours:" box above it. Reloading and `/observe/` show the same.
- Ada's Five trusted voices: below the list, **"1 person replied that they couldn’t answer."**, and on the hub's card, beside the Answered count, **"· 1 couldn’t answer"**. Nothing names who.
- The other three answer. Section 2's card, beside "Compare with how others see you →", reads **"Everyone you invited has replied. Once you look, you can't add anyone else."**, and the hub card's label **"All answers received"**. With a fifth person given a link, it reads **"4 of the 5 people you invited have replied. Once you look, no more answers are added, so anyone who hasn't replied yet won't be able to."**
- Pressing it, the comparison averages the three who answered: "Show how the 3 responses were spread" shows three dots a construct.
- Another participant with three people given links: two place every card in "Haven't seen this" and send, and one answers. The hub's Five trusted voices card reads **"2 more needed"** in the grey pill, with **"You'll see how others see you once 3 people have answered."** under it and "· 2 couldn’t answer" beside the Answered count, where it read "Some answers received" as if someone might still answer (code review of 23 Nov). Given a link, a fourth person shows "Some answers received" again until they reply.
- From Ada's results, "Retake the strengths evaluation": under "This deletes", **"What the people you invited sent (3 answers and 1 reply that they couldn’t answer). Their links still work, so they can answer again."** A participant with only a decline in reads "(1 reply that they couldn’t answer)" there, where nothing about what people sent was said (code review of 23 Nov). Press "Keep my results".
- Someone who sent with every card in "Haven't seen this" before the change: after `migrate`, their own link shows the new thanks, with no "Withdraw my answers", and their participant's warning counts them as replied.
- Last, Hana's link expired (in `python manage.py shell`: `from django.utils import timezone; from engine.models import Invitation; Invitation.objects.filter(contact__name="Hana").update(expires_at=timezone.now())`): her own link shows **"This link does not work"**, as for someone who never sent, not "This link has expired" with "withdraw my data" in it. Ada's "· 1 couldn’t answer" stays (code review of 23 Nov).
- Phone width: the sentence and "Send that I couldn’t answer →" fit the card, and the hub card's Answered line fits, with no sideways scroll.

### 18 Dec: the observer's way to the homepage (ticket 134; rebuild the frontend first)

- After sending, under "Thank you" and above "Withdraw my answers": "Find out more about Whatever You Do (opens in a new tab)", quiet and underlined, opening the homepage in a new tab. The same line shows under the thanks for someone who sent that they couldn't answer. It does not show while the sort is still to do, nor on "You've been invited".

### 18 Dec: the first pages someone asked to rate a participant sees (ticket 135; `migrate`, load the pathway again and rebuild the frontend first; a person added at an address you can read, not at an example domain; wide screen and about 375px)

- Their link, in a private window: "You've been invited", then, in the page's own text and no longer in a green box, what is asked, with the bucket names in italics ("from *Definitely not Ed* to *Real strength*") and no "nothing to adjust afterwards"; then a second paragraph beginning "This feedback is confidential…", with "privacy policy" a link that opens the privacy page in a new tab, and ending "More details"; then "I'm answering for Ed →".
- "More details" opens a pop-up over the page, "What happens to your answers", with what is kept, what Ed sees, and how to withdraw, and "Close". Escape closes it too. With JavaScript blocked, "More details" shows the same words in place under the button.
- After "I'm answering for Ed →": no "Bookmark this link" box above the sort. Under the sort, a quiet line: "Need to come back later? This link will open this page up again. Copy it, or have it emailed to you. It is yours alone, and is also where you can withdraw your answers." "This link" is the page's own address; "Copy it" reads "Copied" once pressed.
- "have it emailed to you" opens a pop-up, "Email me my link", which says it goes to the address Ed gave for you and shows no address. "Email it to me" changes the pop-up to "Check your email" without the page reloading: cards already placed are still placed. The email arrives at that address with the link, which opens the page again. Press it again at once (reopen the page first): the same words, and no second email for ten minutes.
- For a person with no address, or one at an example domain, the line ends "…Copy it." with no offer to email.
- After sending: the "Bookmark this link, it's yours" box is above "Thank you", as before, with "Withdraw my answers" below.
- The faithful port's landing page is as it was: its notice whole, in the green box.

## Answer collection freezes (after `migrate`; three observers answered, at least one more person invited)

- In the faithful port (since ticket 106 *Whatever You Do* says the same beside the press on Section 2's card, which opens the comparison at once), on the results page, "Compare with how others see you →" opens "Before you look": "3 of the 4 people you invited have replied…" (before ticket 120, "have answered…", here and in *Whatever You Do*) and the same button again. "← Back to the hub" leads to the hub and changes nothing (fix-21); pressing the button opens the comparison. With everyone invited answered (or after `seed_observers`), it reads "Everyone you invited has replied. Once you look, you can't add anyone else." Below three answered, the results page and Section 2's "How others see you" card offer "Invite people who know you →" instead (ticket 88, fix-3).
- Once looked: the hub's Five trusted voices card reads "Complete" with "You've seen your results, so no more answers are added." The list's page says the same and why, has no empty row and no "Issue link" or "Make a new link"; names can still be saved, and "Revoke link" still works. The coach page still issues and reissues the coach's link.
- In a private window, an unanswered person's link shows the notice then "No more answers are being taken." with no button; their own link, if they had started, shows the same in place of the sort.
- An observer who answered withdraws: with two left, the comparison is "Not enough answers yet" again, the list offers its empty row and links again, and the next press asks again.
- The notice (load the pathway again first) ends with withdrawing at any time, through the link or by asking the people who run the service, and says no new answers are added once the participant has looked.
- Phone width: "Before you look" and the frozen notes fit with no sideways scroll.

## Observer reminders (after `migrate` and loading the pathway again; a person added at an address not at `example.com`)

- Move every link's clock back eight days with `python manage.py shell -c "from datetime import timedelta; from django.db.models import F; from engine.models import Invitation; Invitation.objects.update(issued_at=F('issued_at') - timedelta(days=8))"`, then run `python manage.py send_reminders`: it says "Sent 1 reminder." and the email printed above it reads "How do you see <name>'s strengths?", names the participant and the day the link stops working, asks for the link the participant sent, says where the name and email came from, and ends with "Stop reminders about <name>" and its link. Run it again: "Sent 0 reminders."
- Open the stop link in a private window: "Stop reminders about <name>" with a "Stop reminders" button; opening it stops nothing. Press it: "Reminders stopped". Move the clocks back another week and run the command: nothing is sent to that person.
- The participant's hub and list's page look the same before and after. The observers' notice ends with the reminders sentence.
- Phone width: the stop page fits with no sideways scroll.

## A fresh link from a reminder (load the pathway again; send a reminder as above)

- The printed email has a plain-text part with "Answer for <name> →" and its link, and an HTML part with that as a link and "How we handle your details" beside it, both to the same `/reminders/answer/…/` address.
- Open that address in a private window: the observers' privacy notice and "I'm answering for <name> →". Opening it changes nothing: the participant's copy of the link still opens its landing page.
- Press the button: the observer's page, showing their own link once, with the evaluation. The participant's copy now gets the dead-link page; the participant's list's page looks the same as before.
- Press it again from another window: a new own link, and the first one is dead. After sending, the address gets the dead-link page. Phone width: no sideways scroll.

## Organisations and groups in the operator's admin (`/admin/`, as a superuser)

- The index has an "Organisations and groups" section with Groups, Memberships, Organisations and Permissions, apart from "Authentication and Authorization"'s own Groups.
- Adding an organisation shows a Permissions row under its name: typing part of an email in Holder finds the account, and saving with a capability makes the organisation and its first organisation admin in one go. The permission then lists the organisation and no group.
- Adding a group to it, with a type of Cohort or Team, shows its join token read-only once saved, and the same Permissions rows, plus Memberships where a participant can be found by email. Adding the same participant twice is refused with a message on the form, not an error page.
- On the Permissions list, adding one with both an organisation and a group, or neither, is refused with a message on the form.

## Your groups (at `/groups/`, after adding the participant to two groups in the admin)

- The hub no longer links "Your groups" (ticket 95): only "Your consent" sits at its foot, on the empty "Nothing to begin yet" hub too.
- The page has the header, as the hub does. Each group shows its name as a heading, its organisation under it, the sentence on what its admins see, and "Leave this group". No admin's name appears anywhere.
- "Leave this group" opens a page asking "Leave Autumn cohort?" (the group's own name), with "Leave this group" and "Stay in this group" stacked and alike in size. "Stay in this group" goes back with nothing changed; "Leave this group" comes back to "Your groups" without that group, and reloading asks nothing about resending a form.
- Without JavaScript, leaving works the same: the confirmation is a plain form.
- Keyboard only: Tab reaches each "Leave this group" link, then on the confirmation both choices in order.
- Phone width: the sentence wraps and the two buttons fill the width.
- A participant in no group sees "You're not in any groups."

## Joining a group by link (`/join/<token>/`, the token from a group in the admin)

- In a private window with the enrolment code on, the link leads to sign up with no "Enrolment code" field. Signing up leads to the entry page; passing it leads to "Join Example Church, Autumn cohort?" (the group's own names) with the sentence on what its admins see. The consent text no longer has a group line, while no organisation is set up (ticket 92, ADR 0021). "Join" lands on the hub, and the admin's Memberships list now shows the new account in that group.
- In a fresh private window, `/accounts/signup/` opened without a join link still asks for the enrolment code.
- Signed in and consented, the link shows the join page at once; "Not now, go to your pathway" leads to the hub and the Memberships list is unchanged. Opening the link again after joining says "You're already in this group" with "Go to your pathway".
- Signed out with an existing account, following "Sign in" from the sign-up page the link led to and signing in lands on the join page, not the hub.
- A made-up token in the link says "This link no longer works" and to ask whoever sent it for a new one, and names no group or organisation.
- Phone width: the join page's heading, sentence and "Join" button fit without the page scrolling sideways.

## Error pages (with `DJANGO_DEBUG` off, as a deployment runs)

Run with `DJANGO_DEBUG=false DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1` before `python manage.py runserver`, after `python manage.py collectstatic --noinput`, since WhiteNoise then serves the styles from `staticfiles/`.

- `/observe/made-up-token/nothing-here/` shows "Page not found" in the site's styles, with the footer's Credits link and a "Go to the homepage" pill that leads there. Neither the address nor "made-up-token" appears anywhere on the page.
- Open a page with a form (sign in), delete the `csrftoken` cookie in the browser's developer tools, then send the form: "This page was out of date", with the same layout.
- At `/admin/`, five wrong passwords for the operator's username bring "Too many failed login attempts. Try again later." under the form, and the right password is then refused too, for five minutes.
- Phone width: each page's heading, sentence and pill fit without the page scrolling sideways.
- The server error and bad request pages are drawn the same way; the tests render them, since neither is easy to cause by hand.

## Your organisations (`/organisations/`, after giving the account a permission in the admin)

- With no permission, the hub's foot shows "Your consent" only (with no "Your groups" since ticket 95), and `/organisations/` says the page is for admins and offers the pathway, naming no organisation or group. After adding a permission, "Your organisations" joins the same line, as quiet as the others.
- With `manage` on Example Church: the page has the header, as the hub does, and shows Example Church with each of its groups under it, each with its name, "Cohort" or "Team", its member count ("1 member", "3 members"), and its join link in a read-only field with Copy. A group in another organisation does not appear.
- Copy puts the whole link on the clipboard and reads "Copied"; pasting it in a private window opens the join page for that group. Without JavaScript, there is no Copy button, and the link in the field can be selected and copied by hand.
- The browser's console shows no error on loading the page or pressing Copy.
- With `manage` on the Autumn cohort only: the page shows Example Church with the Autumn cohort alone. With `see_progress` only, the group shows its type and member count but no join link.
- An account that has not consented reaches the page by typing `/organisations/`, and is not sent to the consent text. Opening the hub instead lands on the entry page (or, once that is passed, the consent page), whose foot links "Your organisations" for an account holding a permission (and not for one without).
- Phone width: the link field and Copy stay on one line without the page scrolling sideways.
- With `manage` on Example Church: under its groups (or under "No groups yet.") is a "New group" form with a Name field and Type as two radio buttons, Cohort already chosen. Creating "Worship team" as a Team comes back to the page scrolled to the new group, which shows "Team", "0 members" and its own join link; reloading asks nothing about resending a form. Creating with an empty name keeps the browser on the form; with the browser's check bypassed (removing `required` in the inspector), the page comes back with a message on the Name field and nothing created.
- With `manage` on the Autumn cohort only, or `see_progress` on Example Church, there is no "New group" form.
- Keyboard only: Tab reaches Name, the type radios (arrow keys move between Cohort and Team) and "Create group".
- Under each join link is "Replace link", quieter than Copy. It opens a page asking "Replace the join link for Autumn cohort?" (the group's own name), with "Replace link" and "Keep this link" stacked and alike in size. "Keep this link" goes back to the group with the same link; "Replace link" comes back to the group with a different link, the member count unchanged, and reloading asks nothing about resending a form. In a private window the old link says "This link no longer works"; the new one opens the join page.
- With `manage` on the Autumn cohort only, typing the "Replace link" address with another group's number in it is refused.
- Members' progress (after `seed_cohort`, signed in as the admin it prints): the Autumn cohort lists its twelve members by first name, A to Z. Ada, Ben and Cara say "not started"; Femi says "hasn't consented" and nothing else; the rest say "N of M sections · last active" with today's date and no time, the finished ones with N equal to M. No email address, answer, result or letter text appears, and the list sits in a "Members" card under the join link, each name in bold with a line between members and a clear gap before the next group, and reads well at phone width.

## Review fixes (fix-2)

- Five trusted voices' page (fix 4): change a listed person's name, then Tab: "Saved" shows in their row, with no Save button, and the focus stays in the next field. Type a new name in an empty row, then change someone else and Tab: the new row keeps what was typed. "Get link" on a new row opens the link in a dialog with Copy and "Done"; Reissue does too. `jo@` as an email: "Not saved. Check the email address." under that row's fields, the fields not narrowed. "Remove" for someone with a working link asks in a dialog; "Keep Jo" closes it. Without JavaScript: Save shows, and each button reloads the page at that person, the link shown open in the row. Phone width: the dialog fits, nothing scrolls sideways.
- Typing on Five trusted voices' page, with someone listed: change their name and stop typing without leaving the field: "Saved" shows in their row within a second, and reloading keeps it. Type steadily through their email: nothing typed is lost or the cursor moved while saves go. Leave the field: "Saved" again. Type `jo@` and pause: "Not saved. Check the email address." under the fields, gone as you type on. A new row still saves nothing until "Get link".
- Dialogs on Five trusted voices' page: scroll down so the list is part way up the window, then "Get link" on a new row: the link's dialog sits in the middle of the window over a dimmed page, not in the row or a corner; Tab stays inside it, and Esc or "Done" closes it. Reissue, and Remove for someone with a working link, do the same. Phone width: the dialog is centred with a margin each side.
- Ratings (fix 5; Before we begin's ratings as someone new, beside v3's `.rate`): each rating shows ten pale buttons and a muted dash on the right of the prompt. Choosing 6 turns 6 deep green with white text, 1 to 5 pale green, the dash a large 6, and "Saved" follows; reloading keeps it. Keyboard: Tab to a rating, arrow keys move the choice and save, with a ring on the point. Once Before we begin is complete, page 2 shows each rating the same way, nothing clickable or highlighted on hover. Without JavaScript the meter still fills as you choose, and Save keeps it; the number by the prompt shows after the reload. Phone width: all ten buttons fit on one line.
- Observer's landing (fix 7; load the pathway again, open a new link in a private window): the notice ends "This link is yours alone, so you answer only once and can stop the reminders or withdraw. Sam sees your answers among everyone else's, never with your name on them."
- Back from the green wipe (fix 8): on the homepage press "Begin your journey", let the green wipe finish, then Back: the homepage shows, not a green page, and the button works again.
- Hub (fixes 9, 12): the Five trusted voices title reads in light text on the brown card and turns lime when hovered. Section titles ("Before we begin") and side card titles ("Walk with a coach") are in the serif heading face, as v3's hub.
- Wizard page 2 (fix 10; someone new, wide window): the photo (page 1's is the grass, page 2's the musicians in the wheat since sprint-3d-r1-fix-5) is the same size and crop as page 1's, and stays in view while the ratings scroll. Phone width: the photo sits above the form as before.
- Ghost buttons (fix 11): "Your pathway" and "Sign out" in the header have a pale fill on the cream, as do "Back" and "Keep Jo"; the homepage's "Begin your journey" ghost in "How it works" and "Ask us about coaching" stay clear on their dark panels.
- Five trusted voices' page (fix 13): "Needed" and "Optional" are small quiet labels, as v3's tags.
- Observer's evaluation (fix 14): the relationship drop-down has the same border, corners, padding and font as the page's text inputs, its caret at the right, and the focus ring when focused.

## Review fixes (fix-3, cards outlined again in fix-8)

- Cards outlined: the sort's card on show, fine-tuning's groups of sliders, each section of the results page and each of the comparison's sections ("Biggest Gaps", "Questions to sit with" and each framework's) are on the paper with 12px corners and a thin pale outline, as the onboarding question cards and the account form card have. The sort's card's outline is the same 1px as the others' (fix-9). The bucket buttons, the bucket headings above fine-tuning's groups, the results' standing colours and the comparison's marks and gap badges keep their colours; the gap cards inside "Biggest Gaps" keep their own outline.
- Hub (signed in, framed): the paper side cards (the strengths evaluation's and any other's on the right) have the same thin outline; Five trusted voices' dark card has no pale line round it and is the same width as the cards beside it. The section list and "Your next step" are unchanged.
- The sort, framed (a participant's Section 1) and on the cream (an observer's link, in a private window): the card on show stands out from the page, with its outline and soft shadow, before and while it flies to a bucket, and reads as easily as before. Keyboard only: each bucket button, Undo and each fine-tuning slider still shows its ring when focused.
- The coach's view of the results and comparison (the coach's link, once shared): the sections look the same as the participant's, outline included.
- Phone width: on the hub, the sort, fine-tuning, results and the comparison, each card fits with a margin each side, its outline whole, its words clear of its edges, and nothing scrolls sideways.
- Homepage (signed out): the footer's "For coaches" scrolls to the coach panel in "How it works"; the pillars read "Coach oversight". No "mentor" shows on the page.

## Hand-check fixes (fix-14; rebuild the frontend first)

- Homepage, "How it works": the selected tab's number is green and its title in light text, as clear as the others' or clearer, never dark on the brown; its bar fills green while the others stay faint. The panel beside it shows that step's words, and the photo changes with each step (step 1 the notebook, step 5 the hills), never the hills throughout. Clicking a tab, the arrows beside the tabs, and waiting each move the step on.
- Keyboard on "How it works": Tab to a tab: a green ring shows round it, inside the tab strip. The left and right arrow keys move to the previous and next step, the ring following the selected tab, and the panel's words change with it. Tab on to the arrow buttons: each shows a green ring.
- At about 375px, "How it works": the heading, the panel's words and its photo all fit inside the brown panel with a margin each side, nothing cut off at the right and nothing scrolling sideways; the tab strip alone scrolls sideways, and the selected tab scrolls into view as the step moves on.
- Homepage, the callings carousel near the foot ("Everyone has a purpose. Do you know yours?"): the photo cards turn round in a loop, Teacher, Electrician, Parent, Church planter, Student and back to Teacher, a card always in view, never the green background alone. Watch it for a full turn (about 35 seconds). The buttons below the cards sit clear of their words; ← and → each turn the ring by one card. Its pause button and what stops it are under fix-17 below. Same at about 375px.
- With reduced motion on (macOS: System Settings, Accessibility, Display, Reduce motion), reload the homepage: the callings show as plain cards, nothing turning and no buttons.
- Before we begin's wizard (someone new), both pages: "Ephesians 2:10" under the verse on the photo is in the verse's own light colour, in the same small capitals as before, and easy to read. Same at about 375px, where the photo sits above the page.

## Review fixes (fix-6)

- Signing in and out leaves no message behind: sign in (by email, and by Google where its pair is set), then "Sign out" in the header, then "Begin your journey" on the homepage. The sign-up page shows the demo notice, if on, and no green box: no "Successfully signed in as …" and no "You have signed out.". "Sign in" from there shows none either. Phone width: the same.
- A message still shows where it belongs: "Forgot your password?" from sign-in, follow the emailed link, set a new password: the page after says "Password successfully changed." in the green box; the sign-in page after it does not.

## Results coloured by standing (fix-16; load the pathway again first)

- The results page, Whatever You Do (a fresh participant whose sort gives a spread, a few cards in "Definitely not me"): on the Contribution Profile and on PEP, every construct's dot, the short line to the dashed tick and its standing word are one colour, by the word: "Leading" dark green, "Strong" green, "Present" light green, "Less used" orange (Present's light green from fix-17; the words in darker shades, as below). Constructs with the same word match, whatever their order on the card; orange shows beside "Less used" only. A Contribution Profile role no longer keeps a colour of its own. "Show item scores" keeps each construct's own colour for its heading.
- PEP all "Present" (as in the screenshot that raised this: every energy level): all six dots are the same light green and all six words the same green, none orange.
- The faithful port's results: the same colours by the same words.
- Section 1: neither pathway shows results there, as before; its "View my results →" opens the results page above.
- The coach's view (a coach's link, once the results are shared): the same colours as the participant's page. The comparison on both is unchanged: "You" green, "Others" blue.
- Phone width: each standing word stays on one line in its dot's colour, and nothing scrolls sideways.

## Hand-check fixes (fix-17; rebuild the frontend first)

- Homepage, the callings carousel, on a wide screen: below the cards, ← then a small round pause button (two bars) then →, evenly spaced and clear of the cards' words. The ring keeps turning while the pointer rests on a card or a button, and after clicking ← or →. Clicking the pause button stops it; the button then shows a play triangle, and clicking it starts the ring again. ← and → still turn it by one card while it is stopped, and it stays stopped.
- At about 375px: the three buttons sit in one centred row below the cards, nothing cut off and nothing scrolling sideways; tapping the pause button stops and starts the ring as above.
- Keyboard only: Tab reaches ←, the pause button and → in that order, each showing a green ring round it, whole, not cut off at the foot. Tabbing in does not stop the ring; Enter or Space on the pause button does, and again starts it. With VoiceOver, the button is read "Pause carousel" while it turns and "Play carousel" while it is stopped.
- With reduced motion on, reload the homepage: plain cards, nothing turning, and no pause button or arrows.
- Results colours, Whatever You Do and the faithful port (a fresh participant whose sort gives a spread, a few cards in "Definitely not me"): on the Contribution Profile (APEST(d) in the faithful port) and on PEP, the dots and their lines are Leading dark green, Strong green, Present a lighter green and Less used orange, so only "Less used" is warm. Each standing word is a darker shade of its dot's colour and easy to read on the card; "Present" is a mid green rather than its pale dot's, "Less used" a deep brown-orange. Phone width: the same, nothing scrolling sideways.
- The coach's view (a coach's link, once the results are shared): the same dot and word colours as the participant's page.

## Retaking the strengths evaluation (29 Oct; fix-19's, once demo only)

- With `DJANGO_DEBUG` off and no demo notice, a participant through Section 2 (three people answered, compared, Section 2 finished) whose coach has accepted and been shown the results: at the foot of the results page, a small grey "Retake the strengths evaluation", shown at once, with JavaScript on or off; Tab reaches it. It is not on the comparison, Section 1, the hub or the coach's view of the results.
- The link opens "Retake the strengths evaluation?", in the participant's frame, with no "Demo only" line and no drop-downs. First a pale red box with a red bar down its left, like the coach checklist's "stop": in bold red, "Retaking deletes your results. They can’t be brought back.", then "You’ll start again from an empty sort." and, under a small grey "This deletes", a bulleted list (the sort and results; with pairs answered, those answers; "What the people you invited sent (3 answers). Their links still work, so they can answer again."; the coach's view). Below the box, under "This keeps", the sections finished and the other answers and links. Then, set well apart below, the green "Keep my results" first and the red "Delete and retake", white on red, under it. Each line and label has room above it; nothing runs into the next. "Keep my results" and "← Back to results" go back to the results with nothing changed. With nobody's answers in, the line about deleting them is not there; with the results not shown to the coach, nor is the coach's.
- "Delete and retake" opens the Strengths evaluation's sort with no cards placed. On the hub, Sections 1 and 2 are still "Complete"; Section 2's Workbook 1 still downloads. Section 2's "How others see you" card is still there, "Compare with how others see you →" greyed, with "Finish your evaluation first." (before the hand check of 18 Nov, "Finish your strengths evaluation to compare."), its first words leading to the sort; the hub's "How others see you" row says the same as its pill, without the full stop, and leads to the sort. Once the sort is sent again, the card reads "0 of 3 answered". "View my results" from a bookmark leads back to the sort. The invitations page still lists everyone, none counted as answered; the coach page still has the coach.
- In each invited person's browser, their own link opens the questions again, and sending counts. The coach's link says "… finishes the strengths evaluation and sends it to you." and shows no results.
- Sorting again leads to the results (or the pairs) as a first sort does; with three answers in again, "Compare with how others see you →" asks "Before you look" again (in *Whatever You Do*, since ticket 106, the warning shows beside it again and the press opens the comparison). Ticking "show my coach" on the comparison shows the coach the new results.
- Typing `/results/strengths-sort/retake/` before any sort shows the not-found page.
- Phone width: the link and the page's buttons fit, nothing scrolls sideways.

## Demo profiles, demo only (fix-21; `DJANGO_DEBUG` on or `ANVILLE_DEMO_NOTICE` set)

- On a demo system too, "Retake the strengths evaluation?" has no "Demo only" line and no drop-downs, and "Delete and retake" does exactly as above (29 Oct): the retake never leads to the demo-profile page.
- Demo profiles (fix-21, fix-25), from an empty sort (a new participant, or just after a retake): the sort page's hidden "Load a demo profile (demo only)" opens "Load a demo profile?", with "A demo profile places the cards for you, … Choose where the sort starts and how you will answer the pairs." and two drop-downs. "Starting profile" has `seed_tie_break`'s five profiles by their summaries ("Tied on the Contribution Profile only: …", "Tied on PEP only: …", "Tied on both frameworks, not flat: …", "One role just Leading, …", "Flat on both frameworks: …").
- With JavaScript on, choose each profile in turn: "How to answer the pairs" offers "Choose the leader each time: …", "Choose the one behind each time: …", "One answer each way: …" and "Skip every pair." for the four tied ones, and the two "… separated, …; … skipped." lines only for "Tied on both frameworks, …"; the rest are greyed out and cannot be chosen. For "Flat on both frameworks: …" only "No pairs" can be chosen, and it is chosen for you. Choosing a profile that greys out the answer chosen moves it to the first one left.
- With JavaScript off, every answer can be chosen: "Tied on the Contribution Profile only: …" with "Contribution Profile separated, …" and "Load this profile" shows only "separate-apest-skip-pep fits only tied-both." and clears nothing; "Flat on both frameworks: …" with any answer but "No pairs" is refused the same way, saying it takes no answers, and a tied profile with "No pairs" says it needs a way of answering them.
- Choose "Tied on both frameworks, not flat: …" with "Choose the leader each time: …" and press "Load this profile" (fix-23): the address ends `?profile=tied-both&answers=leader`; the Strengths evaluation's sort opens on "All 72 sorted!", the ✅, "See my results →" and "↩ Undo last", with no count of each bucket's cards (ticket 108); the progress bar is full. The sort has the page's usual width, nothing beside it (fix-24). Below it, under a thin line, one small grey line, "Demo profile", closed; opening it shows, in the same small grey text: "Demo only: …", the profile's summary followed by the answers' ("Tied on both frameworks, not flat: … Choose the leader each time: …"), "Every card is placed for this profile. Send the sort as it is.", "If you change a card, …" (ticket 108; the faithful port, with sliders, would say "Every card is placed and every slider set …"), "Answer the 4 pairs, in order:" with each answer in the pair screen's words, "The results should then show:" with each framework's two leaders and its tie-break note, and "No generalist box." The lines match `seed_tie_break --profile tied-both --answers leader`'s; each pair's answer chooses the role or energy that was ahead. Load it again with "Skip every pair.": every answer is now a skip, and the results show "Left as sorted" on both (ticket 108). On the hub nothing has changed yet: the assessment is not in until sent.
- "See my results →" opens the pair marked "1 of 4" (Whatever You Do has no fine-tuning since 29 Oct, so no sliders to check), at its usual width, with "Demo profile" closed below "1 of 4"; opened, it has the same lines (no "Every card is placed …" lines). Answering as listed, it is below each pair, closed again, and the results are as it promised.
- "↩ Undo last" on "All 72 sorted!" brings back one card to sort; placed again, in its bucket or another, the sort sends and is scored as any other.
- Choose "Flat on both frameworks: …" with "No pairs" (the address ends `?profile=flat`): "Demo profile", opened, says "No pairs: the results show straight away." and the generalist's box, and sending the sort opens the results with that box. Try "Tied on the Contribution Profile only: …" and "Tied on PEP only: …" with "Choose the one behind each time: …" and "One answer each way: …", and "Tied on both frameworks, …" with each "… separated, …; … skipped." line, the same way: the results are as the guide promised each time.
- Before any sort, a new participant on the Strengths evaluation's sort page: nothing below the sort at first; hold Option (Alt), or press and hold the title on a phone, and a small grey "Load a demo profile (demo only)" appears below it. It opens "Load a demo profile?", with "← Back to the sort", "Demo only: …", the two drop-downs, "Starting profile" without "Sort the cards myself" and its first profile chosen (no "will be cleared" lines), "Load this profile" and "Sort the cards myself". "Sort the cards myself" goes back to the untouched sort; "Load this profile" opens the sort on "All 72 sorted!" with "Demo profile" below it, as above (the hidden link, revealed, comes after it). Reloading that page starts from the profile again; the sort page's own address, without `?profile=…`, starts from a full deck, and so does `?profile=tied-both&answers=nonsense`.
- On the faithful port (load `pathways/whatever-you-do-faithful-port.json`): the sort page has no "Load a demo profile" link, and "Retake the strengths evaluation?" has no drop-downs or demo-profile line; `/results/strengths-sort/retake/` before any sort says "No demo profile fits this pathway." with only "Sort the cards myself".
- With `DJANGO_DEBUG` off and no demo notice: the sort page has no hidden link, and `/sections/strengths/?profile=tied-both&answers=leader` shows the sort from a full deck, with no "Demo profile".
- Phone width (375px): both drop-downs fit the card, each under its label (a long summary may be cut short in one, in full once opened); on the sort and the pairs "Demo profile" is below them, closed, one line; opened, its lists wrap and nothing scrolls sideways. The sort and the pairs fill the width as they do without a profile. Wide (1200px and more) it is below them too, never beside, and the page is no wider than usual.

### Ticket 113: Demo shortcuts (rebuild the frontend first; `DJANGO_DEBUG` on or `ANVILLE_DEMO_NOTICE` set; no pathway reload needed; a wide screen and about 375px)

- The hub's shortcut, as someone new just through Before we begin: nothing new on the hub at first. Hold Option (Alt) on its own for a second and a small grey row appears under "Welcome, [name]": "Open a section (demo only)", a drop-down and a small "Complete what it needs". At about 375px, press and hold "Welcome, [name]" for a second instead: the same row appears, wrapping if it must, nothing scrolling sideways and no text selected or menu opened. Another key, a click or letting go early shows nothing; once shown, it stays until the page is left.
- The drop-down lists each section the hub shows "Locked", by number ("Section 2" to "Section 6"), and nothing open, Walk with a coach and Five trusted voices never.
- Choose "Section 3" and press: back on the hub with no message. Section 1 is "Complete"; Walk with a coach says "Link issued" for "Alex (demo)"; Five trusted voices lists "Demo voice 1" to "Demo voice 3", with no email address, and nobody answered; Section 3 is the next step; Section 2 is still "Locked", waiting on answers. Section 1's results open straight away, with no "Which is more true of you?" left to answer. Revealed again, the drop-down lists Section 2 and Sections 4 to 6.
- The walk-through to Section 4: choose "Section 4". Sections 1 to 3 are "Complete", Walk with a coach says "Accepted", Five trusted voices has three answered, and Section 4 is the next step and opens. "How others see you" opens the comparison with its numbers, marked as illustrative, with no "Compare" press left to make. The server's output shows no email sent.
- The walk-through to the letter: as someone new, choose "Section 6". Sections 1 to 5 are "Complete" and Section 6 opens, its letter and questions empty, to be done by hand; sealing it works as usual.
- Someone who has started: sort the cards yourself, choose a coach ("Sam"), add one person and answer as them in a private window, then choose "Section 6". Your results, Sam and the person are as they were; Sam's card says "Accepted" (their link was made again, so the copy you had no longer works); two "Demo voice" people are added and answered; there is no "Alex (demo)".
- An observer's demo profiles: in a private window, start from a link to rate the participant. Nothing new below the sort at first; hold Option (Alt), or at about 375px press and hold "Answering for [name]", and a small grey row appears below the sort: "Load a demo profile (demo only)", a drop-down of the five profiles by their summaries, and "Load this profile". Loading one (the address ends `?profile=…`) opens the sort on "All 72 sorted!" with its send button; nothing reaches the participant until "Send my evaluation →" is pressed, which thanks the observer as usual. Its row on Five trusted voices then counts as answered.
- The made-up address: the homepage has, just below the amber "Demo" notice under "Begin your journey", a smaller amber line, "Want to sign up for this demo with a fake email address? Use one ending @example.com, such as …@example.com.", a lower-case first name and two digits that change on each reload. The sign-up page has the same line just below its notice; the sign-in page has none. At about 375px the line wraps within the notice's width and nothing scrolls sideways. With `DJANGO_DEBUG` on and no demo notice, the line shows alone.
- With `DJANGO_DEBUG` off and no demo notice: no hidden row on the hub or below an observer's sort, and no address line on the homepage or the sign-up page; an observer's `?profile=flat` shows a full deck.

## Deacon in text, deacon beside its line (fix-27; load the faithful port again first)

- The faithful port only: beside the lines, deacon stays in lower case, as the prototype wrote it: the results page's APEST(d) profile, the comparison's rows and a coach's link all read "deacon".
- Wherever text names it, it is "Deacon": the heading over its item scores under "Show item scores", and a largest-gaps card on the comparison that names it ("Deacon (APEST(d))"; `seed_observers`, until deacon is among the largest gaps). Same at phone width.

## The gifts' everyday names (30 Oct; load Whatever You Do again first)

- The results page (a fresh participant): the first profile is "✨ Your Contribution Profile", its subtitle "The kind of difference you tend to make among the people around you. Based on Ephesians 4:11–13." Its six gifts read Pioneer, Awakener, Persuader, Nurturer, Explainer and Helper, each with the two-round prototype's description under its name, and none of Apostle, Prophet, Evangelist, Shepherd, Teacher, deacon or APEST(d) anywhere on the page, "Show item scores" included. PEP is as before.
- The same names, Helper with a capital, beside the lines and in sentences: the tie-break boxes (`seed_tie_break --profile tied-apest --answers behind` reads "Persuader now sits on top, in place of Helper, after your answers to “Which is more true of you?”."), the leaders under "The results should then show:" in the "Demo profile" guide and in `seed_tie_break`'s output, the comparison's rows, a largest-gaps card ("Helper (Contribution Profile)"; `seed_observers`), and a coach's link.
- The tie-break's quiet label is still "Your role among people".
- A result scored against a pathway version loaded before this change still reads the old names everywhere, as before. Same at phone width.

## Section 4 waits on the coach (A1-64, Section 3 until ticket 87; migrate, load both pathways again, and use a participant started after that)

- With the sections Section 4 requires unfinished and the coach not yet accepted, the hub's note on Section 4's "Locked" (ticket 97) reads "Opens once you've completed {those sections}, and your coach has accepted.", such as "Sections 1, 2 and 3" (the wording of ticket 79). Finish them: it reads "Opens once your coach has accepted. If they decline, choose someone else." Section 4 shows "Locked" on the hub and in the sidebar, with no link, and typing `/sections/calling/` leads back to the hub.
- From the coach page, open the coach's link in a private window and decline: Section 4 stays locked. Reissue the link and accept: Section 4 opens on the hub and in the sidebar.
- Then revoke or reissue the coach's link, or choose another coach: Section 4 stays open.
- On the faithful port, its Section 3 opens as before, with no coach. Same at phone width: the longer note, opened from "Locked", wraps within the screen, nothing scrolls sideways.

## Refusals without JavaScript (ticket 71; JavaScript switched off in the browser's developer tools)

- A page left open after collection froze: open the list's page from the hub's Five trusted voices card in one tab, freeze collection in another (press "Compare with how others see you →" with three answered, and confirm), then in the first tab type a name and email in the empty row and press "Get link", or press "Issue link" beside someone. Each shows the list's page again in the participant's dark frame, with "You've seen your results, so no more answers are added. You can't add anyone…" at the top of the list, no empty row and no "Issue link"; nobody is added and no link is shown.
- A section not open yet: open a page of a section that another section's completion opens, then in another tab press "Mark as not complete" on that other section, so the first is locked again. In the first tab type an answer and press Enter (or the page's "Save"), or press a coach checklist button where the page has one: a page in the participant's dark frame with "← Back to the hub", "Not saved" and "This is not open yet."; the link leads to the hub, and the hub shows nothing saved from that press.
- The coach's box on the comparison (fix-2): with the box showing, have the coach's link revoked in another tab, then tick the box and press "Save". The comparison comes back in the participant's frame with "Not saved. Your coach can see this only once they have accepted and you have seen your comparison." above the coach's part, and nothing shared.
- The demo retake page (fix-2; a demo system): choose a starting profile and a way of answering that do not fit and press the button. The retake page comes back in the participant's frame with "Not saved. …" and why above the choices; nothing is cleared. (A tie-break pair refuses only a form changed by hand, which the tests cover; it comes back on the pair the same way.)
- With JavaScript on, the same presses show only the short "Not saved. …" line beside what was pressed, as before.
- Phone width: the refusal page and the list's page fit with no sideways scroll.

## More than five trusted voices (ticket 70; rebuild the frontend and load the pathway again, then start a new participant)

- Five trusted voices' page: below the five rows, "Five is a good number, but you can add more." and an "Add another person" button, from the start, before any row is filled.
- With JavaScript: type a name in an empty row without pressing "Get link", and change someone listed without waiting for "Saved", then press "Add another person". A sixth, empty row appears below the others marked "Optional", and what you typed in the other rows is still there. Press it again: a seventh. Give the sixth a name and email and press "Get link": the link dialog opens, and the hub's card counts 6 invited.
- Fill all five rows: no sixth row appears until "Add another person" is pressed.
- Without JavaScript (switched off in the browser's developer tools; fix-1, ADR 0020): with two people listed, change the first person's name, type a name and email in the third row and only a name in the fourth, pressing nothing, then press "Add another person". The page comes back at a new sixth row: the first person's new name is saved (reload the hub's list in another tab to see it), the third and fourth rows are as you typed them, and the hub's card still counts 2 invited.
- Still without JavaScript: give the second person an invalid email ("jo@") and press "Add another person": "Not saved. Check the email address." in their row, every row as typed, no new row, and nothing saved (the other tab still shows the old email). Put it right, then press "Get link" in the fourth row (its email still empty): "Not saved" in that row, nothing else saved. Give it an email and press its "Get link": the link shows for that person, now listed third, the second person's corrected email is saved, and what you typed in the other row comes back in the row below them, unsaved; the extra rows are still there. A person's Save saves every person's edit in the same way.
- Typing too long for the cookie (fill several empty rows with very long names and emails, then "Get link" on one): the page comes back with the link and every row as typed. Reload and confirm sending again: the person is listed once, not twice, and no link shows (reissue it from their row).
- Without JavaScript, Enter in a row presses the first row's button (Save, or the first empty row's "Get link"): edits are saved and everything typed comes back. With JavaScript, Enter in an empty row presses that row's own "Get link", and in a person's row saves that row, as before; changing a person still saves on its own as you type, showing "Saved".
- Removing the sixth person takes their row away, back to five.
- Collection frozen (as in ticket 71's check): no sentence and no "Add another person".
- The faithful port's contact list shows "Add another person" below its five rows, with no sentence.
- Phone width: the sentence and the button sit below the rows with no sideways scroll.

## Section 2's reflection waits for the comparison (ticket 68, Section 1's until ticket 87; rebuild the frontend and load both pathways again, then start a new participant)

Changed by ticket 106: Section 2 is locked until three people have answered, so its waits below are seen once it has opened; while it is locked, the next step's "Waiting on answers" button leads to Five trusted voices, and with three its press opens the comparison at once, the warning beside it.

- Section 2, with the sort in and Section 1 finished: the reflection's box shows, faded, with "This opens once you've seen how others see you. That needs at least 3 of the people you invited to answer." as a band at the top of the same bordered box (fix-10). Nothing can be typed in it, and its "Save" (without JavaScript) cannot be pressed.
- Choose a coach and give three people links: the hub's next step is Section 3, not Section 2. Mark Section 3 finished: the next step reads "Waiting on answers" / "Section 2's reflection opens once at least 3 of the people you invited have answered and you've seen how others see you.", with a button to Section 2.
- Have two people answer (their links in private windows), then press "Compare with how others see you →" on Section 2's card: the explanation shows, and the reflection is still faded. The hub still says "Waiting on answers" (sprint-3c-r3-fix-14). Have a third answer: the hub's next step reads "How others see you" / "Enough of the people you invited have answered. See how they see you, then carry on with Section 2.", with "Compare with how others see you →", which leads through "Before you look". Press it again, confirming: back on Section 2 the reflection can be written, and saves. The hub's next step is Section 2 again, under its title "How others see you".
- Have one of the three withdraw (collection unfreezes): the reflection still saves.
- The faithful port's reflection can be written as soon as the sort is in, as before.
- Phone width: the message wraps above the box with no sideways scroll.

## The hub while Section 4 waits on the coach (ticket 65, Section 3 until ticket 87; rebuild the frontend, load both pathways again, and use a participant started after that)

- Walk with a coach card, with no coach chosen: a small light "Choose your coach" pill under its sentence, at its own width, leading to the coach page ("Manage" until ticket 95). Choose a coach: "See your coach". Since ticket 95 the card has no line of what Section 4 waits for, in any state below; its bold lead and sentence stay.
- Five trusted voices card: its "Invite people" is the same small pill, at its own width rather than across the card.
- Finish Sections 1, 2 and 3 with the coach's link unanswered: the next-step panel reads "Waiting on your coach to respond" / "Section 4 opens once {coach} has accepted.", with a "Your coach" button to the coach page, in place of "Nothing is waiting for you right now."
- Decline from the coach's link in a private window: the panel reads "{coach} has said no" / "Choose someone else to walk with you. Section 4 opens once they accept.", and the card's tag "Declined". Revoke the link, or remove the coach: "Choose a coach" / "Section 4 opens once your coach has accepted.".
- Issue a link again and accept: Section 4 is the next step.
- The faithful port's hub, which has no coach and no side cards: its next step is as before.
- Phone width: both cards' pills stay small and on one line, the cards below the list with no sideways scroll; the panel's button sits under its sentence.

## How others see you on the hub (ticket 67b; rebuild the frontend, load the pathway again, and use a participant started after that)

Changed by ticket 106: the row is locked with Section 2 until three have answered; with three, until the comparison is looked at, the row's title and the card's pill open Section 2 at its card, where the warning sits beside the press, which opens the comparison at once. Once it is looked at they press as below.

- Before the sort is in, the hub lists no "How others see you" row within Section 2, and the Five trusted voices card has only "Invite people".
- Once the sort is in, while Section 2 is locked: within Section 2, the first line under its title, a row "How others see you" whose title is plain text, no link or button, and whose pill is "Locked", showing Section 2's own lock note on hover, focus or a tap; the Five trusted voices card has only "Invite people", even with three answered (fix-19).
- Once Section 1 is finished: within Section 2, "Your gifts, seen together", the first line under its title, a row "How others see you" with its status as the row's tag (ticket 87; it followed the Strengths evaluation within Section 1 before); on the Five trusted voices card, from three answered, beside "Invite people", a small ringed "How others see you →" pill, with no status after it (ticket 81: the card's meter and tag say it; below three it is not there, fix-3). The row reads the same as Section 2's card: "2 of 3 answered" with two answered of three with links (ticket 81), "Ready to view" with three, "Viewed" once confirmed.
- With three answered, pressing the row's title, and pressing the card's pill, each open "Before you look", exactly as Section 2's card and the results page do; "← Back to the hub" leads to the hub and changes nothing. With fewer than three, the row's title opens the comparison's waiting page (fix-16; Five trusted voices under fix-3).
- With JavaScript turned off, both still open "Before you look", and confirming opens the comparison.
- Once confirmed (collection frozen): the voices card still reads "You've seen your results, so no more answers are added." under its tag, and its pill still opens the comparison, with nothing asked.
- Keyboard only: Tab reaches the row's title and the card's pill, each with visible focus, and Enter presses it. Screen reader: each reads as a button from three answered, and the row's title as a link below three (fix-16).
- The faithful port's hub has no such row and no side cards.
- Phone width: the row stays one line high beside its tag, as the Strengths evaluation's does; on the card, "Invite people" and the comparison's pill share a line where they fit, the status wrapping under them, with no sideways scroll.

## Before we begin once only (ticket 69; load both pathways again, then a participant started after that)

- *Whatever You Do*: a new participant is taken through Before we begin's two pages, as before. Once "Continue →" on the ratings page completes it, the hub neither lists Before we begin nor counts it ("0 of 6 sections complete", ticket 87), and nor does the sidebar.
- Typing `/sections/onboarding/` or `/sections/onboarding/pages/2/` in the address bar lands on the hub. So does pressing Back to a ratings page left open from before completing and changing a rating, with JavaScript on and off; the reason and ratings stay as they were.
- An organisation's admin sees the same count for that member as the participant's hub shows.
- The faithful port: once Before we begin is complete it is still listed on the hub and in the sidebar, and its pages open as before.
- Phone width: the hub and the sidebar list the sections as above, with no sideways scroll.

## Section 2 opens on the Strengths evaluation (ticket 66)

Superseded by ticket 87: the section it opened, "The shape of your life", is Section 3, and requires Section 1, which is finished on the strengths evaluation alone. See "Ticket 87: Six sections" below.

### Ticket 79: A locked section's note says what to do

Load *Whatever You Do* again, then start a new participant (the notes come from the pathway version a participant started on); reload the page for the rebuilt frontend.

- With Before we begin done and nothing else, the hub's notes read (numbers since ticket 87): Section 2 "Opens once you've completed Section 1." ("…Section 1, and enough of the people you invited have answered." since ticket 106; "…Section 1, and at least 3 people you invite have answered." since the hand check of 18 Nov); Section 3 "Opens once you've completed Section 1, sent a coach their link in *Walk with a coach* and added at least 3 people in *Five trusted voices*."; Section 4 "Opens once you've completed Sections 1, 2 and 3, and your coach has accepted."; Section 5 "Opens once you've completed Section 4."; the letter "Opens once you've completed Section 5.". The titles are in italics, in the grey of the rest of the note.
- Choose a coach and send their link: Section 3's note drops the coach's part, and drops each other part as it is done.
- Section 1's button reads "I've finished Section 1", as Sections 2–5's read for theirs.
- In the faithful port, before Section 1's reading is confirmed, the Strengths assessment's note reads "Opens from *How you've been designed*, once you've read the passages.", the title in italics. *Whatever You Do*'s opens with Section 1 (ticket 87).
- The faithful port's notes read as before ("Opens once you've finished …"), with the titles now in italics.
- The sidebar ("Your pathway") shows no notes as lines, only each entry's status and title; a locked entry's note opens from its "Locked" (ticket 97). Open it, then click anywhere outside it: it closes. Open it again and press Escape: it closes and the focus is on "Your pathway". A click inside it, on a status or between entries, leaves it open.
- Phone width: the longest notes, opened from "Locked" (ticket 97), wrap within the screen, italics and all, with no sideways scroll; the sidebar closes on a tap outside it.

### Ticket 80: The sidebar opens on the right and lists what the hub lists

Reload the page for the rebuilt frontend; no new participant is needed.

- At a wide screen, "Your pathway" opens a panel down the right-hand side of the page, under the header, its right edge at the header's, all inside the window.
- Every entry has its status above its title (bar *Whatever You Do*'s Strengths evaluation since ticket 106, Section 1's saying it), in small capitals on a grey pill, short titles and long ones alike; "How others see you" fits on one line.
- The next step's entry has a pale green background; its status pill is green only if it is under way, as the hub's, and "Not started" stays grey with its black outline (fix-6); the page you are on has a deep green edge.
- Beside the hub, the panel lists the same entries in the same order with the same statuses and locks: the sections, the Strengths evaluation within Section 1, then, below a rule and each as a small outlined card, Walk with a coach and Five trusted voices, Five trusted voices with its card's tag ("2 more needed", "Links issued" …).
- Once the sort is in, "How others see you" is listed within Section 2 (ticket 87), "Locked" with Section 2's lock note and no link while Section 2 is locked (fix-19), and once Section 1 is finished with the hub row's status ("0 of 3 answered"). Pressing it does what the hub's row does: with the minimum in and not yet confirmed, it asks before collection freezes (since ticket 106, it opens Section 2 at its card); below it, it opens the comparison's waiting page (fix-16).
- Regression: the links below are as before, named since ticket 109 as the hub names the pages they open: "Your results" once the sort is in, "How others see you" once the sort is in and, in *Whatever You Do*, Section 2 is open (fix-19; since ticket 106 that needs three answers as well as Section 1 finished), "Five trusted voices", and "Walk with a coach". In the faithful port: "Your results", "How others experience you" and "Invite others to assess you".
- Phone width: the panel spans the header's width with no sideways scroll, and long titles wrap under their statuses.

### Ticket 81: How many more answers, or people, are needed

Changed by ticket 106: Section 2, its card and its row are locked until three have answered, so their counts below three show only after a withdrawal once Section 2 has opened.

Load *Whatever You Do* again, and start a new participant for the regression line: its `{min}` wording comes from the version loaded now. The other lines work with any participant.

- Once the sort is in, with three people given links and two answered: Section 2's "How others see you" card and the hub's row each read "2 of 3 answered"; with one answered, "1 of 3 answered"; with three, "Ready to view". With fewer than three given links, each reads how many more are needed instead (fix-3).
- On the Five trusted voices card, from three answered, the ringed "How others see you →" pill beside "Invite people" has no status after it, ready or viewed; the pill itself is there and presses as before. Below three it is not there (fix-3).
- With Five trusted voices complete (three people with links), revoke one link on its page: the card's tag reads "1 more needed", with "You'll see how others see you once 3 people have answered." under it while fewer than three have answered. The hub's header count of sections complete is unchanged, and Section 3 stays open if it had opened.
- Regression: Section 3's note still says "added at least 3 people in *Five trusted voices*". (Since ticket 83, Five trusted voices' page no longer lists "Add at least 3 people." under its people.)

### Ticket 85: The new words (load the pathway again, and use a participant started after that)

- Click through the homepage, the hub, Section 1, the strengths evaluation, its results, the comparison, Walk with a coach and the coach's link page, Sections 2 to 5, and an observer's link as an observer: nowhere does a page say "assessment" or "self-assessment", or "workbook" for the course. "Workbook" appears only where a section's printable PDF is named.
- Section 1's card reads "Open the strengths evaluation →" (ticket 87) and, once the sort is in (and, since the hand check of 18 Nov, every tie-break pair answered or skipped), "You've completed the strengths evaluation. You can review your results any time."; the hub, the sidebar and the section's own page title it "Strengths evaluation". Mid-sentence it is lower case.
- The comparison's description reads "Comparing your strengths evaluation with…", and as the coach sees it "Comparing {name}'s strengths evaluation with…".
- The coach brief says "…believe what the strengths evaluation is telling them…" and "Do not treat the strengths evaluation as a verdict." The coach's link page says "{name} finishes the strengths evaluation and sends it to you."
- As an observer: "You can send your evaluation now, or fine-tune…", "Send my evaluation →", "Your evaluation has been sent." and, from a second tab, "Your evaluation has already been sent."
- Section 3's last paragraph (the PDF section; Section 2 until ticket 87) reads "…provide their evaluations of you – don’t let that stop you making progress on your journey."
- The consent page and "What group admins see" say "strengths evaluation results". The homepage reads "A guided journey…", "A calling journey for every season of life", the pillar "Journey" and "How it works"; the retake link reads "Retake the strengths evaluation (demo only)".
- Phone width: nothing wraps badly or overflows with the longer words (the button "Open the strengths evaluation →", the observer's "Send my evaluation →"). Rebuild the frontend first.

### Ticket 87: Six sections

Load *Whatever You Do* again, then start a new participant: one started before keeps the five sections of the version they began on.

Changed by ticket 106: Section 2 also waits on three of the people invited answering ("Opens once you've completed Section 1, and enough of the people you invited have answered.", and since the hand check of 18 Nov "…, and at least 3 people you invite have answered."), and Section 1's page offers "I've finished Section 1" only once the sort is in, so there is nothing to refuse before then.

- The hub lists "01 How you've been designed – your strengths", with the Strengths evaluation within it, "02 Your gifts, seen together", "03 The shape of your life", "04 Putting your calling into words", "05 Growth plan" and "06 A letter to your future self"; the header reads "0 of 6 sections complete", and choosing a coach or giving three people links leaves it at 0.
- Section 1: "Scripture on gifts" over the three passages, with no "I've read these passages…" button; then "This section uses the strengths evaluation, where you sort and rate your strengths across 36 areas. …" and the Strengths evaluation card, whose "Open the strengths evaluation →" works at once. On the hub the Strengths evaluation is open from the start, with no lock note. "I've finished Section 1", pressed before the sort is in, is refused with "Complete the strengths evaluation to continue." (ticket 83); once the sort is in, it finishes the section, with nobody invited. Section 1 shows "In progress" on the hub once the sort is begun.
- Section 2, locked until then with "Opens once you've completed Section 1.", holds the "How others see you" card and then the reflection, "Having completed the strengths evaluation, read the passages on gifts and seen how others see you, summarise: …", faded until the comparison is seen; "I've finished Section 2" waits on the reflection. On the hub, its "How others see you" row sits within Section 2. With the comparison seen and the reflection unwritten, the hub's next step is "Your gifts, seen together".
- Section 3 opens once Section 1 is finished and both side cards are complete, without Section 2; its paragraphs read "Section three, to work through on paper…" and "Sections three to five make up the middle of the course…", its buttons "Download Section 3 (PDF)" and "I've finished Section 3". Section 4's read "Section four, …, and Section 5 opens.", "Download Section 4 (PDF)" and "I've finished Section 4"; Section 5's "Section five, …, and Section 6, a letter to your future self, opens.", "Download Section 5 (PDF)" and "I've finished Section 5". The PDFs themselves still say Sections 2 to 4.
- The coach waits name Section 4: with Sections 1–3 done, "Section 4 opens once {coach} has accepted."; with Section 3 done and Section 2 not, "Waiting on answers" / "Section 2's reflection opens once at least 3 of the people you invited have answered and you've seen how others see you."
- Five trusted voices' sentence reads "Invite people who know you well. Their answers sit beside your own strengths evaluation, combined so you never see whose is whose."
- An organisation's admin sees the member's count out of 6.
- The faithful port is unchanged: its reading still has its confirm button, and its hub counts every section listed.
- Phone width: the hub's six rows, Section 2's row within it, and Section 1's passages fit with no sideways scroll.

## Signposts under their new names (ticket 75; a database holding a participant started before 75, from a pathway version loaded before it)

- That participant's Section 1 reads as before: the Strengths evaluation card leads to the strengths evaluation and, once the sort is in, reads "View my results →"; what it held back is still held back until then; the "How others see you" card shows its status, and reads "Viewed" once confirmed.
- A participant started after loading the pathway again sees the same.
- Loading a pathway file that still says `section_link` or `comparison_link` (`python manage.py load_pathway`, on a copy of the file with one type changed back) is refused, and nothing is loaded.

## The coherence walk on staging (ticket 54)

A walk through the whole app on staging, after a sprint's changes, to see it hangs together. Staging sends real email through Mailjet; the steps that do are marked. Server commands run on the host over ssh, with `k` standing for `sudo k3s kubectl -n whatever-you-do-staging`, and `exec deployment/anville -c web --` before each `python manage.py`.

Before starting: `curl -s https://anville.vabl.dev/healthz` gives the commit staging runs; if it is behind `main`, deploy, then publish `whatever-you-do-faithful-port.json` and, last, `whatever-you-do.json`, since the pathway published last is the one new participants get (`deploy/README.md`). Every participant in the walk is one started after that. Use made-up names and `example.com` addresses, except where a step needs a mailbox or a Google account.

- **The participant**, in a private window: the homepage, "Begin your journey →", sign-up, "About you" (first name, 18 or over and consent, ticket 92), Before we begin's two pages, then the hub, with Before we begin gone from it and from the sidebar ("0 of 6 sections complete", ticket 87). Section 1's Strengths evaluation; its results, with "I've finished Section 1" and "Invite people who know you →"; Section 1 finished. Section 2's "How others see you" card inviting people and the reflection faded (since ticket 106, Section 2 locked until three have answered). A coach chosen and three people given links on Five trusted voices: Section 3 opens without Section 2. Section 3's workbook PDF, in a new tab; marking it finished. Removing one of the three: their link says "This link does not work".
- **The observers**, each link in a private window of its own: the sort about the participant, in the observer's voice, sent after fine-tuning and once without; "Thank you" with only "Withdraw my answers" (below the card since ticket 109). As the participant: "Not enough answers yet" at two, "Ready to view" at three, "Before you look", then the comparison, and the reflection open (since ticket 106, the warning beside the press and no "Before you look").
- **The coach**, Sam's link in a private window: the six promises, "Accept →" refused with one unticked, accepted with all six. As the participant: Section 3 opens once Section 1 is marked complete. "Give my coach access…" ticked and unticked, with Sam's link showing the guide, the results and the comparison, then "What happens next" again.
- **The tie-break**: `seed_tie_break --profile tied-apest --answers behind` prints a made-up participant's address, a sign-in link and the answers to give; its password is `information.`. The results read "Evangelist now sits on top, in place of Deacon…".
- **Password reset** (sends email): sign up at an address you own, sign out, "Forgot your password?". The email arrives with `[TEST]` before its subject and the disclaimer at the top; the new password signs in, the old is refused, and the link fails a second time. An address with no account shows the same page and sends nothing.
- **Google sign-in**, with a second test user listed under Google Cloud's OAuth consent screen, Audience, Test users. "Continue with Google" always shows Google's account chooser (ticket 77). The second test user signs up with no password and no form, straight to "About you" (ticket 93), and signs in again straight away. The password account's address is refused: "There's already an account with this email address, made with a password…", with "Sign in · Forgot your password?" under it, and no account is made.
- **Deleting an account to repeat the demo**: there is no way in the app yet. Find the account's id, then delete it, which takes its answers, observers' answers and Google link with it:

  ```sh
  k exec deployment/anville -c web -- python manage.py shell -c "from django.contrib.auth import get_user_model; [print(u.id, repr(u.username), repr(u.email), u.has_usable_password(), u.socialaccount_set.count()) for u in get_user_model().objects.order_by('-date_joined')[:8]]"
  k exec deployment/anville -c web -- python manage.py shell -c "from django.contrib.auth import get_user_model; u = get_user_model().objects.get(id=<ID>); print(repr(u.username), u.is_superuser); print(u.delete())"
  ```

  "Continue with Google" with the same account then goes straight in to "About you", as for someone new.
- **A withdrawn participant's links**: with Sam's link and an unused observer's link open, withdraw consent; both refuse as a wrong link does, naming nobody, and the observer's withdrawal page still opens. Agreeing again restores both.
- **An error page**: `/observe/made-up-token/nothing-here/` shows "Page not found" in the site's styles. Delete the `csrftoken` cookie on sign in (in the console, `document.cookie = "csrftoken=; Max-Age=0; path=/; secure"`), then send the form: "This page was out of date".

Walked at a wide screen on 22 Oct 2026, with staging on `56924e5`; each passed, with findings still to fix. Phone width is still to walk.

### Ticket 89: Status pills (load the pathway again, and use a participant started after that; both pathways; at phone width too)

- The hub: "Not started" rows show the grey with a black outline (fix-6: even as the next step, never green), "Complete" rows a lime pill (fix-6: not deep green), "In progress" the same black text and outline (fix-15: not lime, even as the next step), and "Locked" the grey with grey text and a grey outline (fix-12), in the same place at the right of its row as the others, so the pills' right edges line up (see Fix-6 for the parts' rows).
- The side cards (Five trusted voices, Walk with a coach) use the same looks for the same states; on the dark Five trusted voices card the outline and the grey are light.
- The sidebar's chips read the same, above each title.
- Inside Section 1: the Strengths evaluation card shows no pill, before the sort or after; once the sort is in it is edged in lime with a light lime tint (fix-6), with its finished line and "View my results →". Section 2's "How others see you" card shows its status as plain small text, not a pill.
- Nothing inside any section carries a pill. At phone width, no pill overflows its row or the card.

### Fix-6: Status pills' colours, the pills' right edge and the hub's rows as links (rebuild the frontend; load the pathway again and use a participant started after that; phone width too)

- "Not started" is the grey with a black outline wherever it shows: the hub's rows (also when it is the next step, where it was green), the side cards, the sidebar's chips (also on the next step's entry). On the dark Five trusted voices card it is a pale fill with a light outline.
- "Complete" is lime (the green of the "next step" tag, dark text), not the deep green, on the hub's rows, the side cards and the sidebar's chips.
- A complete section's signpost inside a section (Section 1's Strengths evaluation card once the sort is in) has a lime edge and a light lime tint, not the deep green.
- So does Section 2's "How others see you" card once its status reads "Viewed" (fix-9), and not before: "2 of 3 answered" and "Ready to view" keep the gold card. An observer withdrawing after "Viewed" leaves it lime.
- On the hub every row's pill ends at the same right edge: the sections' pills, and the pills beside "Strengths evaluation" under "How you've been designed" (the faithful port's since ticket 106), beside "How others see you", and "Locked" on a locked row, are all in one line down the page. Check at phone width too, where the titles narrow but the pills still line up.
- An open hub row is one link: hover it anywhere (not only its title) for a faint warm neutral wash (not green) and its arrow darkening and nudging a few pixels right (still with reduced motion on), and a click anywhere on it leads to its section. A part's row within a section is its own link, and hovering it washes only it, not its section. Tab through the hub: each open row takes one stop. A locked row has no link and no arrow; its "Locked" button still shows its note on hover or focus. Tapping a locked row opens nothing. The comparison's row ("How others see you") is one too, from fix-23 (see Fix-23 above).

### Fix-12: Locked pills' grey (rebuild the frontend; load the pathway again and use a participant started after that; phone width too)

- "Locked" has grey text and a grey outline on the pale grey fill, and "Not started" keeps black text and a black outline on the same fill, so the two read apart. Look at both together on the hub (a locked section beside an open one that is not started), in a part's row, on the side cards, and in the sidebar's chips.
- On the dark Five trusted voices card a locked pill is a pale fill with a dimmer light text and outline than "Not started" has.
- A locked row's "Locked" is still a button: hover or focus it for its note, and tap it at phone width. Its keyboard focus ring still shows.
- The comparison's row (hub and sidebar) and Five trusted voices' card follow the same rule by what the pill says. Grey text and outline: "Locked", and any count of people still needed ("3 more needed", "2 of 3 answered"), including the comparison row below the minimum even after "Viewed" (it then shows its count). Black text and outline: "Not started", "Ready to view" ("In progress" joined them in fix-15). Unchanged: "Complete" and "Viewed" (lime). The coach's "Link issued", "Declined" and "Withdrawn" are grey (fix-18, fix-20) and "Accepted" lime (fix-20). Walk the voices card through "N more needed", "Links issued", "Some answers received", "All answers received" and "Enough answers received" (the last four follow Fix-17's rule below), on the dark card too.

### Fix-13: "Viewed" pill lime (rebuild the frontend; phone width too)

- The comparison row's "Viewed" pill, on the hub and in the sidebar, is lime (green fill, dark green text) like "Complete", not grey. If an observer then withdraws, leaving fewer than the minimum, the row shows its count ("2 of 3 answered") in grey, as fix-12 made it.

### Fix-15: "In progress" pill black (rebuild the frontend; phone width too)

- "In progress" has black text and a black outline on the pale grey fill, exactly like "Not started" and "Ready to view", whether or not it is the next step: the hub's rows and part rows, the side cards, the sidebar's chips, and on the dark Five trusted voices card the same light equivalent as "Not started". It is never lime. Lime is only "Complete" and "Viewed"; grey text and outline mean locked or waiting; black means open.
- Use a participant with one section begun and that section the next step: its hub row and sidebar chip are black, not lime.

### Fix-17: Section 2 renamed, and Five trusted voices' pills by the pill rule (rebuild the frontend; load the pathway again; phone width too)

- *Whatever You Do*'s Section 2 is "Your gifts, seen together" on the hub (as "02 Your gifts, seen together"), in the sidebar, on its own page's heading, in its lock note and next-step wording, and on the comparison's "← Back to Your gifts, seen together". The comparison row under Section 1 and Section 2's card still read "How others see you". The faithful port's titles are unchanged.
- The Five trusted voices card (hub and sidebar), with the sort in: "Links issued" and "Some answers received" have black text and outline on the pale grey, whether or not it is the next step; "Enough answers received" and "All answers received" are lime, next step or not. On the dark hub card, the black ones show the light equivalent of "Not started", the lime ones lime. "N more needed" stays grey. Lime means done, black open, grey locked or waiting.

### Ticket 90: Even line lengths (rebuild the frontend first; a current Chrome, Edge, Safari or Firefox; phone width too; no pathway reload needed)

- The homepage, the hub, a section page, the results, the comparison and an observer's page: every heading, lede and short centred line (the hero, "Sort your strengths", the signposts, the demo strip) breaks into lines of near-equal length, never a long line over a short one.
- Paragraphs never end on a single word; narrow the window to see several widths.
- In a browser without `text-wrap` (an older one, or the property switched off in the developer tools), the same text wraps as it did before and nothing is cut off or overlapping.

### Ticket 95: The hub's cards and next steps

Rebuild the frontend, load *Whatever You Do* again and start a new participant: the card's wording and Section 1's next step come from the version loaded now.

- Walk with a coach's card: in bold, "A coach helps you test what you're discovering with someone who knows you and your faith.", then "You'll need one before the later sections open.", and a small light "Choose your coach" pill to the coach page. Once a coach is chosen, "See your coach"; remove the coach and it is "Choose your coach" again. No line about Section 4 shows on the card, unanswered, declined or accepted.
- Five trusted voices' card: its button reads "Invite people", the same small shape as the coach card's, white on the dark card rather than green, leading to its page. From three answered, the ringed "How others see you →" sits beside it.
- With Before we begin done, the next step reads "Start with your gifts." and "Start with the strengths evaluation, which takes about 7 minutes." (ticket 109)
- Below the sections only "Your consent" shows; there is no "Your groups".
- Section 1's page: clear room between the strengths evaluation card's words and its "Open the strengths evaluation →", and more room above "I've finished Section 1" below the card (there once the sort is in, ticket 106).
- With Section 1 done and both side cards complete, the next step is "The shape of your life" with one button, "Begin", which opens Section 3. There, its three paragraphs read apart from one another, then "Download Section 3 (PDF) (opens in a new tab)" set below them, then "I've finished Section 3" beneath the line.
- Open "Your pathway": each side card's status there matches its card's tag on the hub, after choosing a coach, after the coach declines, and with one, three and then fewer people with links.
- Phone width: both cards' buttons stay small, on one line, with no sideways scroll; Section 3's paragraphs, PDF button and finish read in order.

### Ticket 101: Photos and the new video (rebuild the frontend first; wide screen and about 375px; no pathway reload needed, but start a participant afterwards for the wizard)

- The homepage's hero plays the new landscape video, a field of wheat with a woman walking through it, muted and looping. Block `hero-landscape.mp4` (DevTools, Network, "Block request URL") and reload: its poster shows in its place, as it does before it plays. Switch JavaScript off: the poster shows.
- "For churches" shows the photo of people sitting with Bibles and notebooks open, its foot level with the text's. At phone width it sits above the text.
- A new participant's wizard shows a different photo on each page: the figure facing the sun on "About you", the grass on the reason, the woman in the wheat on the ratings (the musicians in the wheat since sprint-3d-r1-fix-5). Each fills the panel with no bare strip beneath it, the verse readable on it. At phone width the photo sits above the form.
- The hub's side cards, Walk with a coach and Five trusted voices, have no photo: Walk with a coach is a light card as before, Five trusted voices the plain dark one (fix-5 took ticket 101's photos off them).
- `/credits/` (the pathway loaded has courtesy credits on, as *Whatever You Do* does) lists, after "Photographs", "Video and photographs on the site": "Video of a woman running through a field of wheat, by Marian Croitoru on Pexels, Pexels License." ("Video by Marian Croitoru from Pexels" before sprint-3d-r1-fix-5), "Pexels" linking to the video's page, then the churches photo's credit and one line for each other photo; "Photograph of grass, by Oliver Pacas on Unsplash, Unsplash License." shows once, not twice.

### sprint-3c-r3-fix-5: the hub's next-step photo (rebuild the frontend first; wide screen and about 375px; no pathway reload needed)

- The hub's "Your next step" card has a photo behind it in every state (each state's own photo is listed under sprint-3c-r3-fix-8 below): a section next, a section carried on, "Waiting on answers", the coach's wait and "Nothing is waiting for you right now."; its label, heading, sentence and button stay light and readable over it. With JavaScript off too.
- Where the pathway names a photo for the next section, that photo covers the hills, as before.
- Walk with a coach and Five trusted voices show their photos as the next step too (see sprint-3c-r3-fix-12 below).
- `/credits/` lists "Photograph of misty hills at sunrise, by Alexander Philipp on Unsplash, Unsplash License." among the site's photographs.

### sprint-3c-r3-fix-8: the hub's next-step photos (rebuild the frontend first; wide screen and about 375px; no pathway reload needed)

- Each state of the hub's "Your next step" card has its own photo, and none appears on two of them: Section 1 ("How you've been designed") keeps the pathway's grass photo, over the potter's hands; Section 2 the woman looking out over wheat; "The shape of your life" the woman walking at sunset; "Putting your calling into words" the carpenter; "Growth plan" the figure facing the sun; "A letter to your future self" the notebook and coffee; "Waiting on answers" and Five trusted voices as the next step the church gathering with Bibles open (fix-12; it was the row of friends); the coach's wait and Walk with a coach as the next step the two friends beside a lake (the coach card's old photo); "Nothing is waiting for you right now." the misty hills. Photos are one per subject, so the two pairs match and no other two differ. Walk through as many as you can reach; the words stay light and readable on each, the carpenter's portrait too.
- `/credits/` lists a line for each of these photos, among "Video and photographs on the site", including "Photograph of two friends talking beside a lake, by Aarón Blanco Tejedor on Unsplash, Unsplash License.", "Photograph of hands shaping clay, by Alex Jones on Unsplash, Unsplash License.", "Photograph of a carpenter planing wood, by Minh Đức on Unsplash, Unsplash License.", "Photograph of an open Bible on a jetty at sunrise, by Aaron Burden on Unsplash, Unsplash License." and "Photograph of a woman in a summer dress looking out over a field of wheat, by Hannah Skelly on Unsplash, Unsplash License." (Klara Kulikova's until sprint-3d-r1-fix-5 found the two photographers swapped); and one each for the homepage hero's photo ("…a woman in a sunhat walking through a field at sunset…") and the four calling photos (teacher, mother and baby, pastor, student). The developer confirms the sources.

### sprint-3c-r3-fix-12: the hub's row hover, subject photos and first card (rebuild the frontend first; wide screen and about 375px; load the pathway again, then start a new participant)

- Hover a hub row (a section, a part, the comparison's row): a faint warm neutral wash, no green; the arrow darkens and moves a few pixels right. With reduced motion on, the arrow darkens but does not move. A locked row does nothing.
- The next-step card: Walk with a coach next, and the coach's wait, show the same photo (two friends beside a lake); Five trusted voices next, and "Waiting on answers", show the same (the church gathering). The row of friends no longer shows on the hub.
- Finish onboarding and land on the hub: Section 1's card shows the plain dark ground, never the potter's hands, until the grass photo loads (throttle the network in the browser's tools to see it).

### sprint-3c-r3-fix-14: the hub's next step once answers are in (no rebuild or pathway reload needed; wide screen and about 375px)

- Sections 1 and 3 finished, a coach chosen, three people given links, two answered: the next step reads "Waiting on answers" with a button to Section 2, as before (to Five trusted voices since ticket 106, Section 2 being locked).
- A third answers (a private window): the next step reads "How others see you" / "Enough of the people you invited have answered. See how they see you, then carry on with Section 2.", with a green "Compare with how others see you →" over the church-gathering photo. Pressing it shows "Before you look"; confirming opens the comparison with its numbers (since ticket 106 the warning is under the button, which opens the comparison at once). Without JavaScript too.
- With Section 3 not yet finished and three answered, Section 3 stays the next step.
- Phone width: the sentence wraps and the button fits with no sideways scroll.

### sprint-3c-r3-fix-9: the coach card's link buttons (rebuild needed; wide screen and about 375px; no pathway reload needed)

- On Walk with a coach's waiting card (and the coach page in onboarding), the buttons are "Make a new link" only, with no "Revoke link"; beneath them, "Lost the link? Make a new one; the old one stops working." in small grey type. Before any link is made, the button reads "Get a link for Sam" and the line is absent, and once Sam has accepted or declined it is absent too.
- "Make a new link" shows a new link once, and the old one, opened in a private window, is refused.
- Five trusted voices' rows still show "Revoke link" (the only way to stop a link while keeping the person listed).

### sprint-3c-r3-fix-13: the coach page's buttons (rebuild needed; wide screen and about 375px; no pathway reload needed)

- On "You've chosen Sam", "Sam is your coach" and "Sam isn't able to be your coach", the buttons are one row: "Make a new link", "Choose someone else" and "Remove" (after a decline "Choose someone else" leads), and none reads "Back to the hub". "Lost the link? Make a new one; the old one stops working." sits under the row, on the waiting card only.
- "Your coach has withdrawn" has "Choose someone else" alone, no "Back to the hub".
- "Make a new link" still shows a new link once, with and without JavaScript.

### Screens in "How it works" (rebuild the frontend first; wide screen and about 375px; no pathway reload needed)

- Each tab shows, beside its words, a picture that changes with the tab, fading in: for steps 1, 2 and 5 a small browser window titled with the page it shows (Strengths evaluation, Five trusted voices, A letter to your future self), in place of a photo; for steps 3 and 4 a photograph (ticket 110's checks, above).
- The Strengths evaluation screen looks like the sort page itself: "Round 1 of 2 · What you're good at", "Sort your strengths", a progress bar, "7 of 36" with "Choose the bucket that fits best", one card on its stacked deck, the seven buckets graded red to green with their dots, and "← Less like me" / "More like me →". The bucket labels fit inside their boxes without spilling.
- Five trusted voices: the dark card with its Invited 3 / 5 and Answered 2 / 5 bars, and "How others see you" with "Still need answers from 1 person who knows you". The letter shows "Your letter" and a box with a grey "Dear me," and a blinking caret (still, with reduced motion on).
- Nothing in a screen reacts to the mouse: no hover tint on the buckets, no pointer.
- At about 375px the picture sits above the step's words and nothing runs off its side. With JavaScript blocked, each step in the list shows its picture below its words.
- `/credits/` no longer lists the row of friends.

### Ticket 104: the letter is sealed until a chosen date (rebuild the frontend, `migrate`, load the pathway again; a participant through to Section 6; wide screen and about 375px)

- Section 6 opens with "The task" box: its paragraph, then "Things you might want to include" in the box's small green capitals, and seven bulleted points, each opening in bold before a dash. Then Joshua 4:6b–7 and the twelve-stones line. No "Where you have got to" box and no "Add my…" buttons.
- "The task" ends with "You did Workbooks 1–4 on paper, so keep them beside you as you write." before its list.
- Under "Your letter": "Print" and "Copy text", and under them, with or without JavaScript, "Keep your own copy too: …". Copy text puts the letter on the clipboard ("Copied"). Print shows a print preview of the letter alone, every line of it, however long. With JavaScript blocked, neither button shows.
- Under those, the line "On the next page, answer five questions, then pick the day your letter opens and seal it…" ("Answer the five questions below…" until ticket 107), then, on page 2 since ticket 107, the heading "Where are you now?" in the heading face, over "You answered these same questions at the start…" and the five ratings.
- Above the last button: "Open it on" in the heading face, then the date field, twelve months on, drawn as the site's other fields are (paper, fine border, rounded, a green ring on focus, at least as tall as a fingertip), with the date in words beside it, "Thursday 4 March 2027". The picker goes no earlier than three months on and no later than two years. Change the date: the words follow. Pick a date, then answer a rating: the date and its words stay as picked. Check in Safari and Firefox too, whose fields differ.
- A good press lands back on Section 6 at the letter, which says it is sealed until the day picked, not on the hub.
- Type a date outside the range by hand and press "Save my answers and seal my letter": "Choose a date from … to …." shows beneath it, and nothing else on the page moves. With JavaScript blocked, the page comes back at the button with the same line, and the date as typed.
- Once sealed, the five ratings (on page 2) show their numbers with no "Fixed when you completed this section." under each, sitting closer together than before; the line at the page's end still says the ratings are fixed. The faithful port's fixed ratings keep their note.
- Press it with a good date: the hub. Back on Section 6, the letter's box says only "Your letter is sealed until <date>. On that day it opens here for you to read."; no Print or Copy text; view the page source: the letter's words are nowhere in it. On page 2 the last button is gone, with "You marked this section complete" and "Mark as not complete".
- "Mark as not complete": the box still says sealed, with the same date; page 2's last button reads "I've finished Section 6", with no date beside it.
- To see it open: `python manage.py shell -c "from datetime import date; from engine.models import SealedLetter; SealedLetter.objects.update(opens_on=date.today())"`. Section 6 shows the letter, to read, not in a box to change. Then `python manage.py send_letter_emails` with the participant at an address not at an example domain: "Sent 1 letter email." and the printed email reads "Your letter to your future self is ready", with a sign-in link that leads to Section 6 and none of the letter's words. Run it again: "Sent 0 letter emails."
- The faithful port's letter is unchanged: a plain box, its own task and "Mark complete", no date.

### Ticket 107: The letter and the closing questions on two pages (rebuild the frontend, load the pathway again, and use a participant started after that, through to Section 6; wide screen and about 375px)

- Section 6 says "Page 1 of 2" under its title and holds "The task", Joshua 4:6b–7 and "Your letter", with "Print" and "Copy text", then "On the next page, answer five questions, then pick the day your letter opens and seal it…", and ends in "Save my letter and continue →" alone, the full width, as "Continue →" is elsewhere. No ratings, no date and no seal on it.
- Type a letter and press the button at once, without pausing: page 2 opens. "← Previous page" there lands on the letter, every word as typed. Do the same with JavaScript blocked, never pressing the page's "Save": the same.
- With fewer than 10 characters, the press says "Write your letter (10 characters or more) before sealing it." beneath the button, with JavaScript without the page moving; blocked, the page comes back at the button with the line under it and the letter as typed.
- Page 2: "Page 2 of 2", "Where are you now?", the five ratings, then "Open it on" and its date, and beneath them "← Previous page" beside "Save my answers and seal my letter" (and, without JavaScript, the page's "Save" between them: sprint-3d-r1-fix-6), as ticket 104's checks above. A press with a rating left says "Answer all five to continue" beneath it. Go back, cut the letter short, then forward again (the browser's forward, or the hub's link to Section 6) and press: "Write your letter…" shows as a link, which opens page 1 at the letter.
- A good press lands on page 1 at the sealed letter, its button now "Continue →", which opens page 2: the five ratings fixed, "You marked this section complete" and "Mark as not complete".
- At about 375px: both pages read, the long button wraps rather than running off the screen.
- The faithful port's letter is unchanged: one page, its ratings under the letter, "Mark complete".

### Hand check of 18 Nov (ticket 107): a refused press keeps its line (rebuild the frontend; no pathway reload or new participant needed; a participant on Section 6, the letter not sealed; wide screen and about 375px)

- With JavaScript, on page 1, type a letter of fewer than 10 characters and press "Save my letter and continue →" straight from the box, without clicking anywhere else first: "Write your letter (10 characters or more) before sealing it." shows beneath the button at once and stays, however long you wait. Before, it came and went, or never showed, so the press seemed to do nothing until it was pressed again: the letter saves as the box loses the focus to the press, and that save's answer, coming back before or after the press's, cleared the space beneath the button.
- Do it again a few times, changing the letter each time but keeping it short: the line shows every time, whichever answer comes back first.
- Then type one more character, still short: the line goes within a second, as before, since the letter has changed since the press. Press again: it is back.
- Page 2, with a rating left: "Answer all five to continue" beneath the button; choose the fifth: the line goes.
- Without JavaScript nothing has changed: the page comes back at the button with the line under it.

### sprint-3d-r1-fix-3: The date picked on page 2 is kept (rebuild the frontend; no pathway reload or new participant needed; a participant on Section 6's page 2, the letter not sealed; wide screen and about 375px)

- On page 2, change the date beside "Open it on", then press "← Previous page": page 1 opens at the letter. Press "Save my letter and continue →": page 2 offers the date picked, with its words beside it. With JavaScript blocked: the same.
- With JavaScript, change the date, then leave another way ("← Back to the hub", the sidebar) and come back to page 2: the date picked again. With JavaScript blocked only "← Previous page" keeps it.
- "← Previous page" on page 2 looks as on other sections' later pages: the same outlined pill and size, beneath the date since sprint-3d-r1-fix-6, to the left of the seal, and above it at about 375px if the row wraps. Tab on from the date: the page's "Save" (without JavaScript), the seal, then "← Previous page", as the coach checklist's "Back" comes after its "Continue →". Enter in the date field never presses "← Previous page" or the seal: without JavaScript it presses the page's "Save", which keeps the date and the ratings chosen; with JavaScript, nothing.
- Pick a date, go back and on, and seal: the letter is sealed until the date showing, as ticket 104's checks say. A date typed outside the range by hand, then going back and on: page 2 offers twelve months on again.
- Sign out and back in: page 2 offers twelve months on again, since the date is kept only while signed in.
