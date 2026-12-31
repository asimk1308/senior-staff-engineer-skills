#!/usr/bin/env python3
"""Build the website in docs/ from scripts/site.json. Uses only the standard library."""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = json.loads((ROOT / "scripts" / "site.json").read_text(encoding="utf-8"))
REPO = "https://github.com/asimk1308/senior-staff-engineer-skills"
BASE = "https://asimk1308.github.io/senior-staff-engineer-skills/"
SLUG = "asimk1308/senior-staff-engineer-skills"
AUTHOR = {"@type": "Person", "name": "Asim Khan", "url": "https://github.com/asimk1308"}

CSS = """:root{--bg:#fbfcfd;--ink:#142033;--soft:#4c5a70;--line:#d9e0e9;--card:#fff;--accent:#0b6b5f;--code:#0f1b2d;--codeink:#e8f0f8}
@media(prefers-color-scheme:dark){:root{--bg:#0f1b2d;--ink:#eaf0f8;--soft:#aebcd0;--line:#2a3b55;--card:#15243a;--accent:#6fd3c4;--code:#091220;--codeink:#e8f0f8}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}
header,main,footer{max-width:820px;margin:auto;padding:0 20px}header{display:flex;flex-wrap:wrap;gap:8px 20px;justify-content:space-between;padding-top:22px;padding-bottom:22px}
a{color:var(--accent)}header a{font-weight:600;text-decoration:none}h1{font-size:clamp(1.9rem,5vw,2.7rem);line-height:1.15;letter-spacing:-.02em;margin:28px 0 16px}
h2{font-size:1.35rem;line-height:1.3;margin:42px 0 12px}h3{font-size:1.05rem;margin:22px 0 4px}p{margin:0 0 14px}.lead{font-size:1.18rem;color:var(--soft)}
pre{background:var(--code);color:var(--codeink);padding:16px 18px;border-radius:10px;overflow-x:auto;font-size:.9rem;line-height:1.55}code{font-family:ui-monospace,Menlo,Consolas,monospace}
.list{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}.list li{padding:14px 0;border-bottom:1px solid var(--line)}.list a{font-weight:650}.list span{display:block;color:var(--soft)}
footer{border-top:1px solid var(--line);margin-top:56px;padding-top:20px;padding-bottom:40px;color:var(--soft);font-size:.93rem}li{margin-bottom:6px}"""

esc = html.escape


def page(path, title, description, body, data):
    """Wrap a page body in the shared HTML."""
    url = BASE + path
    up = "../" * path.count("/")
    ld = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False).replace("<", "\\u003c")
    text = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="{up or './'}icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}social-preview.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body>
<header><a href="{up or './'}">Software Engineering Skills</a><a href="{REPO}">View on GitHub</a></header>
<main>
{body}
</main>
<footer>Made by <a href="https://github.com/asimk1308">Asim Khan</a>. Free and open source under the MIT License. Last updated {SITE['updated']}. Not affiliated with Anthropic, OpenAI or Cursor.</footer>
</body>
</html>
"""
    return path + "index.html", text


def faq(items):
    return "<h2>Common questions</h2>\n" + "\n".join(f"<h3>{esc(q)}</h3>\n<p>{esc(a)}</p>" for q, a in items)


PLUGIN = f"/plugin marketplace add {SLUG}\n/plugin install asimkhan@asimk1308-skills"
COPILOT = f"copilot plugin marketplace add {SLUG}\ncopilot plugin install asimkhan@asimk1308-skills"
CODEX = f"codex plugin marketplace add {SLUG}\ncodex plugin add asimkhan@asimk1308-skills"


def install(name=None):
    pick = f" --skill asimkhan-{name}" if name else ""
    return f"""<h2>Install {'it' if name else 'them'}</h2>
<p>In Claude Code, install all seventeen as a plugin. Skill names start with <code>asimkhan</code>, for example <code>/asimkhan:{name or 'pr-review'}</code>:</p>
<pre><code>{PLUGIN}</code></pre>
<p>In GitHub Copilot, install the same plugin. VS Code shows the same names and finds plugins you install with the Copilot CLI:</p>
<pre><code>{COPILOT}</code></pre>
<p>In Codex:</p>
<pre><code>{CODEX}</code></pre>
<p>For Cursor, Gemini CLI and other agents that read <code>SKILL.md</code>, use the skills CLI. Skills carry the same prefix, for example <code>asimkhan-{name or 'pr-review'}</code>:</p>
<pre><code>npx skills add {SLUG}{pick}</code></pre>
<p>Pick one way to install, or every skill shows up twice.</p>"""


def build():
    files = {}
    skills = SITE["skills"]
    for name, s in skills.items():
        related = "\n".join(f'<li><a href="../{r}/">{r}</a><span>{esc(skills[r]["short"])}</span></li>' for r in s["related"])
        body = f"""<h1>{esc(s['h1'])}</h1>
<p class="lead">{esc(s['answer'])}</p>
<h2>What it does</h2>
<ul>
{chr(10).join(f'<li>{esc(x)}</li>' for x in s['does'])}
</ul>
<h2>Try saying</h2>
<pre><code>{esc(chr(10).join(s['say']))}</code></pre>
{install(name)}
{faq(s['faq'])}
<h2>Goes well with</h2>
<ul class="list">
{related}
</ul>
<p style="margin-top:22px"><a href="{REPO}/blob/main/skills/{name}/SKILL.md">Read the full {name} skill on GitHub</a></p>"""
        path, text = page(f"skills/{name}/", s["title"], s["meta"], body, {
            "@type": "SoftwareSourceCode", "name": name, "description": s["meta"], "url": f"{BASE}skills/{name}/",
            "codeRepository": REPO, "license": "https://opensource.org/license/mit", "author": AUTHOR,
            "isAccessibleForFree": True})
        files[path] = text
    rows = "\n".join(f'<li><a href="skills/{n}/">{n}</a><span>{esc(s["short"])}</span></li>' for n, s in skills.items())
    h = SITE["home"]
    body = f"""<h1>{esc(h['h1'])}</h1>
<p class="lead">{esc(h['answer'])}</p>
<p>Claude Code:</p>
<pre><code>{PLUGIN}</code></pre>
<p>GitHub Copilot:</p>
<pre><code>{COPILOT}</code></pre>
<p>Codex:</p>
<pre><code>{CODEX}</code></pre>
<p>Other agents:</p>
<pre><code>npx skills add {SLUG}</code></pre>
<h2>The seventeen skills</h2>
<ul class="list">
{rows}
</ul>
<h2>Who they are for</h2>
<ul>
{chr(10).join(f'<li>{esc(x)}</li>' for x in h['who'])}
</ul>
<h2>What they are based on</h2>
<p>Each skill was checked against published studies and Google's engineering guides. The <a href="{REPO}/blob/main/RESEARCH.md">research page</a> lists every source and its limits. The <a href="{REPO}/tree/main/evals">tests</a> are public too. No results are published yet.</p>
{install()}
{faq(h['faq'])}"""
    path, text = page("", h["title"], h["meta"], body, {
        "@type": "SoftwareSourceCode", "name": "Software Engineering Skills", "alternateName": "senior-staff-engineer-skills",
        "description": h["meta"], "url": BASE, "codeRepository": REPO, "license": "https://opensource.org/license/mit",
        "author": AUTHOR, "isAccessibleForFree": True})
    files[path] = text
    urls = [""] + [f"skills/{n}/" for n in skills]
    files["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                            + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{SITE['updated']}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    files["llms.txt"] = (f"# Software Engineering Skills\n\n> {h['answer']}\n\nInstall in Claude Code: `/plugin marketplace add {SLUG}`, then `/plugin install asimkhan@asimk1308-skills`\nInstall in GitHub Copilot: `copilot plugin marketplace add {SLUG}`, then `copilot plugin install asimkhan@asimk1308-skills`\nInstall in Codex: `codex plugin marketplace add {SLUG}`, then `codex plugin add asimkhan@asimk1308-skills`\nInstall in other agents: `npx skills add {SLUG}`\nSource: {REPO}\n\n## Skills\n\n"
                         + "".join(f"- [{n}]({BASE}skills/{n}/): {s['short']}\n" for n, s in skills.items()))
    return files


def main():
    files = build()
    if "--check" in sys.argv:
        stale = [n for n, t in files.items() if not (DOCS / n).is_file() or (DOCS / n).read_text(encoding="utf-8") != t]
        if stale:
            sys.exit(f"docs/ is out of date, run scripts/build_site.py: {', '.join(stale)}")
        print("docs/ is up to date")
        return
    for name, text in files.items():
        target = DOCS / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    for image in ("icon.png", "social-preview.png"):
        (DOCS / image).write_bytes((ROOT / "assets" / image).read_bytes())
    (DOCS / ".nojekyll").touch()
    print(f"built {len(files)} files")


if __name__ == "__main__":
    main()
