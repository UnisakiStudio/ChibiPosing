"""Check that each translated menu catalog covers the shipped Japanese pose names."""
import json
from pathlib import Path

package = Path(__file__).resolve().parents[2] / "Packages/jp.unisakistudio.chibiposing"
catalog = json.loads((package / "Editor/ChibiPosingTranslations.json").read_bytes())
guides = json.loads((package / "Documentation~/Localization/readme.translations.json").read_bytes())
languages = [language["code"] for language in catalog["languages"]]
assert len(languages) == len(set(languages))
assert set(languages) == set(guides) - {"ja"}
for language in catalog["languages"]:
    entries = language["entries"]
    keys = {entry["key"] for entry in entries if entry["value"].strip()}
    assert len(keys) == len(entries), language["code"]
    assert set(catalog["displayNames"]) <= keys, language["code"]
