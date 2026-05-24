#!/usr/bin/env python3
"""Generate subculture HTML pages with embedded galleries."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "assets" / "data"

NAV = """<nav class="site-nav" aria-label="Навигация">
  <a href="index.html">Главная</a>
  <a href="stilyagi.html" data-nav="stilyagi">Стиляги</a>
  <a href="hippies.html" data-nav="hippies">Хиппи</a>
  <a href="rockers.html" data-nav="rockers">Рокеры</a>
  <a href="punks.html" data-nav="punks">Панки</a>
  <a href="metalheads.html" data-nav="metalheads">Металлисты</a>
  <a href="dissidents.html" data-nav="dissidents">Диссиденты</a>
</nav>"""

ANCHORS = [
    ("history", "История"),
    ("ideas", "Идеи"),
    ("style", "Стиль"),
    ("music-text", "Музыка"),
    ("state", "Государство"),
    ("facts", "Факты"),
    ("legacy", "Влияние"),
    ("gallery", "Галерея"),
    ("audio", "Аудио"),
    ("sources", "Источники"),
]


def clean(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


def paras_html(paragraphs):
    return "".join(f"<p>{html.escape(p)}</p>" for p in paragraphs)


def gallery_html(cat):
    items = json.load(open(DATA / f"{cat}.json", encoding="utf-8"))
    out = ['<div class="gallery-grid">']
    for img in items:
        cap = html.escape(clean(img.get("caption", img.get("title", ""))))
        title = html.escape(clean(img.get("title", "")))
        url = html.escape(img["url"])
        src = html.escape(img["source"])
        lic = img.get("license", "")
        lic_s = html.escape(f" · {lic}" if lic else "")
        out.append(
            f'<figure class="gallery-item reveal"><a class="gallery-item__link" href="{src}" target="_blank" rel="noopener noreferrer">'
            f'<img src="{url}" alt="{title}" loading="lazy" /></a>'
            f'<figcaption class="gallery-item__caption">{cap}</figcaption>'
            f'<a class="gallery-item__source" href="{src}" target="_blank" rel="noopener noreferrer">'
            f"Источник · Wikimedia{lic_s}</a></figure>"
        )
    out.append("</div>")
    return "\n".join(out)


def audio_html(tracks):
    parts = ['<div class="audio-grid">']
    for t in tracks:
        parts.append('<article class="audio-card reveal">')
        parts.append(f'<span class="audio-card__tag">{html.escape(t.get("tag","Ссылка"))}</span>')
        parts.append(f'<h4 class="audio-card__title">{html.escape(t["title"])}</h4>')
        parts.append(f'<p class="audio-card__artist">{html.escape(t["artist"])}</p>')
        if t.get("note"):
            parts.append(f'<p class="audio-card__note">{html.escape(t["note"])}</p>')
        if t.get("embed"):
            parts.append(
                f'<audio controls preload="none"><source src="{html.escape(t["embed"])}" type="audio/ogg" /></audio>'
            )
            if t.get("embed_source"):
                parts.append(
                    f'<a class="gallery-item__source" href="{html.escape(t["embed_source"])}" target="_blank" rel="noopener noreferrer">Источник файла</a>'
                )
        else:
            parts.append(
                f'<a class="btn-listen" href="{html.escape(t["url"])}" target="_blank" rel="noopener noreferrer">Слушать</a>'
            )
        if t.get("extra"):
            parts.append(f'<div class="audio-services">{t["extra"]}</div>')
        parts.append("</article>")
    parts.append("</div>")
    return "\n".join(parts)


def page_html(cfg):
    anchors = "".join(f'<a href="#{aid}">{label}</a>' for aid, label in ANCHORS)
    sources = "".join(
        f'<li><a href="{html.escape(s["url"])}" target="_blank" rel="noopener noreferrer">{html.escape(s["label"])}</a></li>'
        for s in cfg["sources"]
    )
    sections = cfg["sections"]
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{html.escape(cfg["title"])} — неформалы СССР</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=PT+Sans:wght@400;600;700&family=PT+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="style.css" />
</head>
<body class="{cfg["page_class"]}" data-page="{cfg["data_page"]}">
<div class="grain" aria-hidden="true"></div>
<header class="site-header">
<a class="site-logo" href="index.html">Неформалы <span>СССР</span></a>
<button class="nav-toggle" type="button" aria-label="Открыть меню" aria-expanded="false"><span></span><span></span><span></span></button>
{NAV}
</header>
<div class="page-wrap">
<section class="page-hero">
<div class="page-hero-inner reveal">
<span class="page-hero-meta">{html.escape(cfg["period"])}</span>
<h1>{html.escape(cfg["h1"])}</h1>
<p class="page-hero-tagline">{html.escape(cfg["tagline"])}</p>
</div>
</section>
<div class="container page-content">
<nav class="page-anchors reveal" aria-label="Разделы">{anchors}</nav>
<article class="content-block reveal" id="history"><h2>История появления</h2>{paras_html(sections["history"])}</article>
<article class="content-block reveal" id="ideas"><h2>Основные идеи и ценности</h2>{paras_html(sections["ideas"])}</article>
<article class="content-block reveal" id="style"><h2>Внешний вид и стиль</h2>{paras_html(sections["style"])}</article>
<article class="content-block reveal" id="music-text"><h2>Музыка</h2>{paras_html(sections["music"])}</article>
<article class="content-block reveal" id="state"><h2>Отношение государства</h2>{paras_html(sections["state"])}</article>
<article class="content-block reveal" id="facts"><h2>Интересные факты</h2><ul class="facts-list">{"".join(f"<li>{html.escape(f)}</li>" for f in sections["facts"])}</ul></article>
<article class="content-block reveal" id="legacy"><h2>Влияние на современную культуру</h2>{paras_html(sections["legacy"])}</article>
<section class="content-block reveal" id="gallery"><h2>Фотогалерея</h2><p class="gallery-note">Архивные и документальные снимки с открытых источников. Нажмите на фото, чтобы перейти к странице файла на Wikimedia Commons.</p>{gallery_html(cfg["data_page"])}</section>
<section class="content-block reveal" id="audio"><h2>Аудио и музыкальные ссылки</h2>{audio_html(cfg["audio"])}</section>
<section class="content-block reveal" id="sources"><h2>Источники</h2><ul class="page-sources-list">{sources}</ul></section>
<a class="btn-back reveal" href="index.html">На главную</a>
</div>
<footer class="site-footer"><p><a href="index.html">Неформалы СССР</a> · История неформальных движений</p></footer>
</div>
<script src="script.js"></script>
</body>
</html>"""


# Load pages config from external json if exists, else built-in minimal
CONFIG_PATH = DATA / "pages_config.json"
if CONFIG_PATH.exists():
    PAGES = json.load(open(CONFIG_PATH, encoding="utf-8"))
else:
    PAGES = []

if __name__ == "__main__":
    if not PAGES:
        print("Create pages_config.json first")
        raise SystemExit(1)
    for cfg in PAGES:
        path = ROOT / cfg["file"]
        path.write_text(page_html(cfg), encoding="utf-8")
        n = len(json.load(open(DATA / f"{cfg['data_page']}.json", encoding="utf-8")))
        print(f"Wrote {path.name}, gallery {n} images")
