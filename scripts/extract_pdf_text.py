import pdfplumber
from pathlib import Path
for fn in ['ihe-pam-fr-2.11.2.pdf','ihe-hl7-types-fr-1.8.2.pdf']:
 with pdfplumber.open('metadata-sources/'+fn) as pdf:
  text='\n'.join(page.extract_text() or '' for page in pdf.pages)
 Path('metadata-sources/'+fn+'.txt').write_text(text,encoding='utf-8')
 print(fn,len(text),text.find('PID-5'),text.find('PID-3'))
