from read import *
for k in ['15','08','08v2','online']:
 for i,(name,rows,forms,links,sh) in enumerate(book(Path('sources')/(k+'.xlsx'))):
  print(k,i,name,len(rows),len(forms),len(links),[n.attrib for n in sh.findall('.//{*}col') if n.get('hidden')=='1'])
  if k=='online':
   if not i:print(rows[13])
   else:print('first 6 match:',all(str(c) in Path('AUDIT/RR'+str(i+1)+'.txt').read_text('utf8') for r,c in rows.items() if r<=6))
   continue
  Path(f'AUDIT/{k}-{i}.json').write_text(json.dumps([rows,forms,links],ensure_ascii=False,indent=1),'utf8')
  with open(f'AUDIT/{k}-{i}.txt','w',encoding='utf8') as f:
   for r,c in rows.items():print(r,' | '.join(f'{a}={v}' for a,v in c.items()),file=f)
   print(forms,links,file=f)
z=ZipFile('sources/guide.docx')
with open('AUDIT/guide.txt','w',encoding='utf8') as f:
 for n in xml(z,'word/document.xml').findall('.//{*}p'):print(txt(n),file=f)
 for link in rel(z,'word/document.xml').values():
  if link.startswith('http'):print(link,file=f)
