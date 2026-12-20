from pathlib import Path
import json,re
page=Path("index.html")
s=page.read_text(encoding="utf-8-sig")
meta=json.dumps(json.loads(Path("metadata-sources/hl7-v2.5-metadata.json").read_text(encoding="utf-8")),ensure_ascii=False,separators=(",",":"))
pattern=r"(<script id=\"hl7meta\" type=\"application/json\">).*?(</script>)"
s,n=re.subn(pattern,lambda m:m.group(1)+meta+m.group(2),s,count=1)
if n!=1: raise SystemExit("Embedded metadata script not found")
page.write_text(s,encoding="utf-8")
