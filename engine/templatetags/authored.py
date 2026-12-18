# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ The little an authored passage may mark up where a page offers it (ticket 135): `_words_` for italics, and
`[words](privacy)` or `[words](details)` for a link to the privacy page or to the fuller notice on the same page.
Everything else is plain text, escaped first, so nothing an author or a participant's name holds is read as markup."""

import re

from django import template
from django.urls import reverse
from django.utils.html import escape, linebreaks
from django.utils.safestring import mark_safe

register = template.Library()

ITALICS = re.compile(r"(?<![\w_])_(?=\S)([^_\n]+?)(?<=\S)_(?![\w_])")
LINK = re.compile(r"\[([^\]\n]+)\]\((privacy|details)\)")

# ✨ The fuller notice is a dialog on the same page: the link names it, so with JavaScript it opens as a pop-up
# (main.js, data-opens-dialog) and without, the address's fragment shows it in place (the stylesheet's :target).
DETAILS = "more-details"


def _link(match):
    words, where = match.group(1), match.group(2)
    if where == "privacy":
        return f'<a href="{reverse("privacy")}" target="_blank" rel="noopener">{words}</a>'
    return f'<a href="#{DETAILS}" data-opens-dialog="{DETAILS}">{words}</a>'


@register.filter
def authored(text):
    """✨ An authored passage as paragraphs, with its italics and its two kinds of link."""
    marked = LINK.sub(_link, ITALICS.sub(r"<em>\1</em>", escape(text or "")))
    return mark_safe(linebreaks(marked, autoescape=False))  # noqa: S308  (escaped above, before any markup is added)
