from read import *
for p in Path('sources').glob('08v2-0-*.docx'):
 z=ZipFile(p)
 doc=xml(z,'word/document.xml')
 print(p.name,len(doc.findall('.//{*}p')),len(doc.findall('.//{*}drawing')))
 Path('AUDIT',p.stem+'.txt').write_text('\n'.join(txt(n) for n in doc.findall('.//{*}p')),'utf8')
for p in Path('sources').glob('08v2-0-*.xlsx'):
 for i,(name,rows,forms,links,sh) in enumerate(book(p)):
  print(p.name,i,name,len(rows))
  Path('AUDIT',p.stem+f'-{i}.txt').write_text('\n'.join(str(r)+' '+' | '.join(c.values()) for r,c in rows.items()),'utf8')
for n in ['8','9']:
 sh=ET.parse('sources/15-0-N'+n+'.svg')
 Path(f'AUDIT/N{n}.txt').write_text('\n'.join(''.join(i.itertext()) for i in sh.findall('.//{*}text')),'utf8')
for f in Path('run15/docs/presentation/').glob('*.pptx'):
 z=ZipFile(f)
 Path('AUDIT',f.stem+'.txt').write_text('\n'.join(k+' '+' '.join(i.text or '' for i in xml(z,k).findall('.//{*}t')) for k in z.namelist() if re.match('ppt/slides/slide[0-9]+.xml',k)),'utf8')
