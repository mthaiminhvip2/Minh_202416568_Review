from pathlib import Path
from zipfile import ZipFile
from lxml import etree as ET
import re,sys,posixpath,json
def xml(z,p):return ET.fromstring(z.read(p))
def txt(n):return ''.join(i.text or '' for i in n.findall('.//{*}t'))
def rel(z,p):
 f=posixpath.dirname(p)+'/_rels/'+posixpath.basename(p)+'.rels'
 return {a.get('Id'):a.get('Target') for a in xml(z,f)} if f in z.namelist() else {}
def rid(n):return next((v for k,v in n.attrib.items() if k.endswith('}id')),None)
def book(p):
 z=ZipFile(p); ss=[txt(n) for n in xml(z,'xl/sharedStrings.xml')] if 'xl/sharedStrings.xml' in z.namelist() else []
 w='xl/workbook.xml';rr=rel(z,w)
 for s in xml(z,w).findall('.//{*}sheet'):
  f=posixpath.normpath(posixpath.join('xl',rr[rid(s)])).lstrip('/')
  sh=xml(z,f);rs=rel(z,f);links={n.get('ref'):rs.get(rid(n),n.get('location')) for n in sh.findall('.//{*}hyperlink')}
  rows={};forms={}
  for row in sh.findall('.//{*}row'):
   cells={}
   for c in row.findall('{*}c'):
    k=c.get('r');v=c.findtext('{*}v');t=c.get('t');a=c.findtext('{*}f')
    if a:forms[k]=a
    if t=='s':v=ss[int(v)]
    if t=='inlineStr':v=txt(c)
    if v:cells[k]=v
   if cells:rows[int(row.get('r'))]=cells
  yield s.get('name'),rows,forms,links,sh
if __name__=='__main__':
 d=Path('../INPUT');z=ZipFile(next(d.glob('*.docx')))
 for n in xml(z,'word/document.xml').findall('.//{*}p'):print(txt(n))
 for p in d.glob('*.xlsx'):
  for i,(name,rows,forms,links,sh) in enumerate(book(p)):
   print(name,len(rows),len(forms),len(links))
   if p.name.startswith('20261'):
    for r,c in rows.items():
     if '202416568' in str(c) or ('github' in name.lower() and r in [1,2,14,18]) or ('Lịch bảo vệ' in name and (r<5 or any(v in ['SE_15','SE_08','06:40'] for v in c.values()))):print(r,c,{k:links[k] for k in c if k in links})
   elif not i:print(rows[13])
   else:
    out=Path('AUDIT')/f'RR{i+1}.txt'
    with out.open('w',encoding='utf8') as h:
     for r,c in rows.items():
      if r<=6 or r<10 or 'Record' in name or 'Checklist' in name:print(r,c,file=h)
     print([m.get('ref') for m in sh.findall('.//{*}mergeCell')],file=h)
     for n in sh.findall('.//{*}dataValidation'):print(n.attrib,''.join(n.itertext()),file=h)
     print({k:v for k,v in forms.items() if int(re.sub('[A-Z]','',k))<=7},file=h)
