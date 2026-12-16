import argparse
import json
import re
import sys
import urllib.parse
import urllib.request

API = "https://api.modrinth.com/v2"
HEADERS = {"User-Agent": "kidou-skill/1.0"}


def get(path):
    request = urllib.request.Request(API + path, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def versions(slug, loader, game_version):
    query = urllib.parse.urlencode({
        "loaders": json.dumps([loader]),
        "game_versions": json.dumps([game_version]),
    })
    return get(f"/project/{urllib.parse.quote(slug)}/version?{query}")


def entry_name(title, taken):
    base = re.sub(r"[^A-Za-z0-9]+", "", re.sub(r"\(.*?\)|\[.*?\]", "", title).title()) or "Mod"
    name = base
    while name in taken:
        name += "X"
    taken.add(name)
    return name


def pattern(filename):
    return re.sub(r"([.+])", r"\\\1", filename)


def main():
    parser = argparse.ArgumentParser(description="Print kidou-mods.yml entries for Modrinth mods.")
    parser.add_argument("slugs", nargs="+", help="Modrinth project slugs, as in modrinth.com/mod/<slug>")
    parser.add_argument("--pin", action="append", default=[], help="pin this exact file name; repeat for each mod")
    parser.add_argument("--pin-latest", action="store_true", help="pin every mod to its current newest file")
    parser.add_argument("--loader", default="fabric")
    parser.add_argument("--game-version", default="1.21.1")
    args = parser.parse_args()

    pins = set(args.pin)
    used_pins = set()
    taken = set()
    failed = False
    for slug in args.slugs:
        try:
            project = get(f"/project/{urllib.parse.quote(slug)}")
            found = sorted(versions(slug, args.loader, args.game_version),
                           key=lambda v: v["date_published"], reverse=True)
        except urllib.error.HTTPError as error:
            print(f"# {slug}: not found on Modrinth ({error.code})", file=sys.stderr)
            failed = True
            continue
        files = [f for v in found for f in v["files"] if f["filename"].endswith(".jar")]
        pinned = [f for f in files if f["filename"] in pins]
        used_pins.update(f["filename"] for f in pinned)
        chosen = pinned[0] if pinned else next((f for f in files if f.get("primary")), files[0] if files else None)
        if chosen is None:
            print(f"# {slug}: no {args.loader} {args.game_version} version", file=sys.stderr)
            failed = True
            continue
        print(f"{entry_name(project['title'], taken)}:")
        print("  type: modrinth")
        print(f'  id: "{project["slug"]}"')
        if pinned or args.pin_latest:
            print(f"  match: '{pattern(chosen['filename'])}'")
        print()
    for pin in sorted(pins - used_pins):
        print(f"# pin {pin}: no such file in a {args.loader} {args.game_version} version of the given mods", file=sys.stderr)
        failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
