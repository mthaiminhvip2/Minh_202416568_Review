"""Validate already executed cases in the original test cluster, in read-only transactions only."""
import collections,datetime as dt,json,os,re,sys
from pathlib import Path
import psycopg
A=Path('AUDIT')
def now():
 return dt.datetime.now().astimezone().isoformat(timespec='seconds')
def load(fn):return json.loads((A/fn).read_text('utf-8-sig'))
def connect(db):
 assert db in ['ur202416568','drvn202416568','fixvn202416568']
 assert os.environ['POSTGRES_HOST']=='127.0.0.1' and os.environ['POSTGRES_PORT']=='56568'
 assert Path.cwd().resolve().parts[-2:]==('Trần Thái Minh','WORKSPACE')
 con=psycopg.connect(host='127.0.0.1',port=56568,dbname=db,user=os.environ['POSTGRES_USER'],
    password=os.environ['POSTGRES_PASSWORD'],connect_timeout=5,sslmode='disable',
    options='-c default_transaction_read_only=on -c statement_timeout=5000 -c lock_timeout=1000 -c application_name=se02_202416568_audit')
 info=con.execute("SELECT current_database(),current_setting('cluster_name'),current_setting('transaction_read_only'),inet_server_port()").fetchone()
 assert info==(db,'se02_202416568','on',56568),info
 print(now(),info,flush=True)
 return con
def orders(conn):
 cases=load('cases-master.json')['U']+load('cases-extension.json')
 rows={x['id']:x for x in cases}
 assert len(rows)==57
 clients={}
 for cid in ['U01','U02','U03','U04','U05','U06','U08','U09','U13','U14','U15','U44','U45','U46','U47']:
  a=json.loads(rows[cid]['actual'])
  item=conn.execute("""SELECT weight_gram, cod_amount, shipping_fee, current_status
        FROM orders WHERE tracking_code=%s""",(a['code'],)).fetchall()
  assert len(item)==1,cid
  val=item[0]
  assert all(str(x)==a[y] for x,y in zip(val[:3],['g','cod','fee'])),cid
  stat=[q[0] for q in conn.execute("""SELECT new_status FROM order_status_logs l
       JOIN orders o ON l.order_id=o.id WHERE tracking_code=%s ORDER BY l.id""",(a['code'],))]
  assert stat[0]=='AT_HUB' and stat[-1]==val[3]
  if cid in ['U01','U06']:assert stat==['AT_HUB','OUT_FOR_DELIVERY','DELIVERED']
  clients[cid]=dict(grams=int(val[0]),cod=int(val[1]),fee=int(val[2]),states=stat)
 print('Orders matched',len(clients),flush=True)
 groups={}
 for cid in ['U01','U06']:
  batches=conn.execute("""SELECT s.status,s.total_cod_amount,s.settlement_code,s.total_orders_count
       FROM cod_settlements s JOIN cod_settlement_details d ON s.id=d.settlement_id
       JOIN orders o ON o.id=d.order_id WHERE o.tracking_code=%s ORDER BY s.id""",
       (json.loads(rows[cid]['actual'])['code'],)).fetchall()
  assert [str(b[0])for b in batches]==(['CONFIRMED'] if cid=='U01'else['REJECTED','CONFIRMED'])
  assert all(int(b[1])==clients[cid]['cod'] and b[3]==1 for b in batches)
  assert any(q['batch']==batches[-1][2] and q['code']==json.loads(rows[cid]['actual'])['code']
             for q in json.loads(rows['U57']['actual'])['reviewed'])
  groups[cid]=[dict(status=b[0],amount=int(b[1]))for b in batches]
 confirmed=sum(t['amount'] for grp in groups.values()for t in grp if t['status']=='CONFIRMED')
 assert confirmed==250000 and '500.000' in rows['U57']['actual']
 assert clients['U05']['fee']==clients['U06']['fee']==clients['U47']['fee']==20000
 assert clients['U15']['fee']==clients['U46']['fee']==16010000
 print('Confirmed',confirmed,'in two batches. U06 also has one prior rejected batch.')
 return dict(existing_orders=clients,settlements=groups,confirmed=confirmed)
def exchanges(conn,stage):
 rows={x['id']:x for x in load('cases-master.json')[stage]}
 samples={}
 for code,label in [('D05','Bộ sách Toán • 08'),('D06','Đèn bàn • 08'),('D07','Giá sách • 08')]:
  found=conn.execute("""SELECT p.id,p.status,
       ARRAY(SELECT status FROM receive_requests r WHERE r.post_id=p.id ORDER BY r.id),
       ARRAY(SELECT status FROM handovers h WHERE h.post_id=p.id ORDER BY h.id),
       ARRAY(SELECT to_char(meeting_time AT TIME ZONE 'Asia/Ho_Chi_Minh','YYYY-MM-DD HH24:MI') FROM handovers h WHERE h.post_id=p.id ORDER BY h.id),
       (SELECT count(*) FROM reviews rev JOIN handovers h ON rev.handover_id=h.id WHERE h.post_id=p.id)
       FROM posts p WHERE p.title=%s ORDER BY p.id""",(label,)).fetchall()
  print(stage,code,found,flush=True)
  assert found,(stage,code)
  samples[code]=found
 for code,patt in [('D14','Sách thực hành %%'),('D18','Đối chiếu %%')]:
  if code=='D18' and stage!='F':continue
  found=conn.execute("""SELECT count(*),count(*) FILTER(WHERE n.is_read),
      count(*) FILTER(WHERE n.is_read<>(n.read_at IS NOT NULL)),min(p.id),max(p.id)
      FROM notifications n JOIN posts p ON n.post_id=p.id
      WHERE p.title LIKE %s GROUP BY n.user_id ORDER BY min(p.id)""",(patt,)).fetchall()
  print(stage,code,found,flush=True)
  assert found,(stage,code)
  samples[code]=found
 return samples
def main(label):
 assert re.fullmatch('[A-Z0-9]+',label)
 dest=A/('persisted-'+label+'.json')
 assert not dest.exists()
 obj={'time':now(),'scope':'PostgreSQL se02_202416568','read_only':True,'stage':'state after all suites','original_logs_not_modified':True}
 for stage,db in [('U','ur202416568'),('B','drvn202416568'),('F','fixvn202416568')]:
  with connect(db) as conn:
   obj[stage]=orders(conn) if stage=='U' else exchanges(conn,stage)
 with dest.open('x',encoding='utf8')as fp:json.dump(obj,fp,ensure_ascii=False,indent=2)
if __name__=='__main__':main(sys.argv[1])
