"""Refresh the compact directory after reviewing source metadata."""
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl
import json
import re

ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def unrestricted(row):
    return (row.get("appImportAllowed", True) is True
            and row.get("enabled", True) is True
            and row.get("authorized", True) is True
            and not any(row.get(k) for k in ("removed", "blocked", "restricted", "private"))
            and row.get("usagePermission", "approved") == "approved"
            and row.get("access", "public") == "public"
            and row.get("rightsStatus", "unverified") in
            {"unverified", "approved", "verified", "permitted", "licensed"})


def allowed(feed):
    url = urlsplit(feed["url"])
    return (unrestricted(feed) and feed.get("appImportAllowed") is True
            and (feed.get("access") == "public" or
                 feed.get("rightsStatus") in {"approved", "verified", "permitted", "licensed"})
            and url.scheme == "https" and url.port in (None, 443)
            and url.username is None and not url.fragment
            and re.fullmatch(r"(?:[a-z0-9-]+\.)+[a-z]{2,63}", url.hostname or "")
            and url.hostname.split(".")[-1] not in {"local","internal","lan","localhost","test","invalid","onion"}
            and not any(re.search(r"pass|secret|token|api[_-]?key|auth|signature|^key$|^sig$|session|credential|^jwt$", k, re.I)
                        for k, _ in parse_qsl(url.query, keep_blank_values=True)))


def update(country):
    path = ROOT / country["file"]
    index = read(path)
    total = 0
    seen = set()
    for publisher in index["publishers"]:
        pack = read(ROOT / publisher["file"])
        assert pack["country"] == country["code"] and pack["id"] == publisher["id"]
        assert pack["publisher"] == publisher["name"]
        coverage = {}
        choices = []
        links = {}
        enabled = all(map(unrestricted, (country, index, publisher, pack)))
        for feed in pack["feeds"]:
            region = feed.get("region") or ""
            city = feed.get("city") or ""
            if (feed["category"] == "Local") != bool(region) or (city and not region):
                continue
            key = region, city
            public = enabled and allowed(feed)
            coverage[key] = coverage.get(key, False) or public
            if public:
                ref = sha256(feed["url"].encode()).hexdigest()[:16]
                assert ref not in seen, "Duplicate reference"
                seen.add(ref)
                links[ref] = feed["url"]
                choices.append([ref, feed["category"], region, city])
        publisher["choices"] = choices
        publisher["links"] = links
        publisher["coverage"] = [[*k, v] for k, v in sorted(coverage.items())]
        publisher["feedCount"] = len(pack["feeds"])
        total += publisher["feedCount"]
    country["feedCount"] = total
    country["publisherCount"] = len(index["publishers"])
    write(path, index)
    assert path.stat().st_size <= 128 * 1024


if __name__ == "__main__":
    catalogue = read(ROOT / "catalogue.json")
    for item in catalogue["countries"]:
        update(item)
    write(ROOT / "catalogue.json", catalogue)
    audio = ROOT / "audio/catalogue.json"
    assert audio.stat().st_size <= 512 * 1024
    base = read(audio)
    seen = set()
    for name, doc in [("base", base), *[
        (kind, read(ROOT / ("audio/" + kind + ".json")))
        for kind in ("radio", "brief", "podcast") if kind in base.get("packs", {})
    ]]:
        assert doc["schemaVersion"] == 1
        if name != "base":
            path = "audio/" + name + ".json"
            assert base["packs"][name] == path
            assert (ROOT / path).stat().st_size <= 512 * 1024
        for row in doc["sources"]:
            assert name == "base" or row["kind"] == name
            key = row["url"].rstrip("?")
            assert key not in seen, "Duplicate audio URL or conflicting veto"
            seen.add(key)
            if row.get("appImportAllowed") is True:
                assert allowed(row), "Recheck audio access and restrictions"
                if row.get("artwork"):
                    assert allowed({**row, "url": row["artwork"]}), "Unsafe artwork URL"
