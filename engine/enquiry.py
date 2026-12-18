# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../LICENSE.md

"""✨ The homepage's spiritual direction enquiry (tickets 123 and 130): an email the visitor sends from their own
email program, so the site neither sends nor keeps anything.

The address is here and nowhere else, so a more formal one replaces it with this one change. It is never written into
a page: the homepage links to an address of ours, which answers by sending the browser on to the `mailto:`, so a
program reading the page for addresses finds none (the developer, 18 Dec). The email opens with a few words for the
visitor to complete, so the spiritual director knows who is writing, why, and that they come from Whatever You Do
(the content owner, 24–26 Nov)."""

from urllib.parse import quote

from django.http import HttpResponseRedirect

ADDRESS = "Mikegarf@hotmail.com"
SUBJECT = "Referral from Whatever you Do"
BODY = "Hi Mike,\r\n\r\nI found you through Whatever You Do. My name is … I'm asking about spiritual direction because …"


class _OpensAnEmail(HttpResponseRedirect):
    """✨ A redirect Django would refuse, as it sends a browser on only to http, https or ftp unless told otherwise."""

    allowed_schemes = ["mailto"]


def mailto():
    """✨ The `mailto:` address, its subject and opening words filled in. Spaces are %20: an email program would show
    a "+" as it is."""
    return f"mailto:{ADDRESS}?subject={quote(SUBJECT, safe='')}&body={quote(BODY, safe='')}"


def opens_the_email():
    return _OpensAnEmail(mailto())
