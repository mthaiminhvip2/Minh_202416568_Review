"""Read the actual network ledgers used by both the QA and the local reports."""
from facts import *
from urllib.parse import urlsplit
def verified_drive():
 oldproof=js('drive-Proof31')
 proof=js('drive-Proof52')
 for key in ['dirs','files']:
  assert set(proof[key])==set(oldproof[key])
  for path,q in proof[key].items():
   ref=oldproof[key][path]
   assert q['at']>ref['at'] and q['ok'] and ref['ok']
   assert all(q[t]==ref[t] for t in (['url','id','download','sha256','bytes','title'] if key=='files' else ['url','id']))
   if key=='files':assert dt.datetime.fromisoformat('2026-12-27T12:54:54+07:00')<=dt.datetime.fromisoformat(q['at'])<=dt.datetime.fromisoformat('2026-12-27T12:55:34+07:00')

 assert drive==js('drive-Final14')
 assert not proof['missing'] and len(proof['files'])==76 and len(proof['dirs'])==11
 assert set(proof['files'])=={p.relative_to(root).as_posix()for p in root.rglob('*')if p.is_file()}
 for group in ['dirs','files']:
  assert set(proof[group])==set(drive[group])
  for rel,t in proof[group].items():
   initial=drive[group][rel];path=root/rel
   assert t['ok'] and t['at'].startswith('2026-12-27T12:') and t['at']>initial['at']
   assert all(t[key]==initial[key] for key in ['url','id'])
   if group=='files':
    assert path.name in t['title'] and t['preview'] and t['same'] and t['at']>='2026-12-27T12:18:33'
    assert t['sha256']==t['download']==initial['sha256']==sha(path)
    assert t['bytes']==path.stat().st_size and P(rel).parent.as_posix() in proof['dirs']
   elif rel: assert t['n']==len(list(path.iterdir()))
 return proof
def verified_links():
 previous=[json.loads(s) for s in rd(A/'url-audit-U11.jsonl').splitlines()]
 current=[json.loads(s) for s in rd(A/'url-audit-M32.jsonl').splitlines()]
 urls={v['url']:v for v in current}
 a5=js('resume_sources15')['A5']
 assert a5['matches']==[49,49] and a5['ok']
 assert len(previous)==157 and len(urls)==len(current)==158
 assert set(urls)=={t['url'] for t in previous}|{a5['url']}
 assert sorted(urls[a5['url']]['refs'])==['xlsx DR - Checklist!A5','xlsx UR - Checklist!A5']
 assert all(t['at'].startswith('2026-12-27T12:') for t in current)
 blocked={urlsplit(t['url']).hostname:t for t in current if t['status']!='HTTP_OK'}
 assert set(blocked)=={'husteduvn.sharepoint.com','claude.ai'}
 assert 'source N3' in blocked['husteduvn.sharepoint.com']['refs']
 assert 'source O54' in blocked['claude.ai']['refs']
 assert sum(t.get('code')==200 and t['status']=='HTTP_OK' for t in current)==156
 github=[t for t in current if urlsplit(t['url']).hostname=='github.com']
 assert len(github)==136
 assert all(t['local'] in ['CI','REPOSITORY','PR_OK','GIT_COMMIT_OK','GIT_PATH_OK'] for t in github)
 from history_links_202416568 import verified as extra
 add=list(extra().values())
 assert len(add)==10 and len({r['url']for r in add+current})==168
 assert sum(r['status']=='HTTP_OK' for r in add+current)==166
 return current+add
if __name__=='__main__':
 for rows in [list(verified_drive()['files'].values()),verified_links()]:
  print('checked',len(rows),min(t['at']for t in rows),max(t['at']for t in rows))
  print(Counter(t.get('status','DRIVE_OK')for t in rows),Counter(t.get('local')for t in rows))
