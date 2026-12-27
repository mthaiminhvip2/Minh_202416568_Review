"""Regenerate only the two local reports. Back up by SHA and abort on external edits."""
from facts import *
import sys,os
def main(tag):
 assert re.fullmatch('[a-zA-Z0-9]+',tag)
 oldcheck=sys.argv[2] if len(sys.argv)>2 else 'verify27'
 assert re.fullmatch('verify[0-9]+',oldcheck)
 before=js('quality-'+oldcheck)['output']
 target=A/('reports-'+tag)
 target.mkdir(exist_ok=False)
 assert sha(FINAL/(RR+'.xlsx'))==before[RR+'.xlsx']['sha256']
 for k,n in DOC.items():
  old=FINAL/n
  key=before[n]['sha256']
  assert sha(old)==key
  path=target/key
  path.mkdir()
  (path/n).write_bytes(old.read_bytes())
  assert sha(path/n)==key
  print('Backup',n,key,flush=True)
 from report_ur import ubody
 from report_dr import dbody
 import report_common as rc
 rc.FINAL=target
 versions={}
 for k,body in [('U',ubody),('D',dbody)]:
  n=DOC[k];candidate=target/n
  rc.fileout(k,body)
  original=rd(FINAL/n); revised=rd(candidate)
  public=root/ROLE[k]/n
  assert sha(public)==js('drive-Proof31')['files'][ROLE[k]+'/'+n]['sha256']
  pattern=r'\]\((https://[^)\n]+)\)'
  from history_links_202416568 import verified as checked_history
  supplement={row['url'] for key,row in checked_history().items() if key.startswith(('PR','U') if k=='U'else('D',))}
  assert len(supplement)==5
  original_urls=re.findall(pattern,original)
  new_urls=re.findall(pattern,revised)
  assert [q for q in original_urls if q not in supplement]==[q for q in new_urls if q not in supplement]
  assert all(new_urls.count(url)==1 for url in supplement)
  assert '166/168' in revised and '12:53:05' in revised and '12:53:21' in revised and '12:54' in revised
  expr=r'202416568-(?:UR|DR)\d\d-[A-Z0-9]+-\d\d'
  newpart=r'### Khi mở được bản sao Google Sheets\n.*?(?=### Chuẩn bị tự kiểm chứng khi bảo vệ)'
  assert re.findall(expr,re.sub(newpart,'',original,flags=re.S))==re.findall(expr,re.sub(newpart,'',revised,flags=re.S))
  blocks=re.findall(newpart,revised,re.S)
  assert len(blocks)==1
  shown=blocks[0]
  projected=js('cross-R40')['expected'][rfull[k]]
  assert Counter(re.findall(expr,shown))==Counter(r['expected'] for r in projected['findings'].values())
  for cell,item in projected['record'].items():assert shown.splitlines().count('| '+cell+' | '+item['expected']+' |')==1
  assert original.split('## Đối chiếu checklist với RR')[1]==revised.split('## Đối chiếu checklist với RR')[1]
  assert len(revised)>=len(original) and '### Chuẩn bị tự kiểm chứng khi bảo vệ' in revised
  if k=='D':assert 'handovers/service.py:133–136' in revised and '133 trong `receive_requests/service.py`' not in revised
  assert all(s in revised for s in ['156/158','76/76','1796093901396','1797300370014','1798206097341','11:58'])
  versions[n]=dict(sha=sha(candidate),old=sha(FINAL/n),public=sha(public))
 for k,n in DOC.items():
  assert sha(FINAL/n)==before[n]['sha256'] and sha(target/n)==versions[n]['sha']
 for k,n in DOC.items():
  if versions[n]['old']!=versions[n]['sha']:os.replace(target/n,FINAL/n)
  assert sha(FINAL/n)==versions[n]['sha']
 (target/'versions.json').write_text(json.dumps(versions,indent=2),'utf8')
 print('Reopened both Markdown files and matched all links, IDs, original checklists and filtered SHA-256.')
if __name__=='__main__':main(sys.argv[1])
