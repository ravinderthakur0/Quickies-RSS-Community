"""Refresh compact selection metadata after a reviewed publisher pack edit."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def allowed(feed):
    return (feed.get("appImportAllowed") is True
            and feed.get("rightsStatus") in {"approved", "verified", "permitted", "licensed"}
            and feed.get("usagePermission", "approved") == "approved"
            and feed.get("enabled", True) is True
            and not feed.get("removed") and not feed.get("blocked")
            and feed["url"].startswith("https://"))


def update(country):
    path = ROOT / country["file"]
    index = read(path)
    total = 0
    for publisher in index["publishers"]:
        pack = read(ROOT / publisher["file"])
        assert pack["country"] == country["code"] and pack["id"] == publisher["id"]
        assert pack["publisher"] == publisher["name"]
        coverage = {}
        for feed in pack["feeds"]:
            region = feed.get("region") or ""
            city = feed.get("city") or ""
            if (feed["category"] == "Local") != bool(region) or (city and not region):
                continue
            key = region, city
            coverage[key] = coverage.get(key, False) or allowed(feed)
        publisher["coverage"] = [[*k, v] for k, v in sorted(coverage.items())]
        publisher["feedCount"] = len(pack["feeds"])
        total += publisher["feedCount"]
    country["feedCount"] = total
    country["publisherCount"] = len(index["publishers"])
    write(path, index)


if __name__ == "__main__":
    catalogue = read(ROOT / "catalogue.json")
    for item in catalogue["countries"]:
        update(item)
    write(ROOT / "catalogue.json", catalogue)
