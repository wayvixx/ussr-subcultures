#!/usr/bin/env python3
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "assets" / "data"
OUT = ROOT / "assets" / "galleries"


def clean(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


def gallery_html(category: str) -> str:
    path = DATA / f"{category}.json"
    items = json.load(open(path, encoding="utf-8")) if path.exists() else []
    parts = [f'<div class="gallery-grid" data-gallery="{category}">']
    for img in items[:28]:
        cap = html.escape(clean(img.get("caption", img.get("title", ""))))
        title = html.escape(clean(img.get("title", "")))
        url = html.escape(img["url"])
        src = html.escape(img["source"])
        lic = html.escape(img.get("license", ""))
        lic_note = f" · {lic}" if lic else ""
        parts.append(
            f'<figure class="gallery-item reveal">'
            f'<a class="gallery-item__link" href="{src}" target="_blank" rel="noopener noreferrer">'
            f'<img src="{url}" alt="{title}" loading="lazy" />'
            f"</a>"
            f'<figcaption class="gallery-item__caption">{cap}</figcaption>'
            f'<a class="gallery-item__source" href="{src}" target="_blank" rel="noopener noreferrer">'
            f"Источник · Wikimedia{lic_note}</a>"
            f"</figure>"
        )
    parts.append("</div>")
    return "\n".join(parts)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for cat in ["stilyagi", "hippies", "rockers", "punks", "metalheads", "dissidents"]:
        (OUT / f"{cat}.html").write_text(gallery_html(cat), encoding="utf-8")
        n = len(json.load(open(DATA / f"{cat}.json", encoding="utf-8")))
        print(f"{cat}: {n} -> galleries/{cat}.html")
