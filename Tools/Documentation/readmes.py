"""Generate repository guides from the same translations as the Unity Inspector."""
import argparse
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
package = Path("Packages/jp.unisakistudio.chibiposing")
localization = package / "Documentation~/Localization"
texts = json.loads((root / localization / "readme.translations.json").read_bytes())
check = argparse.ArgumentParser()
check.add_argument("--check", action="store_true")
verify = check.parse_args().check

def filename(lang):
    return "README.md" if lang == "ja" else f"README.{lang}.md"

nav = " · ".join(f"[{lang}]({filename(lang)})" for lang in texts)
for lang, text in texts.items():
    title, content = text.strip().split("\n", 1)
    content = re.sub(r"^■\s*(.+?)\s*■$", r"## \1", content.strip(), flags=re.M)
    terms = f"{package.as_posix()}/Legal/ChibiPosing_Terms_ja.pdf"
    log = localization / lang / "CHANGELOG.md"
    assert (root / log).is_file() and (root / terms).is_file()
    output = f"# {title}\n\n[BOOTH](https://yunisaki.booth.pm/items/9255860) · [VPM](https://UnisakiStudio.github.io/ChibiPosing/) · [CHANGELOG]({log.as_posix()}) · [VN3 (JA)]({terms})\n\n{content}\n\n{nav}\n"
    target = root / filename(lang)
    if verify:
        if not target.is_file() or target.read_text(encoding="utf-8") != output:
            raise SystemExit(f"Regenerate {target.name} with Tools/Documentation/readmes.py")
    else:
        target.write_text(output, encoding="utf-8", newline="\n")
