"""
사이트 페이지를 만든다. 문구는 tools/content_*.py에 언어별로 있고, 이 파일은 틀만 가진다.

    python3 tools/build.py

영어가 기본(/), 한국어는 /ko/, 일본어는 /ja/. 영어 페이지는 assets/lang.js가 브라우저 언어를 보고 옮긴다.
"""
import html
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.dirname(__file__))
import content_en, content_ko, content_ja  # noqa: E402

SITE = "https://sobakeyboard.github.io"
EMAIL = "sobakeyboard@gmail.com"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.sobakeyboard"
LANGS = [("en", "English", content_en), ("ko", "한국어", content_ko), ("ja", "日本語", content_ja)]
PAGES = {"home": "", "faq": "faq/", "privacy": "privacy/"}


def prefix(lang):
    return "/" if lang == "en" else f"/{lang}/"


def url(lang, page):
    return prefix(lang) + PAGES[page]


def shell(lang, c, page, title, description, body):
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE}{url(l, page)}">' for l, _, _ in LANGS
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", page)}">'
    switch = "".join(
        f'<a href="{url(l, page)}" data-lang="{l}" lang="{l}" hreflang="{l}"'
        + (' aria-current="true"' if l == lang else "")
        + f">{name}</a>"
        for l, name, _ in LANGS
    )

    def nav_link(target, label, anchor=""):
        current = ' aria-current="page"' if target == page and not anchor else ""
        return f'<a href="{url(lang, target)}{anchor}"{current}>{label}</a>'

    nav = c.NAV
    return f"""<!doctype html>
<html lang="{lang}" data-page-lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{SITE}{url(lang, page)}">
{alternates}
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/icon-192.png">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:image" content="{SITE}/assets/icon-512.png">
<link rel="stylesheet" href="/assets/style.css">
<script src="/assets/lang.js"></script>
</head>
<body>
<header class="bar"><div class="bar-in">
<a class="brand" href="{url(lang, 'home')}"><img src="/assets/icon-192.png" alt="" width="32" height="32">{c.APP_NAME}</a>
<nav class="nav">{nav_link('home', nav['features'], '#features')}{nav_link('faq', nav['faq'])}{nav_link('privacy', nav['privacy'])}<span class="langs">{switch}</span></nav>
</div></header>
{body}
<footer>
<nav>{nav_link('faq', nav['faq'])}{nav_link('privacy', nav['privacy'])}<a href="mailto:{EMAIL}">{EMAIL}</a></nav>
<div>© 2026 {c.APP_NAME}</div>
</footer>
</body>
</html>
"""


def home(lang, c):
    shots = "".join(
        f'<img src="/assets/shots/{lang}-{i}.webp" alt="{html.escape(alt)}" width="540" height="960" loading="lazy">'
        for i, alt in enumerate(c.SHOT_ALTS, start=1)
    )
    cards = "".join(
        f'<div class="card"><h3>{title}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
        for title, items in c.FEATURES
    )
    pills = "".join(f'<span class="pill">{p}</span>' for p in c.PILLS)
    points = "".join(f"<li>{x}</li>" for x in c.PRIVACY_POINTS)
    features = f'<section class="block" id="features"><h2>{c.FEATURES_TITLE}</h2><div class="grid">{cards}</div></section>'
    privacy = f'<section class="privacy" id="privacy"><h2>{c.PRIVACY_TITLE}</h2><ul>{points}</ul><a href="{url(lang, "privacy")}">{c.PRIVACY_LINK}</a></section>'
    # 스토어 첫 장이 개인정보를 내세우는 언어는 개인정보 묶음을 기능보다 먼저 둔다.
    sections = "\n".join([privacy, features] if c.PRIVACY_FIRST else [features, privacy])
    body = f"""<main>
<div class="hero">
<img class="icon" src="/assets/icon-512.png" alt="{c.APP_NAME}" width="104" height="104">
<h1>{c.HERO_TITLE}</h1>
<p>{c.HERO_BODY}</p>
<a class="play" href="{PLAY_URL}"><img src="/assets/google-play-badge.png" alt="{c.PLAY}" width="646" height="250"></a>
<div class="pills">{pills}</div>
</div>
<div class="shots">{shots}</div>
<div class="wrap">
{sections}
<section class="block" id="help"><h2>{c.HELP_TITLE}</h2><div class="help">
<div class="card"><h3>{c.HELP_FAQ_TITLE}</h3><p>{c.HELP_FAQ_BODY}</p><a class="go" href="{url(lang, 'faq')}">{c.HELP_FAQ_LINK}</a></div>
<div class="card"><h3>{c.HELP_CONTACT_TITLE}</h3><p>{c.HELP_CONTACT_BODY}</p><a class="go" href="mailto:{EMAIL}">{EMAIL}</a></div>
</div></section>
</div>
</main>"""
    return shell(lang, c, "home", c.HOME_TITLE, c.HOME_DESCRIPTION, body)


def faq(lang, c):
    items = "".join(f"<details><summary>{q}</summary>{a}</details>" for q, a in c.FAQ)
    body = f"""<main class="narrow doc faq">
<h1>{c.FAQ_TITLE}</h1>
{items}
<div class="contact"><h2>{c.FAQ_CONTACT_TITLE}</h2><p>{c.FAQ_CONTACT_BODY.format(email=f'<a href="mailto:{EMAIL}">{EMAIL}</a>')}</p></div>
</main>"""
    return shell(lang, c, "faq", f"{c.FAQ_TITLE} · {c.APP_NAME}", c.FAQ_DESCRIPTION, body)


def privacy(lang, c):
    history = f"https://github.com/sobakeyboard/sobakeyboard.github.io/commits/main/{url(lang, 'privacy').lstrip('/')}index.html"
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    body = '<main class="narrow doc">\n' + c.POLICY.format(email=mail, history=history) + "\n</main>"
    return shell(lang, c, "privacy", c.POLICY_TITLE, c.POLICY_DESCRIPTION, body)


def write(path, text):
    full = os.path.join(ROOT, path.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    for lang, _, c in LANGS:
        write(url(lang, "home"), home(lang, c))
        write(url(lang, "faq"), faq(lang, c))
        write(url(lang, "privacy"), privacy(lang, c))


if __name__ == "__main__":
    main()
