"""Keep previous releases when BuildMultiPackageListing skips already indexed ZIP URLs."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
generated = root / "Website/index.json"
mirror = root / "index.json"
current = json.loads(generated.read_bytes())
previous = json.loads(mirror.read_bytes())
assert current["id"] == previous["id"] and current["url"] == previous["url"]
assert isinstance(current["author"], str)
for name, package in previous["packages"].items():
    versions = current["packages"].setdefault(name, {"versions": {}})["versions"]
    for version, old in package["versions"].items():
        if version in versions and versions[version]["zipSHA256"].lower() != old["zipSHA256"].lower():
            # alpha.0 has two GitHub attachments. Keep the corrected installer-compatible rev2 ZIP.
            if (name, version) != ("jp.unisakistudio.chibiposing", "1.0.0-alpha.0") or not old["url"].endswith("-rev2.zip"):
                raise ValueError(f"Release content changed: {name} {version}")
            versions[version] = old
        versions.setdefault(version, old)
content = json.dumps(current, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
generated.write_bytes(content)
mirror.write_bytes(content)
