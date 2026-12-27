#!/usr/bin/env python3
"""Build the GitHub Pages site from README.md and docs/visual-guide.md.

Only stdlib and Python-Markdown are required. Output goes to _site/ (ignored).
"""
from __future__ import annotations

import html
import json
import posixpath
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path
from string import Template
from urllib.parse import unquote, urlsplit

import markdown

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_site"
REPO_URL = "https://github.com/tboydar/khazix-skills-zh-tw"
MERMAID_CDN = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs"
MERMAID_RE = re.compile(r'<pre><code class="language-mermaid">(.*?)</code></pre>', re.S)
SKILL_TABLE_RE = re.compile(r'<table>\s*<tr><td>\s*(.*?)\s*</td></tr>\s*</table>', re.S)
ATTR_RE = re.compile(r'(?P<prefix>\s(?:href|src)=")(?P<url>[^"]*)(?P<suffix>")')

PAGES = [
    {
        "source": "README.md",
        "output": "index.html",
        "title": "Khazix Skills（台灣正體中文版）",
        "description": "六個 MIT 授權 Agent Skill 的非官方台灣正體中文（zh-TW）本地化版本：agent-cast、leader、storage-analyzer、neat-freak、hv-analysis、khazix-writer。",
        "mermaid_count": 3,
    },
    {
        "source": "docs/visual-guide.md",
        "output": "visual-guide.html",
        "title": "視覺化圖解｜Khazix Skills（台灣正體中文版）",
        "description": "以 20 張 Mermaid 圖解、圖說、數據圖表與原創 SVG 圖示，看懂六個 Khazix Skill 怎麼選、怎麼用、怎麼運作。",
        "mermaid_count": 20,
    },
]

TEMPLATE = Template("""<!DOCTYPE html>
<html lang="zh-Hant-TW" data-mermaid-state="pending">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="$description">
<meta name="color-scheme" content="light">
<title>$title</title>
<link rel="icon" type="image/svg+xml" href="./assets/icons/leader.svg">
<style>
:root {
  color-scheme: light;
  --bg: #f1f5f9;
  --paper: #ffffff;
  --ink: #0f172a;
  --muted: #475569;
  --line: #cbd5e1;
  --accent: #0369a1;
  --accent-dark: #075985;
  --accent-soft: #e0f2fe;
  --radius: 16px;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 5rem; }
body {
  margin: 0;
  min-height: 100vh;
  background: linear-gradient(180deg, #e0f2fe 0, #f8fafc 320px);
  color: var(--ink);
  font-family: "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", system-ui, -apple-system, "Segoe UI", sans-serif;
  line-height: 1.75;
}
.site-header {
  position: sticky;
  top: 0;
  z-index: 10;
  background: rgba(255, 255, 255, 0.92);
  border-bottom: 1px solid var(--line);
  backdrop-filter: blur(10px);
}
.site-header-inner {
  max-width: 1040px;
  margin: 0 auto;
  padding: 0.7rem 1.25rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  flex-wrap: wrap;
}
.brand {
  color: var(--ink);
  font-weight: 700;
  text-decoration: none;
  font-size: 1.02rem;
}
.brand span {
  display: inline-block;
  margin-left: 0.3rem;
  padding: 0.05rem 0.45rem;
  border-radius: 999px;
  background: var(--accent-soft);
  color: var(--accent-dark);
  font-size: 0.78rem;
  vertical-align: middle;
}
.site-nav { display: flex; flex-wrap: wrap; gap: 0.35rem; }
.site-nav a {
  color: var(--muted);
  text-decoration: none;
  padding: 0.3rem 0.7rem;
  border-radius: 999px;
  font-size: 0.92rem;
}
.site-nav a:hover { background: #f1f5f9; color: var(--ink); }
.site-nav a[aria-current="page"] { background: var(--accent-soft); color: var(--accent-dark); font-weight: 600; }
.page {
  max-width: 1040px;
  margin: 2rem auto 3rem;
  padding: 0 1rem;
}
.markdown-body {
  background: var(--paper);
  border: 1px solid #e2e8f0;
  border-radius: var(--radius);
  box-shadow: 0 12px 32px rgba(15, 23, 42, 0.07);
  padding: 2.2rem clamp(1.1rem, 4vw, 3rem);
  overflow-wrap: break-word;
}
.markdown-body h1 { font-size: clamp(1.75rem, 3.2vw, 2.35rem); line-height: 1.3; margin: 0 0 1rem; }
.markdown-body h2 { margin-top: 2.5rem; padding-bottom: 0.4rem; border-bottom: 2px solid var(--accent-soft); font-size: 1.55rem; }
.markdown-body h3 { margin-top: 1.9rem; font-size: 1.22rem; }
.markdown-body h4 { margin-top: 1.2rem; }
.markdown-body a { color: var(--accent); text-underline-offset: 0.2em; }
.markdown-body a:hover { color: var(--accent-dark); }
.markdown-body code {
  font-family: ui-monospace, SFMono-Regular, Consolas, "Liberation Mono", monospace;
  background: #f1f5f9;
  padding: 0.15em 0.35em;
  border-radius: 6px;
  font-size: 0.9em;
}
.markdown-body pre {
  background: #0f172a;
  color: #e2e8f0;
  padding: 1rem 1.1rem;
  border-radius: 12px;
  overflow-x: auto;
  line-height: 1.6;
}
.markdown-body pre code { background: transparent; color: inherit; padding: 0; font-size: 0.88em; }
.markdown-body pre.mermaid {
  background: #ffffff;
  color: inherit;
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 1rem;
  text-align: center;
  overflow-x: auto;
  white-space: pre;
  font-size: 0.95rem;
}
.markdown-body pre.mermaid svg { max-width: 100%; height: auto; }
.markdown-body blockquote {
  margin: 1.2rem 0;
  padding: 0.65rem 1rem;
  border-left: 4px solid #38bdf8;
  background: #f0f9ff;
  color: #0c4a6e;
  border-radius: 0 8px 8px 0;
}
.markdown-body blockquote p { margin: 0.35rem 0; }
.markdown-body .table-wrap { overflow-x: auto; margin: 1rem 0; }
.markdown-body table { border-collapse: collapse; width: 100%; font-size: 0.95rem; }
.markdown-body th, .markdown-body td { border: 1px solid var(--line); padding: 0.55rem 0.75rem; text-align: left; vertical-align: top; }
.markdown-body th { background: #f1f5f9; }
.markdown-body tr:nth-child(even) td { background: #f8fafc; }
.markdown-body .skill-card {
  margin: 1.6rem 0;
  padding: 0.2rem 1.25rem 1rem;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-left: 4px solid #38bdf8;
  border-radius: 12px;
}
.markdown-body .skill-card > h3 { margin-top: 1.15rem; }
.markdown-body img { max-width: 100%; height: auto; }
.markdown-body hr { border: 0; border-top: 1px solid var(--line); margin: 2.2rem 0; }
.site-footer { margin-top: 1.8rem; padding-top: 1.1rem; border-top: 1px solid var(--line); color: var(--muted); font-size: 0.88rem; text-align: center; }
.site-footer p { margin: 0.4rem 0; }
.site-footer a { color: var(--accent); }
.mermaid-note { margin-top: 0.5rem; color: #475569; font-size: 0.85rem; }
@media (max-width: 640px) {
  .site-header-inner { align-items: flex-start; flex-direction: column; gap: 0.35rem; }
  .markdown-body { padding: 1.15rem; }
  .page { margin: 1rem auto 2rem; padding: 0 0.6rem; }
}
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
</style>
</head>
<body>
<header class="site-header">
  <div class="site-header-inner">
    <a class="brand" href="./index.html">🧰 Khazix Skills <span>zh-TW</span></a>
    <nav class="site-nav" aria-label="主導覽">
      <a href="./index.html"$index_active>首頁</a>
      <a href="./visual-guide.html"$guide_active>視覺化導覽</a>
      <a href="https://github.com/tboydar/khazix-skills-zh-tw">GitHub</a>
      <a href="https://github.com/tboydar/khazix-skills-zh-tw/releases">Releases</a>
    </nav>
  </div>
</header>
<main class="page">
  <article class="markdown-body">
$content
  </article>
  <footer class="site-footer">
    <p>非官方台灣正體中文（zh-TW）本地化版本 · 外掛版本 <code>$version</code> · 上游原作 <a href="https://github.com/KKKKhazix">@KKKKhazix</a> · 在地維護 <a href="https://github.com/tboydar">@tboydar</a></p>
    <p><a href="./index.html">首頁</a> · <a href="./visual-guide.html">視覺化導覽</a> · <a href="https://github.com/tboydar/khazix-skills-zh-tw/blob/main/CHANGELOG.md">更新紀錄</a> · <a href="https://github.com/tboydar/khazix-skills-zh-tw/blob/main/LICENSE">MIT License</a></p>
  </footer>
</main>
<noscript><p class="mermaid-note" style="text-align:center">Mermaid 圖表需要 JavaScript 才能在瀏覽器渲染；原始碼仍保留在頁面中。</p></noscript>
<script type="module">
  import mermaid from '$mermaid_cdn';
  mermaid.initialize({
    startOnLoad: false,
    securityLevel: 'strict',
    theme: 'default',
    fontFamily: '"Noto Sans TC", "PingFang TC", "Microsoft JhengHei", system-ui, sans-serif'
  });
  try {
    await mermaid.run({ querySelector: 'pre.mermaid' });
    document.documentElement.dataset.mermaidState = 'rendered';
  } catch (error) {
    document.documentElement.dataset.mermaidState = 'error';
    console.error('Mermaid render failed:', error);
  }
</script>
</body>
</html>
""")


def github_slugify(value: str, separator: str) -> str:
    """Approximate GitHub heading anchors (keep leading hyphens from emoji prefixes)."""
    value = re.sub(r"[^\w\s-]", "", value.lower(), flags=re.UNICODE)
    return re.sub(r"\s", separator, value)


def rewrite_url(url: str, source_rel: str) -> str:
    if not url or url.startswith("#") or url.startswith("//"):
        return url
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url):
        return url
    parts = urlsplit(url)
    if not parts.path:
        return url
    resolved = posixpath.normpath(
        posixpath.join(posixpath.dirname(source_rel), unquote(parts.path))
    )
    suffix = (("?" + parts.query) if parts.query else "") + (
        ("#" + parts.fragment) if parts.fragment else ""
    )
    if resolved == "README.md":
        return "./index.html" + suffix
    if resolved == "docs/visual-guide.md":
        return "./visual-guide.html" + suffix
    if resolved.startswith("docs/assets/"):
        return "./assets/" + resolved[len("docs/assets/"):] + suffix
    if resolved.startswith("..") or resolved.startswith("/"):
        raise ValueError(f"Link escapes repository: {url} ({source_rel})")
    return f"{REPO_URL}/blob/main/{resolved}{suffix}"


def render_body(source_rel: str) -> str:
    text = (ROOT / source_rel).read_text(encoding="utf-8")
    # README puts Markdown content inside raw HTML wrappers. Turn the six
    # single-cell skill tables into divs that md_in_html can process, otherwise
    # their headings, blockquotes and lists would pass through as raw text.
    text, skill_cards = SKILL_TABLE_RE.subn(
        lambda m: '<div class="skill-card" markdown="1">\n\n' + m.group(1) + "\n\n</div>",
        text,
    )
    if source_rel == "README.md" and skill_cards != 6:
        raise ValueError(f"Expected 6 skill cards in README.md, found {skill_cards}")
    text = text.replace('<div align="center">', '<div align="center" markdown="1">')
    md = markdown.Markdown(
        extensions=["extra", "toc", "sane_lists", "md_in_html"],
        extension_configs={"toc": {"slugify": github_slugify}},
    )
    body = md.convert(text)
    body = MERMAID_RE.sub(lambda m: '<pre class="mermaid">' + m.group(1) + "</pre>", body)
    if "language-mermaid" in body:
        raise ValueError(f"Unconverted Mermaid block in {source_rel}")
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace(
        "</table>", "</table></div>"
    )
    body = ATTR_RE.sub(
        lambda m: m.group("prefix") + rewrite_url(m.group("url"), source_rel) + m.group("suffix"),
        body,
    )
    return body


class PageInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.assets: list[str] = []
        self.mermaid_blocks = 0
        self.has_module_script = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        if data.get("id"):
            self.ids.add(data["id"])
        if tag == "a" and data.get("name"):
            self.ids.add(data["name"])
        if tag == "a" and data.get("href"):
            self.links.append(data["href"])
        if tag in {"img", "link"} and data.get("src"):
            self.assets.append(data["src"])
        if tag == "link" and data.get("href"):
            self.assets.append(data["href"])
        if tag == "pre" and data.get("class") == "mermaid":
            self.mermaid_blocks += 1
        if tag == "script" and data.get("type") == "module":
            self.has_module_script = True


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    plugin = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"][0]
    version = plugin["version"]

    pages: dict[str, tuple[str, PageInspector]] = {}
    for page in PAGES:
        body = render_body(page["source"])
        output = page["output"]
        page_html = TEMPLATE.substitute(
            title=html.escape(page["title"]),
            description=html.escape(page["description"]),
            content=body,
            version=html.escape(version),
            index_active=' aria-current="page"' if output == "index.html" else "",
            guide_active=' aria-current="page"' if output == "visual-guide.html" else "",
            mermaid_cdn=MERMAID_CDN,
        )
        (OUT / output).write_text(page_html, encoding="utf-8", newline="\n")
        inspector = PageInspector()
        inspector.feed(page_html)
        inspector.close()
        pages[output] = (page_html, inspector)

    assets_src = ROOT / "docs" / "assets"
    shutil.copytree(assets_src, OUT / "assets")

    errors: list[str] = []
    allowed_outputs = {page["output"] for page in PAGES}
    for page in PAGES:
        output = page["output"]
        _, inspector = pages[output]
        if inspector.mermaid_blocks != page["mermaid_count"]:
            errors.append(
                f"{output}: expected {page['mermaid_count']} Mermaid blocks, found {inspector.mermaid_blocks}"
            )
        if not inspector.has_module_script:
            errors.append(f"{output}: Mermaid module script missing")
        for href in inspector.links:
            if href.startswith("#"):
                target, fragment = output, href[1:]
            elif href.startswith("./") and href[2:].split("#", 1)[0] in allowed_outputs:
                target, _, fragment = href[2:].partition("#")
            elif href.startswith("./assets/"):
                if not (OUT / unquote(href[2:].split("#", 1)[0])).is_file():
                    errors.append(f"{output}: missing asset {href}")
                continue
            elif re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href) or href.startswith("//"):
                continue
            else:
                errors.append(f"{output}: unexpected relative link {href}")
                continue
            if fragment:
                target_ids = pages[target][1].ids
                if unquote(fragment) not in target_ids:
                    errors.append(f"{output}: broken anchor {href}")
        for src in inspector.assets:
            if src.startswith("./assets/"):
                if not (OUT / unquote(src[2:])).is_file():
                    errors.append(f"{output}: missing asset {src}")
            elif not (re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", src) or src.startswith("//")):
                errors.append(f"{output}: unexpected asset path {src}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(
        f"Built {len(PAGES)} pages to {OUT.relative_to(ROOT)}: "
        + ", ".join(
            f"{p['output']} ({pages[p['output']][1].mermaid_blocks} Mermaid blocks)"
            for p in PAGES
        )
        + f"; version {version}; all local links and assets validated"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())