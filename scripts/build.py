import os
import pathlib
import shutil
import sys

SITE = pathlib.Path("_site")

# Each page: source file, output path in the site, the placeholder to find, the secret to read, and the replacement.
PAGES = [
    {
        "src": "index.html",
        "out": "index.html",
        "placeholder": "Fixing a problem with route planners.",
        "secret": "MAPKIT_TOKEN",
        "replacement": "Fixing a problem with route planners.",
    },
    {
        "src": "apple/route-planner.html",
        "out": "apple/route-planner.html",
        "placeholder": 'data-token="YOUR_MAPKIT_JS_TOKEN"',
        "secret": "MAPKIT_TOKEN",
        "replacement": 'data-token="{value}"',
    },
    {
        "src": "route-planner.html",
        "out": "route-planner.html",
        "placeholder": "key=YOUR_GOOGLE_MAPS_API_KEY&",
        "secret": "GOOGLE_MAPS_KEY",
        "replacement": "key={value}&",
    },
]

def main():
    if not pathlib.Path("styles.css").exists():
        sys.exit("styles.css not found")

    for page in PAGES:
        value = os.environ.get(page["secret"], "").strip()
        if not value:
            sys.exit(f"Secret {page['secret']} is missing or empty")

        html = pathlib.Path(page["src"]).read_text(encoding="utf-8")
        count = html.count(page["placeholder"])
        if count != 1:
            sys.exit(f"{page['src']}: expected the placeholder once, found {count}")

        html = html.replace(page["placeholder"], page["replacement"].replace("{value}", value))

        out_path = SITE / page["out"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(html, encoding="utf-8")
        shutil.copy("styles.css", out_path.parent / "styles.css")
        print(f"Built {out_path}")

if __name__ == "__main__":
    main()
