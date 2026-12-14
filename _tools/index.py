#!/usr/bin/env python3
"""Write index.html: one entry for every top-level folder that holds a site.

Run from the repository root (publish.sh does). A folder is a site when it has
an index.html; its entry shows the title of that page. Nothing is kept
elsewhere, so removing a folder removes its entry.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>tfcollinsinc documentation</title>
<style>
  :root {{ color-scheme: light dark; --fg: #1c2330; --dim: #5b6676; --rule: #d9dee6;
           --bg: #ffffff; --link: #0b5cad; --hover: #f3f6fa; }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --fg: #e4e8ee; --dim: #9aa5b4; --rule: #2c3440; --bg: #12161c;
             --link: #7ab8ff; --hover: #1a2029; }}
  }}
  body {{ margin: 0; background: var(--bg); color: var(--fg);
          font: 16px/1.5 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
  main {{ max-width: 46rem; margin: 0 auto; padding: 4rem 1.5rem; }}
  h1 {{ font-size: 1.5rem; font-weight: 600; margin: 0 0 .25rem; }}
  p.lead {{ color: var(--dim); margin: 0 0 2rem; }}
  ul {{ list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--rule); }}
  li {{ border-bottom: 1px solid var(--rule); }}
  li a {{ display: block; padding: .85rem .5rem; color: inherit; text-decoration: none; }}
  li a:hover, li a:focus-visible {{ background: var(--hover); }}
  .name {{ color: var(--link); font-weight: 600;
           font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: .95rem; }}
  .title {{ display: block; color: var(--dim); font-size: .9rem; }}
</style>
</head>
<body>
<main>
<h1>Documentation</h1>
<p class="lead">Rendered documentation of the projects in the tfcollinsinc organization.</p>
<ul>
{entries}
</ul>
</main>
</body>
</html>
"""

ENTRY = ('<li><a href="{name}/"><span class="name">{name}</span>'
         '<span class="title">{title}</span></a></li>')


def title_of(page):
    m = re.search(r"<title>(.*?)</title>", page.read_text(encoding="utf-8", errors="replace"),
                  re.S | re.I)
    return " ".join(html.unescape(m.group(1)).split()) if m else ""


def main():
    sites = sorted((d for d in ROOT.iterdir()
                    if d.is_dir() and d.name[0] not in "._" and (d / "index.html").is_file()),
                   key=lambda d: d.name.lower())
    entries = "\n".join(ENTRY.format(name=html.escape(d.name, quote=True),
                                     title=html.escape(title_of(d / "index.html")))
                        for d in sites)
    (ROOT / "index.html").write_text(PAGE.format(entries=entries), encoding="utf-8")
    print(f"index.html: {len(sites)} site(s): {', '.join(d.name for d in sites)}")


if __name__ == "__main__":
    main()
