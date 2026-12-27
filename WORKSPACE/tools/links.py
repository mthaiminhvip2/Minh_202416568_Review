from download import *
import json,urllib.parse,datetime
items={}
for key in ['15-0','08v2-0','08-0','08-1','15-1','15-2']:
 rows,fs,ls=json.loads(Path(f'AUDIT/{key}.json').read_text('utf8'))
 for a,url in ls.items():
  if url.startswith('https://') and url not in items:items[url]=key+'-'+a
for key,api in [('CI','love2206nm/IT3180_Project/actions/runs/49334315125'),('PRs','DevVoid-echoi/group_8_software_engineering/pulls?state=all&per_page=100'),('issues15','love2206nm/IT3180_Project/issues?state=all&per_page=100'),('issues08','DevVoid-echoi/group_8_software_engineering/issues?state=all&per_page=100')]:
 items['https://api.github.com/repos/'+api]=key
def fetch(it):
 url,k=it
 u=url;ext=''
 if 'docs.google.com/' in url:
  v=url.split('/d/')[1].split('/')[0];ext='xlsx' if 'spreadsheets' in u else 'docx'
  u=url.split('/d/')[0]+'/d/'+v+'/export?format='+ext if len(v)>40 else base+v
 elif 'plantuml.com' in u:u=u.replace('/uml/','/svg/');ext='svg'
 elif 'api.github.com/' in u or '/api/health' in u:ext='json'
 elif 'drive.google.com/file/' in u:u=base+u.split('/d/')[1].split('/')[0];ext='mp4'
 elif 'github.com/' in u and '/actions/runs/' not in u:
  if '/blob/' in u or '/tree/' in u:
   import subprocess
   path=re.split('/(?:tree|blob)/[^/]+/',u)
   if len(path)==2:
    path=urllib.parse.unquote(path[1].split('#')[0]).rstrip('/')
    r=subprocess.run(['git','-C','sources/git'+k[:2],'cat-file','-e','HEAD:'+path],capture_output=True)
    if r.returncode==0:return [k,url,'GIT_PATH_OK',path]
  if '/commit/' in u:
   import subprocess
   sha=u.split('/commit/')[-1]
   if re.fullmatch('[a-f0-9]{7,40}',sha) and not subprocess.run(['git','-C','sources/git'+k[:2],'cat-file','-e',sha+'^{commit}'],capture_output=True).returncode:return [k,url,'GIT_COMMIT_OK',sha]
 try:
  with urlopen(Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=35) as f:
   content=f.headers.get('Content-Type','');info=[k,url,f.status,f.headers.get('Last-Modified'),content,urllib.parse.urlparse(f.url).netloc]
   if ext=='mp4':
    if 'video' in content or 'octet' in content:
     import shutil
     with open('sources/'+k+'.mp4','wb') as h:shutil.copyfileobj(f,h)
     return info+[Path('sources/'+k+'.mp4').stat().st_size]
   b=f.read()
   if 'html' in content:
    doc=html.fromstring(b.decode('utf8','ignore'))
    return info+[doc.xpath('//title/text()')[:1],{i.get('data-id'):i.text_content()[:150] for i in doc.xpath('//*[@data-id]') if not i.get('data-id').startswith('_')} if 'drive.google.com/drive/folders/' in u else {}]
   if ext:Path('sources/'+k+'.'+ext).write_bytes(b)
   return info+[len(b)]
 except Exception as e:return [k,url,str(e)]
if __name__=='__main__':
 with ThreadPoolExecutor(4) as pool:
  for r in pool.map(fetch,items.items()):print(json.dumps(r,ensure_ascii=False),flush=True)
