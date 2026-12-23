from html.parser import HTMLParser
from pathlib import Path
import json, re
class Tables(HTMLParser):
 def __init__(self): super().__init__(convert_charrefs=True); self.rows=[]; self.row=None; self.cell=None
 def handle_starttag(self,t,a):
  if t.lower()=='tr': self.row=[]
  elif t.lower()=='td' and self.row is not None: self.cell=''
  elif t.lower()=='br' and self.cell is not None: self.cell+=' '
 def handle_data(self,d):
  if self.cell is not None:self.cell+=d
 def handle_endtag(self,t):
  if t.lower()=='td' and self.row is not None and self.cell is not None:self.row.append(' '.join(self.cell.split()));self.cell=None
  elif t.lower()=='tr' and self.row is not None:self.rows.append(self.row);self.row=None

def rows(path):
 p=Tables();p.feed(path.read_text(encoding='latin1',errors='replace'));return p.rows
root=Path('metadata-sources'); data={'version':'HL7 v2.5','segments':{},'sources':[]}
for path in sorted(root.glob('segment-*.html')):
 code=path.stem.split('-')[1]; seg={}
 for r in rows(path):
  if len(r)!=11 or not r[0].strip().isdigit():continue
  n=int(r[0]); length=r[3].lstrip('.'); table=r[5]; usage=r[6]; repeat=r[7]; item=r[8]; typ=r[9]
  if not typ:continue
  isrep=bool(repeat.strip())
  card=(('[1..' if usage=='R' else '[0..') + (repeat.split('/',1)[1] if '/' in repeat else '*') + ']') if isrep else ('[1..1]' if usage=='R' else '[0..1]')
  # The v2.5 segment index marks B as withdrawn; it does not mean prohibited in an IHE profile.
  seg[str(n)]={'name':r[1] or f'{code} field {n}','type':typ,'length':length or '—','usage':usage or 'O','card':card,'repeat':repeat,'table':table,'item':item,'source':'HL7 v2.5'}
 if seg:data['segments'][code]=seg
# Segment display titles from index (first column code, second English description).
for r in rows(root/'hl7-v2.5-segment-index.html'):
 if len(r)>=2 and re.fullmatch(r'[A-Z0-9]{3}',r[0].strip()): data.setdefault('segmentTitles',{})[r[0].strip()]=r[1]
# Profile-specific explicit field headings. Their source and prose are retained as overlays without inventing usage constraints.
pam=(root/'ihe-pam-fr-2.11.2.pdf.txt').read_text(encoding='utf-8',errors='replace')
overlays={}
for m in re.finditer(r'(?m)^\s*(\d+(?:\.\d+)+)\s+([A-Z0-9]{3})-(\d+)\s*[:：]?\s*(.+)$',pam):
 sec,code,n,title=m.groups(); n=str(int(n)); entry=overlays.setdefault(code,{}).setdefault(n,{})
 entry['profileTitle']=title.strip(); entry['source']='IHE France PAM 2.11.2'
 profile_type=re.search(r'\(([A-Z][A-Z0-9]{0,5})(?:,|\))',title)
 if profile_type: entry['type']=profile_type.group(1)
 # The profile headings explicitly identify repeating fields; retain that constraint.
 if re.search(r'rép[ée]table|repetable',title,re.I): entry['repeat']='Y'; entry['card']='[0..*]'
# Exact field-level IHE PAM table constraints extracted from the PDF's segment tables.
ihe_row=re.compile(r'^([A-Z0-9]{3})-(\d+)\s+(\d+)\s+([A-Z0-9]+)\s+([A-Z]{1,2})\s+(\[\d+\.\.(?:\d+|\*)\])\s+(?:(\d{4})\s+)?(.+?)\s*$',re.M)
pam_lines=pam.replace('\u00ad','')
for code,n,length,typ,usage,card,table,name in ihe_row.findall(pam_lines):
 n=str(int(n)); entry=overlays.setdefault(code,{}).setdefault(n,{})
 clean_name=name.rstrip().removesuffix('*').strip()
 entry.update({'name':clean_name,'type':typ,'length':length,'usage':usage,'card':card,'table':table or '', 'source':'IHE France PAM 2.11.2'})
 entry['repeat']='Y' if card.endswith('*') or (card[card.find('..')+2:-1].isdigit() and int(card[card.find('..')+2:-1])>1) else ''
# Some IHE tables identify fields by sequence number only (rather than SEG-n).
# Associate each such table with the nearest preceding segment heading and retain
# its explicit type, length, usage and cardinality.
seq_header=re.compile(r'(?im)^\s*SEQ(?:\s+LEN)?\s+DT\s+(?:Usage\s+Card\.|OPT\s+R\s+P/#)')
seq_row=re.compile(r'^\s*(\d+)\s+(\d+)\s+([A-Z][A-Z0-9]{0,5})\s+([A-Z]{1,2})\s+(\[\d+\.\.(?:\d+|\*)\])(?:\s+(?:(\d{4})\s+)?(.*?))?\s*$',re.M)
seq_repeat_row=re.compile(r'^\s*(\d+)\s+(\d+)\s+([A-Z][A-Z0-9]{0,5})\s+([A-Z]{1,2})\s+(?:([Y])\s+)?(?:(\d{4}(?:/\d{4})?)\s+)?(\d{5})\s+(.*?)\s*$',re.M)
seq_tables=list(seq_header.finditer(pam_lines))
for i, header in enumerate(seq_tables):
 before=pam_lines[max(0,header.start()-1800):header.start()]
 segment_heads=list(re.finditer(r'\bSegment\s+([A-Z0-9]{3})\b',before,re.I))
 if not segment_heads: continue
 code=segment_heads[-1].group(1).upper()
 table_end=seq_tables[i+1].start() if i+1<len(seq_tables) else len(pam_lines)
 last_n=0
 if re.search(r'OPT\s+R\s+P/#',header.group(0),re.I):
  for row in seq_repeat_row.finditer(pam_lines,header.start(),table_end):
   n,length,typ,usage,repeat,table,_item,_name=row.groups(); n=int(n)
   if n==1 and last_n: break
   last_n=n; upper='*' if repeat else '1'; card=f"[{1 if usage=='R' else 0}..{upper}]"
   entry=overlays.setdefault(code,{}).setdefault(str(n),{})
   entry.update({'type':typ,'length':length,'usage':usage,'card':card,'repeat':'Y' if repeat else '', 'table':table or '', 'source':'IHE France PAM 2.11.2'})
  continue
 for row in seq_row.finditer(pam_lines,header.start(),table_end):
  n,length,typ,usage,card,table,_name=row.groups()
  n=int(n)
  if n==1 and last_n: break
  last_n=n; n=str(n); entry=overlays.setdefault(code,{}).setdefault(n,{})
  entry.update({'type':typ,'length':length,'usage':usage,'card':card,'table':table or entry.get('table',''),'source':'IHE France PAM 2.11.2'})
  upper=card[card.find('..')+2:-1]
  entry['repeat']='Y' if upper=='*' or (upper.isdigit() and int(upper)>1) else ''
# Preserve extension segments that do not exist in the base standard.
for code, fields in overlays.items():
 if code not in data['segments'] and code.startswith('Z'):
  data['segments'][code]={}
for code, fields in overlays.items():
 if code not in data['segments'] and code.startswith('Z'):
  data['segments'][code]={}
 for n, overlay in fields.items():
  if code in data['segments'] and n not in data['segments'][code] and code.startswith('Z'):
   data['segments'][code][n]={'name':overlay.get('name') or overlay.get('profileTitle') or f'{code} field {n}','type':overlay.get('type') or 'ST','length':overlay.get('length') or '—','usage':overlay.get('usage') or 'Non précisé par le profil','card':overlay.get('card') or ('[0..*]' if overlay.get('repeat') else 'Non précisée'),'table':overlay.get('table') or '','source':'IHE France PAM 2.11.2'}
  if code in data['segments'] and n in data['segments'][code]:
   base=data['segments'][code][n]; base.update(overlay)
   if 'profileTitle' in overlay: base['profileTitle']=overlay['profileTitle']
# Parse every data type and component from the chapter 2A table of contents.
ch=(root/'hl7-v2.5-ch02A.html').read_text(encoding='latin1',errors='replace')
plain=__import__('html').unescape(re.sub(r'<[^>]+>',' ',ch))
plain='\n'.join(' '.join(line.split()) for line in plain.splitlines())
types={}; current={}
for m in re.finditer(r'2\.A\.(\d+)\s+([A-Z][A-Z0-9]{0,5})\s*[-–_]\s*([^\n]+)',plain):
 number,code,name=m.groups(); current[number]=code; types[code]={'name':name.strip(),'source':'HL7 v2.5 chapter 2A','components':[]}
for m in re.finditer(r'2\.A\.(\d+)\.(\d+)\s+([^\n]+?)\s+\(([A-Z][A-Z0-9]{0,5})\)',plain):
 parent,num,name,ctype=m.groups(); code=current.get(parent)
 if code and int(num)>0: types[code]['components'].append({'n':int(num),'name':re.sub(r'\s+\([^)]*\)$','',name).strip(),'type':ctype,'source':'HL7 v2.5 chapter 2A'})
data['types']=types
# Enrich datatype components with their exact v2.5 length, usage and value table.
from html.parser import HTMLParser
class TypeTables(HTMLParser):
 def __init__(self): super().__init__(convert_charrefs=True); self.typ=None; self.head=''; self.inhead=False; self.row=None; self.cell=None; self.out=[]
 def handle_starttag(self,t,a):
  if t in ('h1','h2','h3','h4'): self.inhead=True; self.head=''
  if t=='tr': self.row=[]
  elif t in ('td','th') and self.row is not None: self.cell=''
  elif t=='br' and self.cell is not None: self.cell+=' '
 def handle_data(self,d):
  if self.inhead: self.head+=d
  if self.cell is not None: self.cell+=d
 def handle_endtag(self,t):
  if t in ('h1','h2','h3','h4'):
   m=re.search(r'2\.A\.(\d+)\s+([A-Z][A-Z0-9]{0,5})\s*[-–_]\s*(.+)',self.head)
   if m: self.typ=m.group(2)
   self.inhead=False
  if t in ('td','th') and self.row is not None and self.cell is not None: self.row.append(' '.join(self.cell.split())); self.cell=None
  elif t=='tr' and self.row is not None:
   if self.typ and len(self.row)>=6 and self.row[0].isdigit(): self.out.append((self.typ,self.row))
   self.row=None
parser=TypeTables(); parser.feed(ch); component_defs={}
for typ,row in parser.out:
 component_defs.setdefault(typ,{})[str(int(row[0]))]={'length':row[1],'type':row[2],'usage':row[3] or 'O','table':row[4],'name':row[5],'card':'[1..1]' if row[3]=='R' else '[0..1]','source':'HL7 v2.5 chapter 2A'}
for typ, meta in types.items():
 for component in meta['components']:
  detailed=component_defs.get(typ,{}).get(str(component['n']))
  if detailed: component.update(detailed)
  else: component.update({'length':'—','usage':'Non précisé par la table de composants','card':'Non précisée','source':'HL7 v2.5 chapter 2A'})
data['componentDefinitions']=component_defs
# The chapter navigation repeats component headings found in the body. Prefer the actual component tables and deduplicate by component number.
for typ, definitions in component_defs.items():
 if typ in types:
  types[typ]['components']=[{'n':int(n),**definition} for n,definition in sorted(definitions.items(),key=lambda item:int(item[0]))]
for typ, meta in types.items():
 unique={int(component['n']):component for component in meta['components'] if int(component.get('n',0))>0}
 meta['components']=[unique[n] for n in sorted(unique)]
# Value-table titles are normative metadata used by fields and datatype components.
table_titles={}
for row in rows(root/'hl7-v2.5-table-index.html'):
 if len(row)>=2 and re.fullmatch(r'\d{4}',row[0]): table_titles[row[0]]=row[1]
data['tableTitles']=table_titles
# National French datatype constraints override base v2.5 component definitions.
constraints=(root/'ihe-hl7-types-fr-1.8.2.pdf.txt').read_text(encoding='utf-8',errors='replace')
type_row=re.compile(r'^([A-Z][A-Z0-9]{0,5})-(\d+)\s+(\d+)\s+([A-Z0-9]+)\s+([A-Z]{1,2})\s+(\[\d+\.\.(?:\d+|\*)\])\s+(?:(\d{3,4})\s+)?(.+?)\s*$',re.M)
type_overlays={}
for typ,n,length,ctype,usage,card,table,name in type_row.findall(constraints):
 n=int(n); component={'n':n,'name':name.rstrip().removesuffix('*').strip(),'type':ctype,'length':length,'usage':usage,'card':card,'table':table or '', 'source':'IHE France contraintes types HL7 1.8.2'}
 type_overlays.setdefault(typ,{})[str(n)]=component
for typ, defs in type_overlays.items():
 meta=types.setdefault(typ,{'name':typ,'source':'IHE France contraintes types HL7 1.8.2','components':[]})
 by_num={str(c['n']):c for c in meta['components']}
 for n, component in defs.items(): by_num[n]={**by_num.get(n,{}),**component}
 meta['components']=sorted(by_num.values(),key=lambda x:int(x['n']))
 meta['source']='IHE France contraintes types HL7 1.8.2'
data['typeOverlays']=type_overlays
data['profileOverlays']=overlays
data['sources']=[
 {'name':'HL7 v2.5 segment index and segment tables','path':'metadata-sources/hl7-v2.5-segment-index.html + segment-*.html'},
 {'name':'HL7 v2.5 value table index','path':'metadata-sources/hl7-v2.5-table-index.html'},
 {'name':'HL7 v2.5 chapter 2A data types','path':'metadata-sources/hl7-v2.5-ch02A.html'},
 {'name':'HL7 v2.5 chapter 3','path':'metadata-sources/hl7-v2.5-ch03.html'},
 {'name':'IHE France PAM 2.11.2','path':'metadata-sources/ihe-pam-fr-2.11.2.pdf'},
 {'name':'IHE France HL7 data type constraints 1.8.2','path':'metadata-sources/ihe-hl7-types-fr-1.8.2.pdf + extracted text'}]
(root/'hl7-v2.5-metadata.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
print('segments',len(data['segments']),'fields',sum(map(len,data['segments'].values())),'types',len(types),'IHE field overlays',sum(map(len,overlays.values())))
