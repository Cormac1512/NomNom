import json
import os
import requests

from numerize import numerize

OWNER = "zencq"
REPO = "NomNom"

OUTPUT_DIR = "gh-pages/badges/downloads"
PER_PAGE = 100  # max allowed by GitHub


def fetch_all_releases():
    releases = []
    # ⚡ Bolt: Use a session to reuse TCP connections and TLS handshakes.
    # ⚡ Bolt: Rely on `response.links` instead of an empty page
    #          to prevent redundant GitHub API requests.
    url = f"https://api.github.com/repos/{OWNER}/{REPO}/releases"

    with requests.Session() as session:
        while url:
            params = {"per_page": PER_PAGE} if "page=" not in url else None
            response = session.get(url, params=params)
            response.raise_for_status()

            releases.extend(response.json())
            url = response.links.get("next", {}).get("url")

    return releases


def generate_downloads_json(releases):
    total = 0

    # Get download counts for all releases.
    for release in releases:
        tag = release.get("tag_name") or f"release-{release.get('id')}"
        # exclude metadata file
        tag_downloads = sum(
            asset["download_count"]
            for asset in release.get("assets", [])
            if asset.get("content_type") != "application/json"
        )

        total += tag_downloads  # update total to write at the end

        badge = get_badge_schema(tag_downloads, tag=tag)
        write_json(badge, tag=tag)

    badge = get_badge_schema(total)
    write_json(badge)


def write_json(badge, tag=None):
    f_name = f"{tag}.json" if tag else "total.json"
    with open(os.path.join(OUTPUT_DIR, f_name), "w") as f:
        json.dump(badge, f)


def get_badge_schema(count, tag=None) -> dict:
    return {
        "schemaVersion": 1,
        "label": f"downloads@{tag}" if tag else "downloads",
        "message": str(numerize.numerize(count, 1)),
        "color": "green",
        "namedLogo": "github",
    }


if __name__ == "__main__":
    # Ensure output directory exists.
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    releases = fetch_all_releases()
    generate_downloads_json(releases)
