"""Copy all of robingood.com/music into docs/ and keep a full-size copy of every cover.

Runs on GitHub every week. robingood.com is the main site. This repository is
the safe twin: if robingood.com ever disappears, docs/ still has the whole
archive (playlists, recorded DJ sets with photos and posters, influences,
listener tracks, my crate), published by GitHub Pages.

What it copies:
- every file named in robingood.com/music/backup-files.txt
  ("Deploy to Pair" writes that list each time Robin uploads the site)
- the published listener tracks and play counts (data/published.json, data/plays.json)
- a full-size copy of every playlist cover, made from Spotify's images

It never deletes anything from docs/. A file that leaves the site stays here.
The mailbox code (music/api/) is not copied: it only works on robingood.com.
"""
import io
import json
import os
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request

from PIL import Image

SITE = "https://robingood.com/music/"
DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
UA = {"User-Agent": "GGDJ-Music-Archive-mirror/2.0"}
NOTE = '<!-- Copy of https://robingood.com/music/ kept on GitHub by Robin Good. -->\n'


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def site(path):
    return SITE + urllib.parse.quote(path)


def changed_flag(value):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"changed={'yes' if value else 'no'}\n")


def write_if_new(path, data):
    """Write data to docs/path. Returns True if the file was new or different."""
    out = DOCS / path
    if out.exists() and out.read_bytes() == data:
        return False
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    return True


def home_page(data):
    """In this copy the covers come from our own folder, never from Spotify."""
    html = data.decode("utf-8")
    html = html.replace(
        "esc(p.big || ('covers/' + p.id + '.jpg'))",
        "esc('covers/' + p.id + '.jpg')",
    )
    return (NOTE + html).encode("utf-8")


def save_covers(overwrite):
    sources = json.loads((DOCS / "cover-sources.json").read_text())
    ok, failed = 0, []
    for pid, urls in sources.items():
        out = DOCS / "covers" / f"{pid}.jpg"
        try:
            if len(urls) == 1:
                img = Image.open(io.BytesIO(get(urls[0]))).convert("RGB")
                img = img.resize((640, 640)) if img.size != (640, 640) else img
            else:
                img = Image.new("RGB", (600, 600))
                for i, u in enumerate(urls[:4]):
                    tile = Image.open(io.BytesIO(get(u))).convert("RGB").resize((300, 300))
                    img.paste(tile, ((i % 2) * 300, (i // 2) * 300))
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=86)
            if overwrite or not out.exists():
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(buf.getvalue())
            ok += 1
        except Exception as e:  # keep the old cover if Spotify fails
            failed.append(pid)
            if not out.exists():
                try:
                    out.write_bytes(get(site(f"covers/{pid}.jpg")))
                except Exception:
                    pass
            print("cover problem", pid, e, file=sys.stderr)
    print(f"covers checked: {ok}, problems: {len(failed)}")


def main():
    DOCS.mkdir(exist_ok=True)
    try:
        names = get(SITE + "backup-files.txt").decode("utf-8").split()
    except urllib.error.HTTPError as e:
        print("No backup-files.txt on robingood.com yet:", e, file=sys.stderr)
        names = ["index.html", "cover-sources.json", "tracks.json", "assets/wordmark.svg"]

    changed, problems = [], []
    for name in names:
        if name.startswith("covers/"):
            continue  # the full-size covers below are better than the site's small copies
        try:
            data = get(site(name))
        except Exception as e:
            problems.append(name)
            print("could not copy", name, e, file=sys.stderr)
            continue
        if name == "index.html":
            data = home_page(data)
        if write_if_new(name, data):
            changed.append(name)

    for name in ["data/published.json", "data/plays.json"]:
        try:
            if write_if_new(name, get(site(name))):
                changed.append(name)
        except Exception as e:
            print("not copied", name, e, file=sys.stderr)

    if "cover-sources.json" in changed or not (DOCS / "covers").exists():
        save_covers(overwrite=True)
    else:
        missing = [p for p in json.loads((DOCS / "cover-sources.json").read_text())
                   if not (DOCS / "covers" / f"{p}.jpg").exists()]
        if missing:
            save_covers(overwrite=False)
            changed.append("covers")

    (DOCS / ".nojekyll").write_text("")
    print(f"files on the list: {len(names)}, new or changed: {len(changed)}, problems: {len(problems)}")
    for n in changed[:40]:
        print("  changed:", n)
    changed_flag(bool(changed))


if __name__ == "__main__":
    main()
