import sys,hashlib,json,re,datetime
from pathlib import Path
from drive_audit import getpublic,base
from pypdf import PdfReader
name,id_=sys.argv[1:3]
assert re.fullmatch('[a-zA-Z0-9_]+',name) and re.fullmatch('[a-zA-Z0-9_-]{25,48}',id_)
p=Path('AUDIT')/('course-'+name+'.pdf')
if not p.exists():
 b,mt=getpublic(base+id_)
 assert b.startswith(b'%PDF') and b'%%EOF' in b[-1300:], (mt,len(b))
 p.write_bytes(b)
doc=PdfReader(p)
txt=[]
for i,page in enumerate(doc.pages,1):
 t=page.extract_text()
 txt.append(f'--- Page {i} ---\n'+t)
 print(i,len(t),t.strip()[:75].replace('\n',' '),flush=True)
meta={'file':str(p),'id':id_,'pages':len(txt),'read_at':datetime.datetime.now().astimezone().isoformat(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
print(meta)
p.with_suffix('.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),'utf8')
p.with_suffix('.txt').write_text('\n'.join(txt),'utf8')
