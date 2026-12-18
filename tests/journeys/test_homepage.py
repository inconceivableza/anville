# Copyright (C) New Community Church SE London 2026.
# For licensing information see ../../LICENSE.md

"""✨ The public homepage at the site's root, copied from the prototype (ticket 32a)."""

import json
import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import pytest

from engine import enquiry
from engine.document.blocks import SORT_WORDING
from engine.views import SITE_PHOTO_CREDITS
from tests.journeys.test_coach_checklist import text


def begin_links(page):
    """✨ Where each of the page's "Begin" buttons leads."""
    return re.findall(r'<a\s[^>]*href="([^"]*)"[^>]*>\s*Begin\b', page)


def addresses(page):
    """✨ Every address the page asks the browser to load or follow."""
    return re.findall(r'\b(?:src|href|poster|srcset)="([^"]*)"', page)


def video_tag(page):
    """✨ The hero's opening <video> tag, with its attributes."""
    video = re.search(r"<video\b[^>]*>", page)
    assert video, "no video on the page"
    return video.group(0)


@pytest.mark.django_db
def test_a_visitor_gets_the_homepage_and_begin_leads_to_sign_up(client):
    response = client.get("/")

    assert response.status_code == 200
    assert set(begin_links(response.content.decode())) == {"/accounts/signup/"}


@pytest.mark.django_db
def test_a_signed_in_participant_gets_the_homepage_and_begin_leads_to_the_hub(client, django_user_model):
    client.force_login(django_user_model.objects.create_user(username="sam@example.com", email="sam@example.com"))

    response = client.get("/")

    assert response.status_code == 200
    assert set(begin_links(response.content.decode())) == {"/hub/"}


@pytest.mark.django_db
def test_the_homepages_top_bar_holds_the_logo_alone(client):
    """✨ Ticket 91: no link or button but the logo, which leads to the top of the page."""
    page = client.get("/").content.decode()

    bar = re.search(r'<nav class="nav"[^>]*>(.*?)</nav>', page, re.S)
    assert bar is not None, "no top bar on the page"
    assert re.findall(r'<a\s[^>]*href="([^"]*)"', bar.group(1)) == ["#top"]
    assert "<button" not in bar.group(1)
    assert '<use href="#logo"' in bar.group(1)


@pytest.mark.django_db
def test_the_new_logo_replaces_the_old_mark_and_name_in_the_bar_and_the_footer(client):
    page = client.get("/").content.decode()
    footer = re.search(r"<footer.*?</footer>", page, re.S).group(0)

    assert '<use href="#logo"' in footer
    assert "<b>Whatever You Do</b>" not in footer
    assert "<span>Whatever You Do</span>" not in page


@pytest.mark.django_db
def test_the_homepage_has_no_fixed_bar_and_the_new_logo_shows_in_the_overview_section_too(client):
    """✨ Fix-5: the logo sits in the hero's nav as before ticket 91, and replaces the old mark in the overview."""
    page = client.get("/").content.decode()
    overview = re.search(r'<section class="panel mission".*?</section>', page, re.S).group(0)

    assert 'class="top-bar"' not in page
    assert '<use href="#logo"' in overview
    assert '<use href="#mark"' not in overview
    assert not re.search(r'<symbol id="[^"]*"[a-zA-Z]', page), "an attribute runs into the one before it"


@pytest.mark.django_db
def test_the_hero_no_longer_says_who_it_is_for(client):
    """✨ The content owner's feedback (23 Oct): the "For adults aged 18" line goes; the wizard still asks (ADR 0021)."""
    page = client.get("/").content.decode()

    assert "aged 18" not in page


def section(page, opening):
    """✨ One panel of the homepage, from its opening tag to its closing one."""
    return re.search(opening + r".*?</(?:section|header)>", page, re.S).group(0)


@pytest.mark.django_db
def test_how_it_works_shows_five_steps_with_title_and_summary_in_the_page_itself(client):
    """✨ Ticket 98: the steps are in the served page, so they read without JavaScript."""
    page = client.get("/").content.decode()
    how = section(page, r'<section class="panel atabs"')

    steps = re.findall(r'<li class="step step-\d">(.*?)</li>', how, re.S)
    assert len(steps) == 5
    for step in steps:
        assert re.search(r"<h3>[^<]+</h3>\s*<p>[^<]{40,}</p>", step)
        assert "<ul" not in step
    assert "<h2>How it works</h2>" in how
    assert "Five steps" not in page
    assert "In your workbook" not in page
    assert "In your journey" not in page


@pytest.mark.django_db
def test_the_hero_has_no_coaches_button_and_learn_more_leads_to_the_overview(client):
    page = client.get("/").content.decode()
    hero = section(page, r'<header class="panel hero"')

    assert "For coaches" not in hero
    learn_more = re.search(r'<a\s[^>]*href="#([^"]*)"[^>]*>\s*Learn more', hero)
    assert learn_more, "no Learn more in the hero"
    assert re.search(r'<section class="panel mission"[^>]*\bid="%s"' % learn_more.group(1), page)
    assert hero.index("hero-cta") < hero.index("Learn more")


@pytest.mark.django_db
def test_the_overview_has_the_sign_line_the_paragraph_and_its_own_begin_button(client):
    page = client.get("/").content.decode()
    overview = section(page, r'<section class="panel mission"')

    assert "A calling journey for every season of life" in overview
    assert "At the start and the end, you answer the same questions" in overview
    assert begin_links(overview) == ["/accounts/signup/"]
    assert overview.index("pillars") < overview.index("Along the way") < overview.index("Begin your journey")


@pytest.mark.django_db
def test_the_logo_and_its_line_sit_below_the_overviews_button(client):
    """✨ The content owner's 28 Oct tweak: the overview was crowded above its button, so the logo and "A calling
    journey" move below it, and "Along the way" stays above it, on its own."""
    overview = section(client.get("/").content.decode(), r'<section class="panel mission"')
    sign = re.search(r'<div class="sign">.*?</div>', overview, re.S).group(0)

    assert '<use href="#logo"' in sign
    assert "A calling journey for every season of life" in sign
    assert "Along the way" not in sign
    assert overview.index("Begin your journey") < overview.index('<div class="sign">')


@pytest.mark.django_db
def test_space_to_reflect_is_gone(client):
    page = client.get("/").content.decode()

    assert "Space to reflect" not in page
    assert 'class="panel impact"' not in page


@pytest.mark.django_db
def test_nothing_on_the_homepage_points_at_a_placeholder(client):
    """✨ No link to nowhere, no anchor without its section, and no form with nothing behind it: the one form is "Stay in
    touch", which posts to the homepage itself (ticket 74)."""
    page = client.get("/").content.decode()

    assert 'href="#"' not in page
    assert re.findall(r'<form\b[^>]*\baction="([^"]*)"', page) == ["/#stay-in-touch"]
    fragments = set(re.findall(r'href="#([^"]*)"', page))
    targets = set(re.findall(r'\bid="([^"]+)"', page))
    assert fragments <= targets


@pytest.mark.django_db
def test_the_difference_it_makes_follows_the_testimonial_with_its_three_figures(client):
    """✨ Ticket 99: the figures are the spec's unconfirmed ones; this test names them so they are easy to find. The
    content owner's 28 Oct tweak moved the light section below the dark testimonial, so the two light sections, it and
    "For churches", no longer sit together."""
    page = client.get("/").content.decode()
    difference = section(page, r'<section class="panel difference"')

    assert re.search(r"<h2[^>]*>The difference it makes</h2>", difference)
    assert re.findall(r"<b>(\d+)</b>%", difference) == ["71", "86", "100"]
    assert (
        page.index('class="panel churches"')
        < page.index('class="panel story-sec"')
        < page.index('class="panel difference"')
        < page.index('id="stay-in-touch"')
    )


@pytest.mark.django_db
def test_each_figure_carries_its_value_for_the_count_up_and_already_shows_it(client):
    """✨ The count-up (main.js) reads data-v; the page holds the final figure, so it shows with JavaScript off."""
    difference = section(client.get("/").content.decode(), r'<section class="panel difference"')

    assert re.findall(r'<div class="stat" data-v="(\d+)"><span class="num"><b>(\d+)</b>', difference) == [
        ("71", "71"),
        ("86", "86"),
        ("100", "100"),
    ]


@pytest.mark.django_db
def test_every_step_is_in_the_page_with_its_own_class_for_the_no_javascript_list(client):
    page = client.get("/").content.decode()
    steps = re.findall(r'<li class="step (step-\d)"><span class="tp-step">STEP 0\d</span>', page)

    assert steps == ["step-1", "step-2", "step-3", "step-4", "step-5"]


def shown_to(label):
    """✨ A label as the participant reads it, where it has a participant's and an observer's wording."""
    return label["participant"] if isinstance(label, dict) else label


def screens(page):
    """✨ Each How it works step's drawn screen, by the title on its window, in the steps' order. Steps done on paper
    show a photograph in place of one, so they have none."""
    how = section(page, r'<section class="panel atabs"')
    steps = re.findall(r'<li class="step step-\d">(.*?)</li>', how, re.S)
    shown = {}
    for step in steps:
        found = re.search(r'<figure class="shot"[^>]*>.*?<span>([^<]+)</span>(.*?)</figure>', step, re.S)
        if found:
            shown[found.group(1)] = text(found.group(2))
    return shown


def pictures(page):
    """✨ Each How it works step's picture, drawn or photographed, in the steps' order: its figure's opening tag and
    what is inside it."""
    how = section(page, r'<section class="panel atabs"')
    steps = re.findall(r'<li class="step step-\d">(.*?)</li>', how, re.S)
    found = [re.search(r'<figure (class="shot[^"]*"[^>]*)>(.*?)</figure>', step, re.S) for step in steps]
    assert all(found), "a step with no picture"
    return [(picture.group(1), picture.group(2)) for picture in found]


@pytest.mark.django_db
def test_the_steps_done_in_the_tool_show_a_screen_of_it_titled_with_the_page_it_shows(client):
    """✨ Drawn screens of the tool in place of photos (checklist, 29 Oct), as v3 has them, so the list without
    JavaScript shows them too. Steps 3 and 4, done on paper, show a photograph instead (the content owner, 30 Oct)."""
    assert list(screens(client.get("/").content.decode())) == [
        "Strengths evaluation",
        "Five trusted voices",
        "A letter to your future self",
    ]


@pytest.mark.django_db
def test_the_two_steps_done_on_paper_show_a_photograph_where_the_others_draw_a_screen(client):
    """✨ The content owner, 30 Oct: steps 3 and 4 "can be more visual imagery of people journalling"; the photos are
    the developer's to pick, so these are stand-ins from the site's own."""
    shown = pictures(client.get("/").content.decode())
    kinds = ["photo" if "shot-photo" in opening else "screen" for opening, _ in shown]

    assert kinds == ["screen", "screen", "photo", "photo", "screen"]


@pytest.mark.django_db
def test_every_steps_picture_has_a_description_a_screen_reader_hears_in_the_list_and_in_the_panel(client):
    """✨ Ticket 102's descriptions were never given: the drawn screens were hidden as decoration. Each is now one
    image with a label, each photograph has its alt text, and neither the list of steps nor the panel the tabs copy
    the current picture into is hidden."""
    page = client.get("/").content.decode()

    for opening, inside in pictures(page):
        label = re.search(r'\brole="img"[^>]*\baria-label="([^"]+)"', opening) or re.search(
            r'<img\b[^>]*\balt="([^"]+)"', inside
        )
        assert label, "a picture with no description"
        assert "aria-hidden" not in opening
    assert "aria-hidden" not in re.search(r'<ol class="steps"[^>]*>', page).group(0)
    assert "aria-hidden" not in re.search(r'<div class="tp-shot"[^>]*>', page).group(0)


@pytest.mark.django_db
def test_the_screens_carry_the_tools_own_words_and_none_of_v3s_that_are_not_true_of_it(client):
    """✨ v3 draws a slider sort, five anonymous friends, an action plan and a letter sent back at a chosen time; the
    tool has none of these, so the screens show its own pages, in its own words: the sort as it deals a card onto its
    buckets (the developer, 29 Oct)."""
    pathway = json.loads((Path(__file__).resolve().parents[2] / "pathways" / "whatever-you-do.json").read_text())
    blocks = {block["id"]: block for part in pathway["content"]["sections"] for block in part["blocks"]}
    page = client.get("/").content.decode()
    shown = screens(page)

    sorting = [
        SORT_WORDING[key]["participant"] for key in ("sort_heading", "sort_instruction", "scale_less", "scale_more")
    ]
    sorting += [shown_to(bucket["label"]) for bucket in pathway["instrument"]["buckets"]]
    for words in sorting:
        assert words in shown["Strengths evaluation"]
    assert "Still need answers from" in shown["Five trusted voices"]
    for words in (blocks["lt-message"]["prompt"], blocks["lt-message"]["placeholder"]):
        assert words in shown["A letter to your future self"]
    how = text(section(page, r'<section class="panel atabs"'))
    for untrue in ("Five friends", "anonymous", "Send it back to me in", "Action plan", "Statement 7 of 36"):
        assert untrue not in how


@pytest.mark.django_db
def test_how_it_works_shows_no_photos_with_javascript_or_without(client):
    """✨ The row of friends was shown nowhere else, so its credit goes with it."""
    page = client.get("/").content.decode()
    assert all("row of friends" not in (credit.text or credit.description) for credit in SITE_PHOTO_CREDITS)
    stylesheet = (Path(__file__).resolve().parents[2] / "frontend" / "src" / "styles.css").read_text()

    assert 'id="aImgs"' not in page
    assert "tp-img" not in page
    assert "#aImgs" not in stylesheet
    assert ".tp-img" not in stylesheet
    assert not re.search(r"\.steps \.step-\d::before", stylesheet)


@pytest.mark.django_db
def test_for_churches_has_the_new_copy_and_a_waitlist_button_and_the_articles_are_gone(client):
    page = client.get("/").content.decode()
    churches = section(page, r'<section class="panel churches"')

    assert "Releasing and equipping your members to do whatever they do for the glory of God." in churches
    assert "<b>95%</b>" in churches
    points = re.findall(r"<li><b>([^<]+)</b>", churches)
    assert points == ["Run it together", "Invite trusted voices", "Raise up coaches", "Free for participants"]
    waitlist = re.search(r'<a\s[^>]*href="([^"]*)"[^>]*>\s*Join the waitlist', churches)
    assert waitlist, "no Join the waitlist button"
    # ✨ To "Stay in touch", opened by the server with the waitlist ticked and the address focused (test_stay_in_touch).
    assert waitlist.group(1) == "/?stay=waitlist"
    assert "Ideas to explore" not in page
    assert 'class="post' not in page


@pytest.mark.django_db
def test_go_further_follows_stay_in_touch_and_its_enquiry_opens_an_email_with_its_subject_and_opening_words(client):
    """✨ The content owner, 1 Dec; since ticket 130 the email opens with words for the visitor to complete, saying
    they come from Whatever You Do, and the link leads to it through an address of ours."""
    page = client.get("/").content.decode()
    further = section(page, r'<section class="panel further"')

    assert page.index('id="stay-in-touch"') < page.index('class="panel further"') < page.index('class="panel meet"')
    enquire = re.search(r'<a\s[^>]*href="([^"]*)"[^>]*>\s*Enquire about spiritual direction', further)
    assert enquire, "no enquiry link"
    sent_on = client.get(enquire.group(1))
    assert sent_on.status_code == 302
    mailto = urlsplit(sent_on["Location"])
    assert (mailto.scheme, mailto.path) == ("mailto", enquiry.ADDRESS)
    assert "+" not in mailto.query, "an email program would show it as a plus"
    opened = parse_qs(mailto.query)
    assert opened["subject"] == ["Referral from Whatever you Do"]
    assert "I found you through Whatever You Do. My name is" in opened["body"][0]
    assert "spiritual direction because" in opened["body"][0]


@pytest.mark.django_db
def test_no_page_holds_the_spiritual_directors_address_for_a_program_to_harvest(client):
    """✨ Ticket 130 (the developer, 18 Dec): the address is a person's own, so the homepage neither shows it nor
    links to it by `mailto:`; it is given only to a browser that follows the enquiry's link."""
    page = client.get("/").content.decode()

    assert enquiry.ADDRESS.lower() not in page.lower()
    assert enquiry.ADDRESS.partition("@")[0].lower() not in page.lower()
    assert "mailto:" not in page


@pytest.mark.django_db
def test_the_testimonial_is_labelled_impact_and_keeps_its_words(client):
    page = client.get("/").content.decode()
    story = section(page, r'<section class="panel story-sec"')

    assert '<span class="label">Impact</span>' in story
    assert "A story from a parent" not in page
    assert "My son got saved just a couple of years ago" in story
    assert "Parent of a participant, 2025" in story


@pytest.mark.django_db
def test_the_testimonial_is_the_one_quote_alone(client):
    """✨ A large line from the quote above it, for the content owner's 23 Oct feedback, was tried and read no better
    than the quote alone, so it went (29 Oct)."""
    story = section(client.get("/").content.decode(), r'<section class="panel story-sec"')

    assert "story-pull" not in story
    assert len(re.findall(r"<blockquote", story)) == 1


@pytest.mark.django_db
def test_the_testimonial_is_one_quote_in_three_paragraphs(client):
    """✨ The content owner, 30 Oct: "2 paragraph breaks", so three paragraphs. A hand check says where they fall."""
    story = section(client.get("/").content.decode(), r'<section class="panel story-sec"')

    quote = re.search(r"<blockquote\b[^>]*>(.*?)</blockquote>", story, re.S).group(1)
    assert len(re.findall(r"<p>", quote)) == 3


# ✨ v3's marquee of people, in its order, each photo's file under img/. Its nurse, musician and barista are left out,
# as their photos are not free to use (photo sources, 29 Oct).
V3_MARQUEE = [
    "carpenter",
    "callings/teacher",
    "callings/farmer",
    "callings/chef",
    "callings/mechanic",
    "callings/doctor",
    "potter",
    "callings/builder",
    "callings/baker",
    "callings/artist",
    "callings/scientist",
    "callings/fisherman",
    "callings/carer",
    "callings/gardener",
    "callings/entrepreneur",
]


@pytest.mark.django_db
def test_the_callings_are_v3s_marquee_of_photos_in_its_order(client):
    """✨ The developer's 29 Oct hand check: the callings look as v3's do, a band of photos moving sideways. The band
    is v3's marquee, its photos twice over so it runs on without a gap, moved by the stylesheet alone, so with
    JavaScript off too. As in v3, it is decoration, hidden from screen readers."""
    meet = section(client.get("/").content.decode(), r'<section class="panel meet"')

    marquee = re.search(r'<div class="marquee" aria-hidden="true"><div class="mq-track">(.*?)</div></div>', meet, re.S)
    assert marquee, "no marquee"
    photos = re.findall(r'<img src="/static/([a-z/]+?)(?:\.[0-9a-f]+)?\.jpg" alt="" loading="lazy">', marquee.group(1))
    assert photos == V3_MARQUEE * 2
    assert "ring" not in meet
    assert "donat" not in meet.casefold()


@pytest.mark.django_db
def test_the_marquee_has_a_pause_button_of_its_own_outside_what_screen_readers_skip(client):
    """✨ Anything moving for over five seconds needs a way to stop it (WCAG 2.2.2), and v3's pauses only under the
    pointer: the developer's call (29 Oct) is a subtle button. main.js shows it, as it does nothing without
    JavaScript."""
    meet = section(client.get("/").content.decode(), r'<section class="panel meet"')

    toggle = re.search(r'<button type="button" class="mq-toggle" aria-label="Pause the photos" hidden>', meet)
    assert toggle, "no pause button"
    assert meet.index("</div></div>") < toggle.start()


@pytest.mark.django_db
def test_the_black_footer_has_the_quote_and_one_column_of_links(client):
    page = client.get("/").content.decode()
    footer = re.search(r"<footer.*?</footer>", page, re.S).group(0)

    links = re.findall(r'<a\s[^>]*href="([^"]*)"[^>]*>([^<]+)</a>', footer)
    assert links == [
        ("#how", "How it works"),
        ("#impact", "Impact"),
        ("#churches", "For churches"),
        ("/?stay=contact", "Contact us"),  # ✨ ticked in the form (ticket 111)
        ("/privacy/", "Privacy"),
        ("/credits/", "Credits"),
    ]
    assert "Whatever you do, work at it with all your heart, as working for the Lord." in footer
    assert "Colossians 3:23 (NIV)" in footer
    assert "© 2026 Whatever You Do" in footer
    for gone in ("<b>Note</b>", "The evaluation", "Writing", "A guided calling journey"):
        assert gone not in footer
    assert re.search(r'\bid="impact"', page)


@pytest.mark.django_db
def test_nothing_on_the_homepage_loads_from_another_site(client):
    page = client.get("/").content.decode()
    video = video_tag(page)
    hero_files = re.findall(r'\b(?:src|poster)="([^"]*)"', page[page.index(video) : page.index("</video>")])

    assert addresses(page)
    # ✨ A mailto: link loads nothing: it opens the visitor's own email (the spiritual direction enquiry, 1 Dec).
    loaded = [address for address in addresses(page) if not address.startswith("mailto:")]
    assert not [address for address in loaded if re.match(r"(?:[a-z]+:|//)", address, re.I)]
    assert len(hero_files) == 2, "the video and its still frame"
    assert all(address.startswith("/static/") for address in hero_files)


@pytest.mark.django_db
def test_the_homepage_never_promises_anonymity(client):
    assert "anonymous" not in client.get("/").content.decode().casefold()


@pytest.mark.django_db
def test_the_hero_video_is_muted_and_looping_with_a_still_frame(client):
    video = video_tag(client.get("/").content.decode())

    assert re.search(r"\smuted\b", video)
    assert re.search(r"\sloop\b", video)
    assert re.search(r'\sposter="[^"]+"', video)
