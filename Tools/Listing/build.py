"""Refresh the Pages listing and its original raw-URL mirror from published GitHub assets."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import urllib.request

root = Path(__file__).resolve().parents[2]
source = json.loads((root / "source.json").read_bytes())
mirror = root / "index.json"
listing = json.loads(mirror.read_bytes())
assert source["id"] == listing["id"]
listing.update({key: value for key, value in source.items() if key != "githubRepos"})

for repo in source["githubRepos"]:
    name = "jp.unisakistudio." + repo.split("/")[-1].lower()
    versions = listing["packages"][name]["versions"]
    pages = subprocess.check_output(["gh", "api", "--paginate", "--slurp", f"repos/{repo}/releases?per_page=100"])
    for release in (item for page in json.loads(pages) for item in page):
        version = release["tag_name"]
        if release["draft"] or version in versions:
            continue
        match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)(?:-[\w.-]+)?", version)
        if not match or (name.endswith("posingsystem") and tuple(map(int, match.groups())) < (3, 3, 0)):
            continue
        assets = {item["name"]: item for item in release["assets"]}
        archive = assets[f"{name}-{version}.zip"]
        with urllib.request.urlopen(assets["package.json"]["browser_download_url"], timeout=90) as response:
            manifest = json.load(response)
        assert (manifest["name"], manifest["version"], manifest["url"]) == (name, version, archive["browser_download_url"])
        digest = archive.get("digest") or ""
        if not re.fullmatch("sha256:[0-9a-f]{64}", digest):
            with urllib.request.urlopen(manifest["url"], timeout=120) as response:
                digest = "sha256:" + hashlib.sha256(response.read()).hexdigest()
        versions[version] = dict(manifest, zipSHA256=digest.split(":")[1])

mirror.write_text(json.dumps(listing, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
shutil.copyfile(mirror, root / "Website/index.json")
