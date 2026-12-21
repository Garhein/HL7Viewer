#!/usr/bin/env python3
"""Embed CHANGELOG.md entries into the standalone HL7 Viewer page."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CHANGELOG = ROOT / "CHANGELOG.md"
INDEX = ROOT / "index.html"
START = "// CHANGELOG:BEGIN"
END = "// CHANGELOG:END"


def parse_changelog(text: str) -> list[dict[str, object]]:
    versions: list[dict[str, object]] = []
    current: dict[str, object] | None = None
    section: str | None = None

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line.startswith("## "):
            match = re.fullmatch(r"##\s+(.+?)\s+—\s+(.+)", line)
            if not match:
                raise ValueError(f"Titre de version invalide : {line}")
            current = {
                "version": match.group(1).strip(),
                "date": match.group(2).strip(),
                "corrections": [],
                "evolutions": [],
            }
            versions.append(current)
            section = None
        elif line.startswith("### "):
            if current is None:
                raise ValueError("Une section doit appartenir à une version.")
            heading = line[4:].strip().casefold()
            if heading == "corrections":
                section = "corrections"
            elif heading in {"évolutions", "evolutions"}:
                section = "evolutions"
            else:
                raise ValueError(f"Section non reconnue : {line}")
        elif line.startswith("- "):
            if current is None or section is None:
                raise ValueError(f"Élément sans section de version : {line}")
            items = current[section]
            assert isinstance(items, list)
            items.append(line[2:].strip())

    if not versions:
        raise ValueError("Aucune version trouvée dans CHANGELOG.md.")
    for version in versions:
        if not version["corrections"] and not version["evolutions"]:
            raise ValueError(f"La version {version['version']} ne contient aucun élément.")
    return versions


def render_block(versions: list[dict[str, object]]) -> str:
    data = json.dumps(versions, ensure_ascii=False, separators=(",", ":"))
    return f'''{START}
const releaseNotes={data};const currentVersion=releaseNotes[0]?.version||'';const releaseDialog=$('#releaseDialog'),releaseContent=$('#releaseContent'),releaseButton=$('#releaseNotesButton'),releaseNewIndicator=$('#releaseNewIndicator');$('#releaseCurrentVersion').textContent=currentVersion;try{{releaseNewIndicator.hidden=localStorage.getItem('xal-hl7-viewer-release-seen')===currentVersion}}catch{{releaseNewIndicator.hidden=false}}releaseContent.innerHTML=releaseNotes.map((release,index)=>`<details class="release-version" ${{index===0?'open':''}}><summary><h3>Version ${{esc(release.version)}}<span class="release-date">${{esc(release.date)}}</span></h3><svg class="release-chevron" viewBox="0 0 16 16" aria-hidden="true"><path d="m3 6 5 5 5-5"/></svg></summary>${{release.corrections.length?`<div class="release-group"><h4><span class="release-badge correction">Correction</span></h4><ul class="release-list">${{release.corrections.map(item=>`<li><span>${{esc(item)}}</span></li>`).join('')}}</ul></div>`:''}}${{release.evolutions.length?`<div class="release-group"><h4><span class="release-badge evolution">Évolution</span></h4><ul class="release-list">${{release.evolutions.map(item=>`<li><span>${{esc(item)}}</span></li>`).join('')}}</ul></div>`:''}}</details>`).join('');releaseButton.onclick=()=>{{releaseNewIndicator.hidden=true;try{{localStorage.setItem('xal-hl7-viewer-release-seen',currentVersion)}}catch{{}}releaseDialog.showModal()}};$('#releaseClose').onclick=()=>releaseDialog.close();releaseDialog.onclick=e=>{{if(e.target===releaseDialog)releaseDialog.close()}};
{END}'''


def main() -> None:
    versions = parse_changelog(CHANGELOG.read_text(encoding="utf-8-sig"))
    html = INDEX.read_text(encoding="utf-8-sig")
    if html.count(START) != 1 or html.count(END) != 1:
        raise ValueError("Les marqueurs CHANGELOG doivent apparaître une seule fois dans index.html.")
    before, remainder = html.split(START, 1)
    _, after = remainder.split(END, 1)
    updated = before + render_block(versions) + after
    INDEX.write_text(updated, encoding="utf-8")
    print(f"Notes de version intégrées : {len(versions)} version(s).")


if __name__ == "__main__":
    main()
