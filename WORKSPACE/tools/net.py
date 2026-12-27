import urllib.request as u,re,concurrent.futures as cf,pathlib
s=next(pathlib.Path('../INPUT').glob('*.md')).read_text('utf8')
urls=list(dict.fromkeys(re.findall(r'https://(?:drive.google.com/drive/folders/|docs.google.com/|it3180-project.onrender.com/)[^\s)">]+',s)))
def check(url):
 try:
  with u.urlopen(url,timeout=25) as f:
   b=f.read();print(url,f.status,f.url[:60],re.findall('<title[^>]*>(.*?)</title>',b.decode(errors='ignore'))[:1],len(b),flush=True)
   if 'folders/' in url:
    from lxml import html
    print(url,[(i.get('data-id'),i.text_content()[:90]) for i in html.fromstring(b).xpath('//*[@data-id]') if 'Checklist' in i.text_content() or 'Nhóm 15' in i.text_content() or 'Nhóm 8' in i.text_content() or '202416568' in i.text_content()],flush=True)
 except Exception as e:print(url,e,flush=True)
with cf.ThreadPoolExecutor(5) as pool:list(pool.map(check,urls))
