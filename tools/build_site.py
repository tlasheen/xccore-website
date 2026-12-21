#!/usr/bin/env python3
"""Builds the XC Core website, in English and Arabic, from content/
(standard-library Python only).

  python tools/build_site.py                 # every page and sitemap.xml
  python tools/build_site.py --policy PATH   # first copy the app's
                                             # docs/legal/privacy-policy-and-terms.md
                                             # to content/privacy.md
  python tools/build_site.py --check         # fail if a page is out of date
                                             # or the Arabic policy is older
                                             # than the English one

English pages are content/en/<page>.html, Arabic ones content/ar/<page>.html
(served under /ar/), each wrapped in the same frame: header with the
language switch, footer with the safety note. The privacy policy is made
from content/privacy.md (a copy of the app's document) and its Arabic
translation content/ar/privacy.md; content/ar/privacy.source-sha256 holds
the hash of the English text it was translated from, so a policy change
without a new translation is caught.

Tokens in the content files:
  {{phone NAME|ALT}}                  a screenshot in a phone frame
  {{carousel ID|LABEL}} ... {{/carousel}}
                                      one slide a line: NAME | CAPTION | ALT
  {{icon NAME}}                       a small inline icon
  {{video}}                           the video block (if assets/video has it)
  {{appstore}} {{appgallery}} {{play}} {{badges}} {{store}}
  {{contact_form}}                    the contact form (the contact page)
  {{gallery round|LABEL}} ... {{/gallery}}
                                      a row of watch screenshots, one a line:
                                      NAME | CAPTION | ALT (assets/img/watch-NAME);
                                      round or rect for the watch's screen
  {{include NAME}}                    content/<lang>/_NAME.html, shared by pages
  {# ... #}                           a note in the source, never on the page

Screenshots go by slot (SCREENS below): a slot without its own image
shows its old stand-in, or nothing.

No page shows an email address or an app version (2026-12-15): people
write through the contact form, and --check fails on either.
"""

import hashlib
import html
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
SITE = "https://xccore.uk"

PLAY_STORE = "https://play.google.com/store/apps/details?id=com.tarek.xccore"
# XC Core on Apple's App Store (iPhone and Apple Watch).
APP_STORE = "https://apps.apple.com/app/id6838598537"
# XC Core on Huawei AppGallery (Huawei phones without Google services).
APPGALLERY = "https://appgallery.huawei.com/app/C119979519"

# The contact form sends through Web3Forms (https://web3forms.com), which
# emails each message to the developer and keeps no copy on this site.
# The access key is public by design (it only lets a form send to the
# address it was made for), so it may sit in this public repository.
# While it is empty the form says it can't send.
WEB3FORMS_ACCESS_KEY = "c7d8d663-e3cc-4ceb-8e4b-4ce0333be906"
WEB3FORMS_URL = "https://api.web3forms.com/submit"

# The screenshot slots (assets/img/<slot>-320/-640 .webp/.jpg, made by
# tools/make_assets.py --screens). Until a slot's own screenshot is there,
# its old stand-in is shown; a slot with no stand-in (None) is left out:
# its phone frame isn't drawn and its carousel slide is skipped. When the
# new screenshots are in, delete the stand-ins' files and this column.
SCREENS = {
    "mode-picker": "modes",
    "flying-xc": "xc-map",
    "circling-3d": "thermal-3d",
    "waypoint": "wp-reached",
    "route-badge": "badge",
    "ppg-screen": "ppg",
    "flights": "flight-log",
    "sound-settings": "vario-settings",
    "my-sites": None,
    "site-forecast": None,
    "model-compare": None,
    "sensors-devices": None,
}

# Page key, path under the language's root, title and description by
# language.
PAGES = [
    ("home", "", {
        "en": ("XC Core: hear where the lift is",
               "XC Core turns your Android phone or iPhone into a paragliding and "
               "paramotor vario with a voice coach that talks you into the thermal "
               "core, and a forecast for your own sites. Free to download. No ads. No account."),
        "ar": ("XC Core: اسمع أين الصعود",
               "يحوّل XC Core هاتف أندرويد أو آيفون إلى فاريو للطيران الشراعي "
               "والباراموتور، مع مدرب صوتي يرشدك إلى قلب الثيرمال وتوقعات لمواقعك. "
               "مجاني التنزيل، بلا إعلانات وبلا حساب."),
    }),
    ("features", "features/", {
        "en": ("Features: XC Core",
               "Four flight modes, a voice thermal coach, a 3D thermal view, My Sites "
               "forecasts and alerts, waypoint routes, offline maps, IGC logging and "
               "XContest, PPG mode, 8 languages."),
        "ar": ("المزايا: XC Core",
               "أربعة أوضاع طيران، ومدرب صوتي للثيرمال، وعرض ثلاثي الأبعاد، وتوقعات "
               "مواقعك وتنبيهاتها، ومسارات بنقاط طريق، وخرائط دون اتصال، وتسجيل IGC "
               "وXContest، ووضع PPG، و8 لغات."),
    }),
    ("watches", "watches/", {
        "en": ("Watches and sensors: XC Core",
               "XC Core on the Apple Watch and Wear OS, the other watches, external "
               "Bluetooth varios and the phones it runs on."),
        "ar": ("الساعات والحساسات: XC Core",
               "XC Core على Apple Watch وWear OS، وبقية الساعات، وأجهزة الفاريو "
               "الخارجية عبر البلوتوث، والهواتف التي يعمل عليها."),
    }),
    ("download", "download/", {
        "en": ("Download: XC Core",
               "Get XC Core: Google Play for Android phones and Wear OS watches, the App "
               "Store for iPhone and Apple Watch, AppGallery for Huawei phones and watches."),
        "ar": ("التحميل: XC Core",
               "حمّل XC Core: من Google Play لهواتف أندرويد وساعات Wear OS، ومن App Store "
               "للآيفون وApple Watch، ومن AppGallery لهواتف هواوي وساعاتها."),
    }),
    ("contact", "contact/", {
        "en": ("Contact and support: XC Core",
               "Contact XC Core's developer, and answers to common questions."),
        "ar": ("تواصل معنا: XC Core",
               "تواصل مع مطوّر XC Core، وإجابات عن الأسئلة الشائعة."),
    }),
    ("sent", "contact/sent/", {
        "en": ("Message sent: XC Core", "Your message to XC Core was sent."),
        "ar": ("أُرسلت الرسالة: XC Core", "أُرسلت رسالتك إلى XC Core."),
    }),
    ("privacy", "privacy/", {
        "en": ("Privacy policy and terms: XC Core",
               "XC Core's privacy policy and terms of service: no accounts, no "
               "analytics, no advertising and no tracking."),
        "ar": ("سياسة الخصوصية والشروط: XC Core",
               "سياسة الخصوصية وشروط الخدمة لتطبيق XC Core (ترجمة؛ النص الإنجليزي هو "
               "الملزم): بلا حسابات ولا تحليلات ولا إعلانات ولا تتبّع."),
    }),
    ("coach", "coach/", {
        "en": ("Flight Coach (beta): XC Core", "Load an IGC flight in your browser and get thermals, a replay and coaching tips."),
        "ar": ("مدرّب الرحلة (تجريبي): XC Core", "حمّل رحلة IGC في متصفحك لتحصل على الثيرمالات وإعادة تشغيل ونصائح."),
    }),
]

NAV = ["home", "features", "watches", "download", "contact", "coach"]

# Pages kept by hand (coach/index.html is one self-contained file, English
# only): the build links to them from the nav, footer and sitemap, at the
# same address in both languages, but never writes them.
STATIC = {"coach"}

# Pages left out of the footer and the sitemap (the contact form's
# answer without JavaScript).
UNLISTED = {"sent"}

# Old addresses kept working: each sends the visitor on to the new page.
REDIRECTS = {"beta/": "download/"}

T = {
    "en": {
        "dir": "ltr", "root": "/", "name": "English",
        "nav": {"home": "Home", "features": "Features", "watches": "Watches & sensors",
                "download": "Download", "contact": "Contact",
                "coach": "Flight Coach (beta)", "privacy": "Privacy policy and terms"},
        "skip": "Skip to content", "menu": "Menu", "main_nav": "Main",
        "lang_nav": "Language", "support": "Questions or a problem?",
        "support_link": "Write to us",
        "safety": "XC Core is a flight aid, not a certified instrument. Its readings and "
                  "suggestions can be wrong: keep watch outside, fly within your skills "
                  "and make your own decisions.",
        "fine": "© 2026 Tarek Lasheen. No cookies, no analytics, no trackers on this site. "
                "Google Play and the Google Play logo are trademarks of Google LLC. Apple Watch "
                "and iPhone are trademarks of Apple Inc.; App Store is a service mark of Apple Inc. "
                "HUAWEI and AppGallery are trademarks of Huawei Technologies Co., Ltd. Fonts: "
                "Sora and Cairo (SIL Open Font Licence). Map images in the screenshots: © "
                "OpenStreetMap contributors, SRTM, OpenTopoMap (CC-BY-SA).",
        "play_alt": "Get it on Google Play",
        "appstore_alt": "Download on the App Store",
        "appgallery_alt": "Explore it on AppGallery",
        "carousel": "Screenshots", "prev": "Previous", "next": "Next",
        "slide": "Screenshot %d of %d", "pause": "Pause", "resume": "Play",
        "notfound": ("Page not found: XC Core", "This page doesn't exist."),
    },
    "ar": {
        "dir": "rtl", "root": "/ar/", "name": "العربية",
        "nav": {"home": "الرئيسية", "features": "المزايا", "watches": "الساعات والحساسات",
                "download": "التحميل", "contact": "تواصل معنا",
                "coach": "مدرّب الرحلة (تجريبي)", "privacy": "سياسة الخصوصية والشروط"},
        "skip": "انتقل إلى المحتوى", "menu": "القائمة", "main_nav": "القائمة الرئيسية",
        "lang_nav": "اللغة", "support": "أسئلة أو مشكلة؟",
        "support_link": "اكتب لنا",
        "safety": "XC Core أداة مساعدة في الطيران، وليس جهازًا معتمدًا. قراءاته واقتراحاته "
                  "قد تخطئ: راقب ما حولك، وطِر في حدود مهاراتك، واتخذ قراراتك بنفسك.",
        "fine": "© 2026 طارق لاشين. لا ملفات تعريف ارتباط (cookies) ولا تحليلات ولا أدوات "
                "تتبّع في هذا الموقع. Google Play وشعار Google Play علامتان تجاريتان لشركة "
                "Google LLC. وApple Watch وiPhone علامتان تجاريتان لشركة Apple Inc.، وApp Store علامة خدمة لشركة Apple Inc.، وHUAWEI وAppGallery علامتان تجاريتان لشركة Huawei Technologies Co., Ltd. الخطوط: Sora وCairo (رخصة SIL المفتوحة). صور الخرائط في لقطات "
                "الشاشة: © OpenStreetMap contributors, SRTM, OpenTopoMap (CC-BY-SA).",
        "play_alt": "احصل عليه من Google Play",
        "appstore_alt": "حمّله من App Store",
        "appgallery_alt": "استكشفه على AppGallery",
        "carousel": "لقطات الشاشة", "prev": "السابق", "next": "التالي",
        "slide": "لقطة %d من %d", "pause": "إيقاف مؤقت", "resume": "تشغيل",
        "notfound": ("الصفحة غير موجودة: XC Core", "هذه الصفحة غير موجودة."),
    },
}

# Small line icons (24 x 24, stroke = currentColor).
ICONS = {
    "voice": '<path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M16 9a4 4 0 0 1 0 6"/><path d="M18.5 6.5a7.5 7.5 0 0 1 0 11"/>',
    "thermal": '<ellipse cx="12" cy="19" rx="8" ry="2.2"/><ellipse cx="12" cy="13.5" rx="5.5" ry="1.7"/><ellipse cx="12" cy="8.8" rx="3.4" ry="1.2"/><path d="M8 4.5c2.5-1.4 5.5-1.4 8 0"/>',
    "route": '<path d="M5 21V4"/><path d="M5 4h11l-2 3.5 2 3.5H5"/><circle cx="18" cy="19" r="2"/><path d="M8 19h8"/>',
    "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14"/><path d="M15 6v14"/>',
    "igc": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/><path d="M9 17l2.5-3 2 2 3-4"/>',
    "ppg": '<circle cx="12" cy="12" r="2"/><path d="M12 10c-1-4-.5-6.5 1.5-7 1.5 2 .5 4.5-1.5 7"/><path d="M13.7 13.2c3.8 1.7 5.6 3.7 4.9 5.6-2.4.2-4.3-1.9-4.9-5.6"/><path d="M10.3 13.2c-3.1 2.8-5.6 3.6-7 2.1 1-2.2 3.9-2.8 7-2.1"/><circle cx="12" cy="12" r="9.5"/>',
    "screen": '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10 18.5h4"/><path d="M9.5 9.5a3.5 3.5 0 0 1 5 0"/><path d="M8 7.5a6 6 0 0 1 8 0"/>',
    "modes": '<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><rect x="13.5" y="13.5" width="7" height="7" rx="2"/>',
    "speed": '<path d="M4 17a8 8 0 1 1 16 0"/><path d="M12 17l4-5"/><circle cx="12" cy="17" r="1.4"/>',
    "soaring": '<path d="M2 19l6-8 4 5 3-3 7 6z"/><path d="M14 6c2-1.5 4-1.5 6 0"/>',
    "xc": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5 13.5 13.5 8.5 15.5 10.5 10.5z"/>',
    "bluetooth": '<path d="M7 7l10 10-5 4V3l5 4L7 17"/>',
    "watch": '<rect x="6.5" y="6" width="11" height="12" rx="3"/><path d="M9 6l1-3h4l1 3"/><path d="M9 18l1 3h4l1-3"/><path d="M12 9.5V12l1.5 1.5"/>',
    "phone": '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10 18.5h4"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8.5-7 10-4-1.5-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    "gift": '<rect x="3.5" y="9" width="17" height="11" rx="1.5"/><path d="M12 9v11"/><path d="M3.5 13h17"/><path d="M12 9c-1.5-3-5-3.5-5-1.5S10 9 12 9zm0 0c1.5-3 5-3.5 5-1.5S14 9 12 9z"/>',
    "vario": '<path d="M3 17l5-5 4 3 8-9"/><path d="M15 6h5v5"/>',
    "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.5-3.5 3-5.5 6.5-5.5s6 2 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.8c2 .8 3.2 2.5 3.5 5.2"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14"/><path d="M13 6l6 6-6 6"/>',
    "back": '<path d="M15 6l-6 6 6 6"/>',
    "forward": '<path d="M9 6l6 6-6 6"/>',
    "play": '<path d="M7 4.5v15l12-7.5z" fill="currentColor"/>',
    "menu": '<path d="M4 7h16"/><path d="M4 12h16"/><path d="M4 17h16"/>',
}


def icon(name):
    """An inline icon, hidden from screen readers."""
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
            '%s</svg>' % ICONS[name])


def screen(name):
    """The image to show in screenshot slot [name]: its own once it's in
    assets/img, else its stand-in (SCREENS); None when there is neither."""
    if os.path.exists(os.path.join(ROOT, "assets", "img", "%s-640.jpg" % name)):
        return name
    return SCREENS.get(name)


def waiting_screens():
    """The slots still showing a stand-in or nothing."""
    return [n for n in SCREENS if screen(n) != n]


def picture(name, alt, sizes="(min-width: 900px) 300px, 74vw", lazy=True):
    """A 9:16 screenshot as WebP with a JPEG fallback."""
    name = screen(name)
    widths = (320, 640)
    webp = ", ".join("/assets/img/%s-%d.webp %dw" % (name, w, w) for w in widths)
    jpg = ", ".join("/assets/img/%s-%d.jpg %dw" % (name, w, w) for w in widths)
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return ('<picture><source type="image/webp" srcset="%s" sizes="%s">'
            '<img src="/assets/img/%s-640.jpg" srcset="%s" sizes="%s" width="640" height="1138" '
            'alt="%s"%s></picture>' % (webp, sizes, name, jpg, sizes,
                                      html.escape(alt, quote=True), load))


def phone(name, alt, lazy=True):
    """A screenshot in a phone frame; nothing while its slot is empty."""
    if screen(name) is None:
        return ""
    return '<div class="phone">%s</div>' % picture(name, alt, lazy=lazy)


def carousel(cid, label, body, lang):
    t = T[lang]
    slides = [l.split("|") for l in body.strip().splitlines() if l.strip()]
    slides = [sl for sl in slides if screen(sl[0].strip()) is not None]
    n = len(slides)
    items, dots = [], []
    for i, (name, caption, alt) in enumerate(slides, 1):
        sid = "%s-%d" % (cid, i)
        items.append(
            '<li class="slide" id="%s" aria-roledescription="slide" aria-label="%s">'
            '<figure>%s<figcaption>%s</figcaption></figure></li>'
            % (sid, t["slide"] % (i, n), phone(name.strip(), alt.strip()), caption.strip()))
        dots.append('<li><a href="#%s" aria-label="%s"%s></a></li>'
                    % (sid, t["slide"] % (i, n), ' aria-current="true"' if i == 1 else ""))
    return (
        '<div class="carousel" data-carousel>'
        '<ul class="track" aria-roledescription="carousel" aria-label="%s" tabindex="0">%s</ul>'
        '<div class="carousel-nav">'
        '<button class="arrow prev" type="button" aria-label="%s" hidden>%s</button>'
        '<ol class="dots">%s</ol>'
        '<button class="arrow next" type="button" aria-label="%s" hidden>%s</button>'
        '</div>'
        '<p class="center"><button class="pause" type="button" hidden data-pause="%s" data-play="%s">%s</button></p>'
        '</div>'
        % (html.escape(label, quote=True), "".join(items), t["prev"], icon("back"),
           "".join(dots), t["next"], icon("forward"), t["pause"], t["resume"], t["pause"]))


VIDEO = {
    "en": {"eyebrow": "Watch", "title": "See it fly", "lead": "A replayed flight through the real app, with its real sound: beeps, voice calls and all.",
           "sound": "Play with sound", "note": "The teaser loops silently. The full video has the app's own sound, with every voice call captioned.",
           "caption": "English", "track_lang": "en"},
    "ar": {"eyebrow": "شاهد", "title": "شاهده أثناء الطيران", "lead": "رحلة مُعادة داخل التطبيق الحقيقي بصوته الحقيقي: الصفير ونداءات المدرب الصوتي.",
           "sound": "شغّل مع الصوت", "note": "المقطع القصير يعمل بلا صوت. الفيديو الكامل بصوت التطبيق نفسه، مع ترجمة عربية لكل نداء صوتي.",
           "caption": "العربية", "track_lang": "ar"},
}


def video(lang):
    """The video block, if the video files are there."""
    d = os.path.join(ROOT, "assets", "video")
    full = "xccore-promo-%s" % lang
    if not os.path.exists(os.path.join(d, full + ".mp4")):
        return ""
    v = VIDEO[lang]
    return """<section class="section tight" id="video">
<div class="wrap video-box">
<div class="section-head center"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2><p class="lead">{lead}</p></div>
<video id="promo" class="promo" playsinline preload="none" poster="/assets/video/xccore-teaser-{lang}-poster.jpg"
 data-teaser-mp4="/assets/video/xccore-teaser-{lang}.mp4" data-teaser-webm="/assets/video/xccore-teaser-{lang}.webm"
 data-full-mp4="/assets/video/{full}.mp4" data-full-webm="/assets/video/{full}.webm" data-full-poster="/assets/video/{full}-poster.jpg"
 controls width="1280" height="720">
<source src="/assets/video/{full}.webm" type="video/webm">
<source src="/assets/video/{full}.mp4" type="video/mp4">
<track kind="captions" src="/assets/video/{full}.vtt" srclang="{tl}" label="{cap}">
</video>
<div class="actions center"><button class="button" type="button" data-sound hidden>{play}{sound}</button></div>
<p class="video-note">{note}</p>
</div>
</section>""".format(lang=lang, eyebrow=v["eyebrow"], title=v["title"], lead=v["lead"], full=full,
                       tl=v["track_lang"], cap=v["caption"], play=icon("play"), sound=v["sound"],
                       note=v["note"])


def image_size(path):
    """(width, height) of a baseline or progressive JPEG, read from its
    frame header (standard library only)."""
    with open(path, "rb") as f:
        data = f.read()
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        length = int.from_bytes(data[i + 2:i + 4], "big")
        if marker in (0xC0, 0xC1, 0xC2):
            return (int.from_bytes(data[i + 7:i + 9], "big"),
                    int.from_bytes(data[i + 5:i + 7], "big"))
        i += 2 + length
    raise ValueError("no JPEG frame header in %s" % path)


def gallery(shape, label, body):
    """A row of watch screenshots (WebP, JPEG fallback, lazy-loaded, sized),
    side by side on wide screens and swiped on phones."""
    items = []
    for line in body.strip().splitlines():
        if not line.strip():
            continue
        name, caption, alt = (x.strip() for x in line.split("|"))
        base = "/assets/img/watch-%s" % name
        w, h = image_size(os.path.join(ROOT, "assets", "img", "watch-%s.jpg" % name))
        items.append(
            '<li><figure><picture><source type="image/webp" srcset="%s.webp">'
            '<img src="%s.jpg" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">'
            '</picture><figcaption>%s</figcaption></figure></li>'
            % (base, base, w, h, html.escape(alt, quote=True), caption))
    return ('<ul class="watch-gallery %s" aria-label="%s" tabindex="0">%s</ul>'
            % (shape, html.escape(label, quote=True), "".join(items)))


def expand(text, lang):
    """Fills a fragment's tokens."""
    text = re.sub(r"\{\{include ([a-z0-9-]+)\}\}",
                  lambda m: open(os.path.join(CONTENT, lang, "_%s.html" % m.group(1)),
                                 encoding="utf-8").read(), text)
    text = re.sub(r"\{#.*?#\}\n?", "", text, flags=re.S)
    text = re.sub(r"\{\{gallery (round|rect)\|([^}]+)\}\}(.*?)\{\{/gallery\}\}",
                  lambda m: gallery(m.group(1), m.group(2).strip(), m.group(3)),
                  text, flags=re.S)
    text = re.sub(r"\{\{carousel ([^|}]+)\|([^}]+)\}\}(.*?)\{\{/carousel\}\}",
                  lambda m: carousel(m.group(1).strip(), m.group(2).strip(), m.group(3), lang),
                  text, flags=re.S)
    text = re.sub(r"\{\{phone ([^|}]+)\|([^}]+)\}\}",
                  lambda m: phone(m.group(1).strip(), m.group(2).strip()), text)
    text = re.sub(r"\{\{phone-hero ([^|}]+)\|([^}]+)\}\}",
                  lambda m: phone(m.group(1).strip(), m.group(2).strip(), lazy=False), text)
    text = re.sub(r"\{\{icon ([a-z0-9-]+)\}\}", lambda m: icon(m.group(1)), text)
    text = text.replace("{{video}}", video(lang))
    text = text.replace("{{thermal}}", THERMAL)
    # All three stores, in one row.
    text = text.replace("{{badges}}", "{{play}}{{appstore}}{{appgallery}}")
    # The App Store badge: Apple's own SVG, unmodified, 48 px high like the
    # Play badge (its 119.66 x 40 drawing scaled in proportion).
    text = text.replace("{{appstore}}", (
        '<a class="badge-appstore" href="%s"><img src="/assets/img/app-store-badge.svg" '
        'width="144" height="48" alt="%s"></a>' % (APP_STORE, T[lang]["appstore_alt"])))
    # The AppGallery badge: Huawei's own PNG (600 x 180), unmodified, 48 px
    # high like the others; it opens in a new tab.
    text = text.replace("{{appgallery}}", (
        '<a class="badge-appgallery" href="%s" target="_blank" rel="noopener">'
        '<img src="/assets/img/appgallery-badge.png" width="160" height="48" alt="%s"></a>'
        % (APPGALLERY, T[lang]["appgallery_alt"])))
    text = text.replace("{{play}}", (
        '<a class="badge-play" href="%s" hreflang="%s"><img src="/assets/img/google-play-badge%s.png" '
        'width="160" height="48" alt="%s"></a>' % (PLAY_STORE, lang, "", T[lang]["play_alt"])))
    text = text.replace("{{store}}", PLAY_STORE)
    text = text.replace("{{contact_form}}", contact_form(lang))
    # A phone slot still empty: no empty frame beside the text.
    text = re.sub(r'<div class="phone-wrap[^"]*"></div>\s?', "", text)
    return text


# The contact form's words.
FORM = {
    "en": {
        "kind": "What is it about?", "contact": "Contact", "support": "Support",
        "name": "Your name", "email": "Your email (for our reply)",
        "device": "Device", "choose": "Choose…",
        "devices": ["iPhone", "Android", "Huawei phone", "Apple Watch", "Wear OS watch",
                    "Huawei watch"],
        "version": "App version (Menu → About)", "version_hint": "e.g. as shown in the app",
        "happened": "What happened?", "message": "Your message",
        "send": "Send",
        "sending": "Sending…",
        "ok": "Thank you: your message was sent. We'll reply by email, usually within a day or two.",
        "error": "Sorry, the message couldn't be sent. Please try again in a moment.",
        "fast": "That was very quick: please check your message, then send it again.",
        "nokey": "The contact form isn't connected yet. Please try again later.",
        "trap": "Leave this box unticked",
        "note": "Your message goes through Web3Forms, a form service that emails it to the "
                "developer. This site keeps no copy, and there are no cookies or trackers. "
                "See the <a href=\"/privacy/\">privacy policy</a>.",
        # The email's subject: %s is the topic, "contact" or "support".
        "subject": "XC Core %s",
    },
    "ar": {
        "kind": "موضوع الرسالة", "contact": "تواصل", "support": "دعم فني",
        "name": "اسمك", "email": "بريدك الإلكتروني (للرد عليك)",
        "device": "الجهاز", "choose": "اختر…",
        "devices": ["iPhone", "Android", "هاتف هواوي", "Apple Watch", "ساعة Wear OS",
                    "ساعة هواوي"],
        "version": "إصدار التطبيق (القائمة ← حول التطبيق)", "version_hint": "كما يظهر في التطبيق",
        "happened": "ماذا حدث؟", "message": "رسالتك",
        "send": "إرسال",
        "sending": "جارٍ الإرسال…",
        "ok": "شكرًا لك: أُرسلت رسالتك. سنرد عليك بالبريد الإلكتروني، عادةً خلال يوم أو يومين.",
        "error": "عذرًا، تعذّر إرسال الرسالة. حاول مرة أخرى بعد قليل.",
        "fast": "كان ذلك سريعًا جدًا: راجع رسالتك ثم أرسلها مرة أخرى.",
        "nokey": "نموذج التواصل غير متصل بعد. حاول مرة أخرى لاحقًا.",
        "trap": "اترك هذا المربع فارغًا",
        "note": "تُرسل رسالتك عبر Web3Forms، وهي خدمة نماذج ترسلها بالبريد إلى المطوّر. لا يحتفظ "
                "هذا الموقع بأي نسخة منها، ولا توجد ملفات تعريف ارتباط ولا أدوات تتبّع. راجع "
                "<a href=\"/ar/privacy/\">سياسة الخصوصية</a>.",
        "subject": "XC Core %s (AR)",
    },
}


def contact_form(lang):
    """The contact form: Contact or Support (Support adds the device, the
    app's version and what happened), name, email and message. It posts
    to Web3Forms; without JavaScript the browser then lands on the "sent"
    page. contact.js adds the minimum time on the page and the answer in
    place. A hidden box (botcheck) catches robots that fill everything:
    off screen by its own inline style (so even a stale or missing
    stylesheet can't show it), aria-hidden, out of the tab order and
    never autofilled. Each label sits above its own box (2026-12-16)."""
    f = FORM[lang]
    root = T[lang]["root"]
    devices = "".join('<option>%s</option>' % html.escape(d) for d in f["devices"])
    return """<form class="contact-form" id="contact-form" method="post" action="{url}"
 accept-charset="UTF-8" data-ok="{ok}" data-error="{error}" data-fast="{fast}" data-nokey="{nokey}" data-sending="{sending}" data-subject="{subject}">
<input type="hidden" name="access_key" value="{key}">
<input type="hidden" name="subject" value="{subject_plain}">
<input type="hidden" name="from_name" value="XC Core website">
<input type="hidden" name="redirect" value="{site}{root}contact/sent/">
<input type="hidden" name="language" value="{lang}">
<fieldset class="kind">
<legend>{kind}</legend>
<div class="choices">
<label class="choice"><input type="radio" name="topic" id="topic-contact" value="Contact" checked><span>{contact}</span></label>
<label class="choice"><input type="radio" name="topic" id="topic-support" value="Support"><span>{support}</span></label>
</div>
</fieldset>
<div class="field"><label for="cf-name">{name}</label><input type="text" id="cf-name" name="name" autocomplete="name" required maxlength="120"></div>
<div class="field"><label for="cf-email">{email}</label><input type="email" id="cf-email" name="email" autocomplete="email" required maxlength="200" dir="ltr"></div>
<div class="support-fields">
<div class="field"><label for="cf-device">{device}</label><select id="cf-device" name="device"><option value="">{choose}</option>{devices}</select></div>
<div class="field"><label for="cf-version">{version}</label><input type="text" id="cf-version" name="app_version" maxlength="40" dir="ltr" placeholder="{version_hint}"></div>
<div class="field"><label for="cf-happened">{happened}</label><textarea id="cf-happened" name="what_happened" rows="5" maxlength="5000"></textarea></div>
</div>
<div class="field"><label for="cf-message">{message}</label><textarea id="cf-message" name="message" rows="5" required maxlength="5000"></textarea></div>
<div class="trap" aria-hidden="true" style="position:fixed;top:-10000px;left:0;width:1px;height:1px;overflow:hidden;opacity:0;pointer-events:none"><label>{trap}<input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>
<p class="actions"><button class="button send" type="submit">{send}</button></p>
<p class="form-status" role="status" aria-live="polite" hidden></p>
<p class="note">{note}</p>
</form>""".format(
        url=WEB3FORMS_URL, key=html.escape(WEB3FORMS_ACCESS_KEY, quote=True), site=SITE,
        root=root, lang=lang, kind=f["kind"], contact=f["contact"], support=f["support"],
        name=f["name"], email=f["email"], device=f["device"], choose=f["choose"],
        devices=devices, version=f["version"], version_hint=html.escape(f["version_hint"], quote=True),
        happened=f["happened"], message=f["message"], trap=f["trap"], send=f["send"],
        note=f["note"], ok=html.escape(f["ok"], quote=True),
        error=html.escape(f["error"], quote=True), fast=html.escape(f["fast"], quote=True),
        nokey=html.escape(f["nokey"], quote=True), sending=html.escape(f["sending"], quote=True),
        subject=html.escape(f["subject"], quote=True),
        subject_plain=html.escape(f["subject"] % "contact", quote=True))


# The rising thermal over the hero's mountains: the logo's rings.
THERMAL = ('<svg class="thermal" viewBox="0 0 200 420" aria-hidden="true" focusable="false">'
           + "".join('<g class="ring"><ellipse cx="100" cy="%d" rx="%d" ry="%d"/></g>'
                     % (cy, rx, ry) for cy, rx, ry in
                     [(380, 78, 15), (318, 62, 12.5), (262, 48, 10), (212, 36, 8), (170, 26, 6.5)])
           + '<path class="wing" d="M62 104c24-16 52-16 76 0" />'
           + '</svg>')


# --- The privacy policy: a small Markdown reader for that one document ---

def inline(s):
    """Markdown's inline marks in [s]: links, bold, italics, code."""
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"(?<![\"=>/])(https?://[^\s<]+[^\s<.,;:)])",
               r'<a href="\1">\1</a>', s)
    return s


def slug(text, used):
    """An id for a heading, unique on the page."""
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"
    base, n = s, 2
    while s in used:
        s, n = "%s-%d" % (base, n), n + 1
    used.add(s)
    return s


def markdown(md):
    """The policy document as HTML: headings (with ids), paragraphs,
    bulleted and numbered lists (nested by indent), rules."""
    out = []
    para = []
    lists = []  # open lists: (indent, tag), each with an open <li>
    text = None  # the open item's text lines, not yet written
    used = set()

    def flush_text():
        nonlocal text
        if text is not None:
            out.append(inline(" ".join(text)))
            text = None

    def close_lists(above=-1):
        flush_text()
        while lists and lists[-1][0] > above:
            out.append("</li></%s>" % lists.pop()[1])

    def close_para():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para)))
            para.clear()

    for raw in md.replace("\r\n", "\n").split("\n"):
        line = raw.rstrip()
        if not line.strip():
            close_para()
            flush_text()
            continue
        m_h = re.match(r"^(#{1,6})\s+(.*)$", line)
        m_item = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if m_h:
            close_para()
            close_lists()
            level, title = len(m_h.group(1)), m_h.group(2).strip()
            out.append('<h%d id="%s">%s</h%d>' % (level, slug(title, used),
                                                  inline(title), level))
        elif re.match(r"^-{3,}$", line.strip()):
            close_para()
            close_lists()
            out.append("<hr>")
        elif m_item:
            close_para()
            flush_text()
            indent = len(m_item.group(1))
            tag = "ol" if m_item.group(2)[0].isdigit() else "ul"
            if lists and indent <= lists[-1][0]:
                close_lists(indent)
                if lists:
                    out.append("</li>")
            if not lists or indent > lists[-1][0]:
                out.append("<%s>" % tag)
                lists.append((indent, tag))
            out.append("<li>")
            text = [m_item.group(3)]
        elif lists and raw.startswith(" "):
            if text is None:
                text = []
            text.append(line.strip())
        else:
            close_lists()
            para.append(line.strip())
    close_para()
    close_lists()
    return "\n".join(out)


def sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read().replace(b"\r\n", b"\n")).hexdigest()


_VER = r"(?:version\s+|الإصدار\s+)?1\.0\.\d+"
_SINCE = r"(?:since|منذ)\s+" + _VER


def without_versions(md):
    """The policy's text without the app versions it names ("Heart rate
    (since 1.0.22)", "منذ الإصدار 1.0.22"): the site shows no version
    (2026-12-15). The app's own copy keeps them."""
    md = re.sub(r"Since\s+version\s+1\.0\.\d+\s+also\s+", "Also ", md)
    md = re.sub(r"ومنذ\s+" + _VER + r"\s+أيضًا\s+", "وأيضًا ", md)
    md = re.sub(r"\s*\(\s*" + _SINCE + r"\s*\)", "", md)
    md = re.sub(r"\(\s*" + _SINCE + r"\s*[,;:،؛]\s*", "(", md)
    md = re.sub(r"\s*[,،]\s*" + _SINCE + r"\s*\)", ")", md)
    md = re.sub(r",\s+since\s+" + _VER + r",", "", md)
    md = re.sub(r"ومنذ\s+" + _VER + r"\s+", "و", md)
    return md


def policy_page(lang):
    """The privacy policy and terms page's body."""
    src = os.path.join(CONTENT, "privacy.md") if lang == "en" else os.path.join(CONTENT, "ar", "privacy.md")
    md = without_versions(open(src, encoding="utf-8").read())
    note = {"en": 'This page is made from the same document the app links to. Questions: '
                  'the <a href="/contact/">contact form</a>. <a href="/ar/privacy/" hreflang="ar" '
                  'lang="ar">الترجمة العربية</a>.',
            "ar": 'هذه الصفحة ترجمة للوثيقة التي يشير إليها التطبيق؛ <a href="/privacy/" hreflang="en" '
                  'lang="en">English (binding)</a>. للاستفسار: <a href="/ar/contact/">نموذج التواصل</a>.'}[lang]
    coach = {"en": "<p><strong>Flight Coach.</strong> The <a href=\"/coach/\">Flight Coach</a> page "
                   "reads IGC files inside your browser only. The file is never uploaded or stored, "
                   "and everything is cleared when you leave the page. The page starts with a plain "
                   "map drawn in your browser and loads nothing from other sites. Only if you press "
                   "\u201cShow real map\u201d does it load the map code and fonts from jsDelivr "
                   "(<a href=\"https://www.jsdelivr.com/terms/privacy-policy\" rel=\"noopener\">privacy policy</a>) "
                   "and terrain for the area shown from Mapterhorn "
                   "(<a href=\"https://mapterhorn.com/privacy-policy/\" rel=\"noopener\">privacy policy</a>). "
                   "If you choose the Map style, the basemap also comes from OpenFreeMap "
                   "(<a href=\"https://openfreemap.org/privacy/\" rel=\"noopener\">privacy policy</a>). "
                   "Each of these services sees your IP address. Mapterhorn logs it with the map area "
                   "viewed for up to 30 days. OpenFreeMap keeps no IP addresses in its access logs; its "
                   "error logs may include them and are deleted after 7 days (at most 30 days during a "
                   "security incident). Your IGC file itself never leaves your browser.</p>",
             "ar": "<p><strong>مدرّب الرحلة.</strong> تقرأ صفحة <a href=\"/coach/\">مدرّب الرحلة</a> "
                   "ملفات IGC داخل متصفحك فقط. لا يُرفع الملف ولا يُخزَّن، ويُمسح كل شيء عند مغادرتك الصفحة. "
                   "تبدأ الصفحة بخريطة بسيطة تُرسم في متصفحك ولا تحمّل شيئاً من مواقع أخرى. فقط إذا ضغطت "
                   "\u201cاعرض الخريطة الحقيقية\u201d تحمّل شيفرة الخريطة والخطوط من jsDelivr "
                   "(<a href=\"https://www.jsdelivr.com/terms/privacy-policy\" rel=\"noopener\" hreflang=\"en\">سياسة الخصوصية</a>) "
                   "والتضاريس للمنطقة المعروضة من Mapterhorn "
                   "(<a href=\"https://mapterhorn.com/privacy-policy/\" rel=\"noopener\" hreflang=\"en\">سياسة الخصوصية</a>). "
                   "وإذا اخترت نمط «خريطة» تأتي الخريطة الأساسية أيضاً من OpenFreeMap "
                   "(<a href=\"https://openfreemap.org/privacy/\" rel=\"noopener\" hreflang=\"en\">سياسة الخصوصية</a>). "
                   "ترى كل خدمة من هذه عنوان IP الخاص بك. يسجّله Mapterhorn مع منطقة الخريطة المعروضة لمدة "
                   "تصل إلى 30 يوماً. لا يحتفظ OpenFreeMap بعناوين IP في سجلات الوصول؛ وقد تتضمنها سجلات "
                   "الأخطاء لديه، وتُحذف بعد 7 أيام (30 يوماً كحد أقصى أثناء حادث أمني). "
                   "ملف IGC نفسه لا يغادر متصفحك أبداً.</p>"}[lang]
    return ('<div class="narrow legal section">\n%s\n%s\n<p class="note">%s</p>\n</div>'
            % (markdown(md), coach, note))


def arabic_policy_current():
    """Whether the Arabic policy was translated from today's English text."""
    p = os.path.join(CONTENT, "ar", "privacy.source-sha256")
    if not os.path.exists(p):
        return False
    return open(p, encoding="utf-8").read().strip() == sha(os.path.join(CONTENT, "privacy.md"))


# --- The page frame ---

def url(lang, path):
    if path in ("%s/" % k for k in STATIC):
        return "/" + path
    return T[lang]["root"] + path


def lang_switch(lang, path, cls="lang-switch"):
    parts = []
    for other in ("en", "ar"):
        name = T[other]["name"]
        if other == lang:
            parts.append('<span lang="%s" aria-current="true">%s</span>' % (other, name))
        else:
            parts.append('<a href="%s" hreflang="%s" lang="%s">%s</a>'
                         % (url(other, path), other, other, name))
    return ('<nav class="%s" aria-label="%s">%s</nav>'
            % (cls, T[lang]["lang_nav"], '<span class="sep" aria-hidden="true">|</span>'.join(parts)))


def nav_items(lang, current):
    items = []
    for key in NAV:
        path = dict((k, p) for k, p, _ in PAGES)[key]
        cur = ' aria-current="page"' if key == current else ""
        items.append('<li><a href="%s"%s>%s</a></li>'
                     % (url(lang, path), cur, html.escape(T[lang]["nav"][key])))
    return "\n".join(items)


def asset(rel):
    """The stylesheet's or a script's address with its content's hash
    (2026-12-16): a changed file gets a new address, so no browser or
    cache keeps an old copy beside the new pages (the contact form was
    seen unstyled with a cached site.css from before the form)."""
    return "/%s?v=%s" % (rel, sha(os.path.join(ROOT, rel))[:10])


def frame(lang, key, path, title, description, body):
    t = T[lang]
    alt = {"en": url("en", path), "ar": url("ar", path)}
    canonical = SITE + url(lang, path)
    hint = ""
    if lang == "en":
        hint = ('<div class="lang-hint" id="lang-hint" lang="ar" dir="rtl" hidden><div class="wrap">'
                '<span>هذا الموقع متوفر باللغة العربية.</span> <a href="%s" hreflang="ar">اعرضه بالعربية</a> '
                '<button type="button" data-dismiss>لا، شكرًا</button></div></div>' % alt["ar"])
    footer_links = "".join('<li><a href="%s">%s</a></li>' % (url(lang, p), html.escape(t["nav"][k]))
                           for k, p, _ in PAGES if k != "home" and k not in UNLISTED)
    # The contact page has only its form's script (contact.js).
    script = ('\n<script src="%s" defer></script>' % asset("assets/js/contact.js") if key == "contact"
              else "" if key in NO_SCRIPT
              else '\n<script src="%s" defer></script>' % asset("assets/js/site.js"))
    robots = '\n<meta name="robots" content="noindex">' if key in UNLISTED else ""
    page = """<!doctype html>
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">{robots}
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{site}{alt_en}">
<link rel="alternate" hreflang="ar" href="{site}{alt_ar}">
<link rel="alternate" hreflang="x-default" href="{site}{alt_en}">
<meta name="theme-color" content="#0b1f38">
<meta property="og:type" content="website">
<meta property="og:site_name" content="XC Core">
<meta property="og:locale" content="{og_locale}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{site}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta property="og:image:alt" content="XC Core: Hear where the lift is.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/sora.woff2" as="font" type="font/woff2" crossorigin>{preload_ar}
<link rel="stylesheet" href="{css}">{script}
</head>
<body>
<a class="skip" href="#main">{skip}</a>
{hint}
<header class="site-header">
<div class="wrap">
<a class="brand" href="{home}"><img src="/assets/img/mark-64.png" width="28" height="30" alt=""><bdi><span>XC</span> <span class="core">Core</span></bdi></a>
<nav class="nav-desktop" aria-label="{main_nav}">
<ul>
{nav}
</ul>
</nav>
<div class="header-tools">
{switch}
<details class="menu">
<summary>{menu_icon}<span>{menu}</span></summary>
<div class="panel">
<nav aria-label="{main_nav}"><ul>
{nav}
</ul></nav>
{switch_menu}
</div>
</details>
</div>
</div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="top">
<a class="brand" href="{home}"><img src="/assets/img/mark-64.png" width="28" height="30" alt=""><bdi><span>XC</span> <span class="core">Core</span></bdi></a>
{switch}
</div>
<p class="safety">{safety}</p>
<p class="support">{support} <a href="{contact}">{support_link}</a></p>
<ul>{footer_links}</ul>
<p class="fine">{fine}</p>
</div>
</footer>
</body>
</html>
""".format(lang=lang, dir=t["dir"], title=html.escape(title), desc=html.escape(description, quote=True),
           canonical=canonical, site=SITE, alt_en=alt["en"], alt_ar=alt["ar"], css=asset("assets/css/site.css"),
           og_locale="en_GB" if lang == "en" else "ar_EG",
           preload_ar=('\n<link rel="preload" href="/assets/fonts/cairo-arabic.woff2" as="font" '
                       'type="font/woff2" crossorigin>' if lang == "ar" else ""),
           skip=t["skip"], hint=hint, home=t["root"], main_nav=t["main_nav"],
           nav=nav_items(lang, key), switch=lang_switch(lang, path),
           switch_menu=lang_switch(lang, path), menu=t["menu"], menu_icon=icon("menu"),
           body=body, safety=t["safety"], footer_links=footer_links, fine=t["fine"],
           script=script, support=t["support"], support_link=t["support_link"],
           contact=url(lang, "contact/"), robots=robots)
    return page


# Pages served without site.js (the contact page has its own script).
NO_SCRIPT = {"contact", "sent"}


def redirect_page(lang, old, new):
    """A page at an old address that sends the visitor on to [new]
    (GitHub Pages has no server redirects): a refresh at once, the
    canonical address for search engines, and a link."""
    target = url(lang, new)
    text = {"en": "This page has moved to", "ar": "انتقلت هذه الصفحة إلى"}[lang]
    return ("""<!doctype html>
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<title>XC Core</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{site}{target}">
<meta http-equiv="refresh" content="0; url={target}">
</head>
<body>
<p>{text} <a href="{target}">{site}{target}</a></p>
</body>
</html>
""".format(lang=lang, dir=T[lang]["dir"], site=SITE, target=target, text=text))


# What no page may carry (2026-12-15): an email address, or an app
# version number (the store pages say which version is current).
FORBIDDEN = [
    (re.compile(r"mailto:|[\w.+-]+@[\w-]+\.[\w.]+"), "an email address"),
    (re.compile(r"\b1\.0\.\d+\b|\bversion \d+\.\d+|إصدار التطبيق \d"), "an app version"),
]


def forbidden(files):
    """(page, what) for every page that shows something it mustn't."""
    out = []
    for rel, text in sorted(files.items()):
        if not rel.endswith((".html", ".xml")):
            continue
        for pattern, what in FORBIDDEN:
            if pattern.search(text):
                out.append((rel, what))
    return out


def internal_links(files):
    """Every link, image and sitemap entry on the site that points at a
    file the site doesn't have, as (target, page) pairs."""
    missing = []
    for rel, text in sorted(files.items()):
        refs = re.findall(r'(?:href|src|srcset|poster)="([^"]+)"', text)
        refs += [m for m in re.findall(r"<loc>%s([^<]*)</loc>" % re.escape(SITE), text)]
        for ref in refs:
            for part in ref.split(","):
                target = part.strip().split(" ")[0]
                if target.startswith(SITE):
                    target = target[len(SITE):] or "/"
                if not target.startswith("/") or target.startswith("//"):
                    continue
                target = target.split("#")[0].split("?")[0]
                local = target.lstrip("/") + ("index.html" if target.endswith("/") else "")
                if local not in files and not os.path.isfile(os.path.join(ROOT, local)):
                    missing.append((target, rel))
    return missing


def build():
    """Every page's file contents, by path relative to the root."""
    files = {}
    for lang in ("en", "ar"):
        for key, path, meta in PAGES:
            title, desc = meta[lang]
            if key in STATIC:
                continue
            if key == "privacy":
                body = policy_page(lang)
            else:
                body = expand(open(os.path.join(CONTENT, lang, key + ".html"),
                                   encoding="utf-8").read(), lang)
            rel = os.path.join(T[lang]["root"].strip("/"), path, "index.html").lstrip("/\\")
            files[rel] = frame(lang, key, path, title, desc, body)
        for old, new in REDIRECTS.items():
            rel = os.path.join(T[lang]["root"].strip("/"), old, "index.html").lstrip("/\\")
            files[rel] = redirect_page(lang, old, new)
    nf = expand(open(os.path.join(CONTENT, "en", "404.html"), encoding="utf-8").read(), "en")
    files["404.html"] = frame("en", "404", "", T["en"]["notfound"][0], T["en"]["notfound"][1], nf)
    urls = []
    for key, path, _ in PAGES:
        if key in UNLISTED:
            continue
        if key in STATIC:
            urls.append("  <url><loc>%s%s</loc></url>" % (SITE, url("en", path)))
            continue
        for lang in ("en", "ar"):
            urls.append(
                "  <url><loc>%s%s</loc>"
                '<xhtml:link rel="alternate" hreflang="en" href="%s%s"/>'
                '<xhtml:link rel="alternate" hreflang="ar" href="%s%s"/></url>'
                % (SITE, url(lang, path), SITE, url("en", path), SITE, url("ar", path)))
    files["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                            "%s\n</urlset>\n" % "\n".join(urls))
    return files


def main(argv):
    if "--policy" in argv:
        src = argv[argv.index("--policy") + 1]
        shutil.copyfile(src, os.path.join(CONTENT, "privacy.md"))
        print("Policy copied from %s" % src)
    if "--arabic-policy-done" in argv:
        # After translating the new English policy: record what it was made from.
        with open(os.path.join(CONTENT, "ar", "privacy.source-sha256"), "w", newline="\n") as fh:
            fh.write(sha(os.path.join(CONTENT, "privacy.md")) + "\n")
    files = build()
    stale = []
    for rel, text in files.items():
        p = os.path.join(ROOT, rel)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        if old != text:
            stale.append(rel)
            if "--check" not in argv:
                os.makedirs(os.path.dirname(p) or ROOT, exist_ok=True)
                with open(p, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(text)
    ok = True
    files_by_url = dict((rel.replace(os.sep, "/"), text) for rel, text in files.items())
    for target, page in internal_links(files_by_url):
        print("Broken link: %s on %s" % (target, page))
        ok = False
    for page, what in forbidden(files_by_url):
        print("%s shows %s" % (page, what))
        ok = False
    if not WEB3FORMS_ACCESS_KEY:
        print("The contact form has no Web3Forms access key yet "
              "(WEB3FORMS_ACCESS_KEY): it can't send.")
    if not arabic_policy_current():
        print("The Arabic privacy policy was translated from an older English text: "
              "translate the changes into content/ar/privacy.md, then run with "
              "--arabic-policy-done.")
        ok = False
    if "--check" in argv:
        if stale:
            print("Out of date (run tools/build_site.py): " + ", ".join(stale))
            ok = False
        if ok:
            print("All pages up to date.")
        return 0 if ok else 1
    print("Written: %s" % (", ".join(stale) or "nothing changed"))
    if waiting_screens():
        print("Screenshots still to come: " + ", ".join(waiting_screens()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
