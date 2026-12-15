#!/usr/bin/env python3
"""Count the code in my public repos and redraw the languages banner.

Usage: python3 scripts/languages.py
Set GITHUB_TOKEN to raise the API rate limit. Needs git and Python 3.9+.
"""
import collections
import datetime
import json
import math
import os
import pathlib
import re
import subprocess
import tempfile
import urllib.request
from xml.sax.saxutils import escape

import planets

USER = "ridiansyah"
ROOT = pathlib.Path(__file__).resolve().parent.parent
TOP = 10
# Hand-written files rarely get this big, bundled libraries often do.
SUSPICIOUS = 100_000

LANGUAGES = {
    "js": "JavaScript", "jsx": "JavaScript", "mjs": "JavaScript", "cjs": "JavaScript",
    "ts": "TypeScript", "tsx": "TypeScript", "vue": "Vue", "svelte": "Svelte", "astro": "Astro",
    "css": "CSS", "scss": "SCSS", "less": "Less", "html": "HTML", "mdx": "MDX",
    "java": "Java", "kt": "Kotlin", "swift": "Swift", "dart": "Dart",
    "cs": "C#", "cpp": "C++", "c": "C", "go": "Go", "rs": "Rust",
    "php": "PHP", "py": "Python", "rb": "Ruby", "sh": "Shell", "bat": "Batch",
}

# Code I did not write by hand: dependencies, build output, generated files.
NOT_MINE = re.compile(
    r"(^|/)(node_modules|vendor|\.yarn|dist|build|platforms|\.output|\.nuxt|\.next|ios|obj|user_guide|system|unityref)/"
    r"|\.min\.|designer\.cs$|\.d\.ts$|gradlew|reportWebVitals|CircleImageView-master",
    re.I,
)

# The Vuexy admin template, shared by two repos.
VUEXY = (
    r"^src/(assets|components/@vuexy|layouts|@fake-db|utility"
    r"|redux/(storeConfig|actions/customizer|reducers/customizer))"
)

# Templates and framework files that sit in folders only one repo has.
NOT_MINE_IN = {
    "FILKOM-Dosen-Apps": r"^www/(addon|themes)/",
    "SIK-RPL": r"^(assets/|application/(config|views/errors)/|index\.php"
               r"|application/controllers/Welcome|.*index\.html$)",
    "open-warta": VUEXY,
    "reactadmin-starter": VUEXY,
    "inspection-app": r"^backend/(bootstrap|public|tests|database/factories|app/(Providers|Exceptions|Console))/",
}


def list_repos():
    repos, page = [], 1
    while True:
        request = urllib.request.Request(
            f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "languages-banner"},
        )
        if token := os.environ.get("GITHUB_TOKEN"):
            request.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(request, timeout=30) as response:
            batch = json.load(response)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    # The profile repo only holds this banner and its generator.
    return sorted(r["name"] for r in repos if not r["fork"] and not r["private"] and r["name"] != USER)


def count_bytes(repos):
    totals, seen = collections.Counter(), set()
    with tempfile.TemporaryDirectory() as tmp:
        for repo in repos:
            path = f"{tmp}/{repo}"
            # A failed clone stops the run, so the banner never shows partial numbers.
            subprocess.run(
                ["git", "clone", "-q", "--bare", "--depth", "1", f"https://github.com/{USER}/{repo}.git", path],
                check=True,
            )
            if subprocess.run(["git", "-C", path, "rev-parse", "-q", "--verify", "HEAD"], capture_output=True).returncode:
                continue  # empty repo
            tree = subprocess.run(
                ["git", "-C", path, "ls-tree", "-r", "-l", "-z", "HEAD"], check=True, capture_output=True
            ).stdout.decode("utf-8", "replace")
            local = re.compile(NOT_MINE_IN.get(repo, r"(?!)"))
            for entry in filter(None, tree.split("\0")):
                meta, name = entry.split("\t", 1)
                _, _, blob, size = meta.split()
                language = LANGUAGES.get(name.rsplit(".", 1)[-1].lower())
                # A file copied between repos counts once.
                if not language or size == "-" or blob in seen or NOT_MINE.search(name) or local.search(name):
                    continue
                seen.add(blob)
                if int(size) > SUSPICIOUS:
                    # ascii() keeps a line break in a file name from starting a new workflow command.
                    print(f"::warning::{repo}: {ascii(name)} is {int(size) // 1000} KB. If it is a library, add it to NOT_MINE.")
                totals[language] += int(size)
    return totals


def to_shares(totals):
    whole = sum(totals.values())
    if not whole:
        raise SystemExit("No code found, banner left unchanged.")
    top = totals.most_common(TOP)
    shares = [(name, round(100 * size / whole, 1)) for name, size in top]
    rest = round(100 * (whole - sum(size for _, size in top)) / whole, 1)
    return [s for s in shares if s[1] > 0] + ([("Other", rest)] if rest > 0 else [])


STYLE = (ROOT / "scripts/banner.css").read_text().rstrip()
SPARK = "M 0 -13 C .6 -2.2 2.2 -.6 13 0 C 2.2 .6 .6 2.2 0 13 C -.6 2.2 -2.2 .6 -13 0 C -2.2 -.6 -.6 -2.2 0 -13 Z"

DESKTOP = {
    "file": "languages.svg", "width": 1200, "height": 392, "margin": 48,
    "rows": [(11, 248)], "scale": 12.8, "font": 20, "label": (56, 13),
    "notes": [(354, 13, "Share of code bytes, {month} {year}. Private and organization repos, forks, templates and libraries are not counted.")],
    "stars": [(372, 40, 1, 4.0, 1.7), (548, 96, 1.2, 3.2, 1.9), (770, 52, 1.3, 3.5, 1.0), (905, 128, 0.9, 4.2, 2.9),
              (950, 66, 1.1, 3.1, 1.8), (1128, 112, 1.4, 3.8, 0.6), (1090, 350, 1, 4.4, 2.2)],
    "sparks": [(770, 52, 0.9, 5.6, 3.9), (1128, 112, 1.1, 6.8, 0.9)],
}
MOBILE = {
    "file": "languages-mobile.svg", "width": 600, "height": 776, "margin": 42,
    "rows": [(3, 264), (4, 446), (4, 608)], "scale": 13.5, "font": 23, "label": (58, 18),
    "notes": [(718, 17, "Share of code bytes, {mon} {year}. Private and org"), (742, 17, "repos, forks, templates, libraries not counted.")],
    "stars": [(290, 88, 1.4, 3.2, 1.9), (545, 96, 1.6, 3.8, 0.6), (300, 120, 1.2, 4.0, 1.7), (530, 372, 1.4, 3.5, 1.0),
              (556, 540, 1.5, 4.2, 2.9)],
    "sparks": [(545, 96, 1.3, 6.8, 0.9), (556, 540, 1.1, 5.6, 3.9)],
}


def slot_widths(row, scale, font):
    return [
        max(2 * scale * math.sqrt(share) * planets.reach(name), len(name) * font * 0.52, font * 2.5)
        for name, share in row
    ]


def render(layout, shares, today):
    width, height, margin, font = (layout[k] for k in ("width", "height", "margin", "font"))
    rows, rest = [], list(shares)
    for size, baseline in layout["rows"]:
        rows.append((rest[:size], baseline))
        rest = rest[size:]

    # One scale for every planet keeps areas comparable. Shrink it until all rows fit.
    scale, ceiling = layout["scale"], layout["label"][0] + 12
    for row, baseline in rows:
        for name, share in row:
            scale = min(scale, (baseline - ceiling) / (planets.rise(name) * math.sqrt(share)))
        ceiling = baseline + font * 3 + 10
    room = width - 2 * margin
    while scale > 4 and any(sum(slot_widths(row, scale, font)) + 10 * (len(row) - 1) > room for row, _ in rows):
        scale -= 0.2

    out = []
    for x, y, r, duration, delay in layout["stars"]:
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EDEAE3" opacity=".5" class="pulse" style="animation-duration:{duration}s;animation-delay:-{delay}s"/>')
    for x, y, size, duration, delay in layout["sparks"]:
        out.append(f'<g transform="translate({x} {y}) scale({size})"><path class="spark" fill="#FFF6E8" d="{SPARK}" style="animation-duration:{duration}s;animation-delay:-{delay}s"/></g>')
    y, size = layout["label"]
    out.append(f'<text x="{margin}" y="{y}" class="mono" font-size="{size}" letter-spacing="1.5" fill="#9AA0AA">LANGUAGES, ALL TIME</text>')
    out.append(f'<text x="{width - margin}" y="{y}" class="mono" font-size="{size}" letter-spacing="1.5" fill="#9AA0AA" text-anchor="end">PUBLIC REPOS ONLY</text>')

    for row, baseline in rows:
        widths = slot_widths(row, scale, font)
        gap = (room - sum(widths)) / (len(row) - 1) if len(row) > 1 else 0
        left = margin
        for (name, share), slot in zip(row, widths):
            x, r = left + slot / 2, scale * math.sqrt(share)
            out += planets.draw(name, x, baseline - r, r)
            out.append(f'<text x="{x:.1f}" y="{baseline + font * 1.75:.1f}" class="serif" font-size="{font}" fill="#EDEAE3" text-anchor="middle">{escape(name)}</text>')
            out.append(f'<text x="{x:.1f}" y="{baseline + font * 3:.1f}" class="mono" font-size="{font * 0.8:.1f}" fill="#9AA0AA" text-anchor="middle">{share}%</text>')
            left += slot + gap
    for y, size, text in layout["notes"]:
        text = text.format(month=today.strftime("%B"), mon=today.strftime("%b"), year=today.year)
        out.append(f'<text x="{margin}" y="{y}" class="mono" font-size="{size}" fill="#9AA0AA">{text}</text>')

    body = "\n".join(f"    {line}" for line in out)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="t d">
  <!-- Generated by scripts/languages.py. Edit that file, not this one. -->
  <title id="t">Languages, all time</title>
  <desc id="d">Share of code bytes by language, public repos only: {escape(sentence(shares))}.</desc>
  <style>
{STYLE}
  </style>
  <defs>
    <clipPath id="frame"><rect width="{width}" height="{height}" rx="16"/></clipPath>
    <clipPath id="body"><circle r="1"/></clipPath>
    <radialGradient id="shade" cx=".34" cy=".3" r=".82">
      <stop offset=".4" stop-color="#0B0E17" stop-opacity="0"/>
      <stop offset="1" stop-color="#0B0E17" stop-opacity=".55"/>
    </radialGradient>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{width}" height="{height}" fill="#0B0E17"/>
    <rect x=".75" y=".75" width="{width - 1.5}" height="{height - 1.5}" rx="15.25" fill="none" stroke="#2A3142" stroke-width="1.5"/>
{body}
  </g>
</svg>
"""


def sentence(shares):
    return ", ".join(f"{name} {share}%" for name, share in shares)


def update_readme(shares, today):
    path = ROOT / "README.md"
    alt = f"Languages, all time, public repos only, by share of code bytes: {sentence(shares)}. {today:%B %Y}."
    block = (
        "<!-- languages:start -->\n"
        '<p><picture><source media="(max-width: 600px)" srcset="assets/languages-mobile.svg" />'
        f'<img align="top" src="assets/languages.svg" width="100%" alt="{escape(alt)}" /></picture></p>\n'
        "<!-- languages:end -->"
    )
    text, found = re.subn(
        r"<!-- languages:start -->.*?<!-- languages:end -->", lambda _: block, path.read_text(), flags=re.S
    )
    if found != 1:
        raise SystemExit("README.md needs exactly one languages:start / languages:end block.")
    path.write_text(text)


def main():
    today = datetime.datetime.now(datetime.timezone.utc).date()
    shares = to_shares(count_bytes(list_repos()))
    for layout in (DESKTOP, MOBILE):
        (ROOT / "assets" / layout["file"]).write_text(render(layout, shares, today))
    update_readme(shares, today)
    print(sentence(shares))


if __name__ == "__main__":
    main()
