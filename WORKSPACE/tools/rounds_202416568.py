"""Link assigned sprint rows and presentation claims to exact Git revisions and archived team reports."""
from facts import *
from read import xml
import sys
def check(label):
 assert re.fullmatch('[A-Za-z0-9]+',label)and not (A/f'rounds-{label}.json').exists()
 a={'time':now(),'student':idn,'version_status':['NOT PROVIDED','AMBIGUOUS']}
 ts=next(rs for nm,rs,*_ in book(next(P('../INPUT').glob('20261*.xlsx'))) if 'github' in nm.lower())
 assert all(ts[i]['F'+str(i)]==GB[k] and not ts[i].get('J'+str(i)) for k,i in [('U',14),('D',18)])
 assert all(w in ts[i][pos+str(i)].casefold() for i,pos,w in [(14,'H','điều phối'),(14,'I','đối soát'),(18,'H','bàn giao'),(18,'I','thông báo')])
 a['plan']={str(ix):{col:ts[ix].get(col+str(ix))for col in 'GHIJ'}for ix in [14,18]}
 slides={}
 for title,refs in [('Sprint2_DeliveryHub_Report',{6:'UC15',7:'UC16',11:'UC15–UC20'}),('Sprint3_Final_DeliveryHub_Report',{8:'UC22',9:'UC23',16:'103 / 103',17:'BƯỚC 3'})]:
  rel='docs/presentation/'+title+'.pptx'
  p=P('run15')/rel
  data={}
  with ZipFile(p) as z:
   for number,token in refs.items():
    txt=' '.join(x.text or '' for x in xml(z,f'ppt/slides/slide{number}.xml').findall('.//{*}t'))
    assert token in txt,(title,number,token)
    data[number]=token
  slides[title]={'last':git('run15','log','-1','--format=%H %cI','--',rel),'sha256':sha(p),'claims':data}
 ci=json.loads(rd('sources/CI.json'))
 assert ci['run_number']==58 and ci['head_sha']==rev('U','124159d') and ci['conclusion']=='success'
 assert not git('run15','diff','--name-only',ci['head_sha'],u,'--','src','tests','prisma')
 a['UR']={'slides':slides,'CI58':{n:ci[n]for n in ['head_sha','updated_at','created_at','conclusion','html_url']}}
 files=git('sources/git15','-c','core.quotepath=false','log','--all','--name-only','--format=').splitlines()
 assert not any(re.search(r'\.xlsx?$',n,re.I) for n in files)
 a['UR']['spreadsheet_in_available_git_history']=False
 print('SE_15 G14–J14, PowerPoint metadata and seven slide references, CI #58 verified.',flush=True)
 refs=['84f65a5','27dae16','db7f9e9','fefd0e1','405671e','6d3fb41','edff671','8297117','2f6260b','4bf6b48','bb662d0']
 revs={n:rev('D',n)for n in refs}
 for k,v in revs.items():
  assert len(v)==40 and not git('run08','merge-base','--is-ancestor',v,revs['bb662d0'])
 for k in ['84f65a5','db7f9e9','fefd0e1','405671e','2f6260b','bb662d0']:
  before=git('run08','show',revs[k]+':frontend/js/components/header.js').splitlines()
  for line,t in [(118,'await fetchNotifications({ page: 1, limit: 12 })'),(137,'await markNotificationRead(item.id).catch(() => {})'),(141,'window.location.href = url;')]:
   assert t in before[line-1]
 intermediate=git('run08','show',revs['4bf6b48']+':frontend/js/components/header.js').splitlines()
 assert 'markNotificationRead(item.id).catch' in intermediate[110] and 'page, limit: NOTIF_LIMIT' in intermediate[170]
 subset=['frontend','backend','database','tests/system']
 changes=git('run08','diff','--name-only',revs['405671e'],b,'--',*subset)
 paths=git('run08','ls-tree','-r','--name-only',revs['405671e'],'--',*subset).splitlines()
 assert not changes and len(paths)==153
 assert git('run08','diff','--name-only',revs['fefd0e1'],b,'--',*subset)=='frontend/js/api/notifications.js'
 pdf=next(P('run08').glob('Slide*.pdf'))
 assert git('run08','log','-1','--format=%H','--',pdf.name)==revs['8297117']
 assert len(list((A/'slides08').glob('page-*.png')))==13
 print('SE_08 G18–J18, slide PDF PR #19, timeline and 153 Git paths verified.',flush=True)
 team={}
 for key,ref,counts in [('first','27dae16',[150,78,20,47,295,294,1072]),('second','6d3fb41',[155,87,20,48,310,310,1103])]:
  sy,be,fr,ui,total,passed,calls=counts
  report=git('run08','show',revs[ref]+':tests/report/README.md')
  system=git('run08','show',revs[ref]+':tests/report/02-system-test-results.md')
  assert sum(counts[:4])==total and f'**{total}** | **{passed}**' in report
  assert f'| Số lời gọi API | {calls} |' in system and f'{sy}/{sy} đạt' in system
  for value in counts[:4]:assert '| '+str(value)+' |' in report
  team[key]=dict(report=revs[ref],system=sy,backend=be,frontend=fr,ui=ui,total=total,passed=passed,api_calls=calls)
 ui=rd('run08/tests/report/03-ui-test-results.md')
 logui=rd('run08/tests/report/evidence/ui-regression-run.log')
 entries={t.split('|')[1].strip():t.split('|')[2].strip() for t in ui.splitlines()if re.match(r'^\| UI-[A-Z]+-\d\d ',t)}
 ids=sorted(t for t,v in entries.items() if 'vòng 2'in v)
 assert len(entries)==48 and len(ids)==17 and set(ids)==set(re.findall(r'UI-[A-Z]+-\d\d',logui))
 assert '46/47' in ui and '17/17' in ui
 a['DR']={'revisions':revs,'same_paths':len(paths),'different_since_fefd0e1':'frontend/js/api/notifications.js',
 'presentation':dict(file=pdf.name,sha256=sha(pdf),slide_11='294/295, 150, 47, 1072'),'reports':team,'team_ui_ids':ids,'latest_ui_rows':len(entries),'earlier_ui_kept':len(entries)-len(ids),'team_ui_rerun_by_reviewer':False}
 print('Team report comparison',team,flush=True)
 print('UI report 48 IDs, 17 matched to team regression log, 31 carried over. No live UI rerun implied.')
 put('rounds-'+label,a)
if __name__=='__main__':check(sys.argv[1])
