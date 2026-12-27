from pathlib import Path
import os,json,datetime,urllib.request
import psycopg
assert os.environ['POSTGRES_PORT']=='56568' and os.environ['POSTGRES_HOST']=='127.0.0.1'
sql={
'columns':"select table_name,column_name,data_type,is_nullable,character_maximum_length from information_schema.columns where table_schema='public' order by table_name,ordinal_position",
'keys':"select cl.relname,conname,pg_get_constraintdef(c.oid) from pg_constraint c join pg_class cl on c.conrelid=cl.oid join pg_namespace n on n.oid=cl.relnamespace where n.nspname='public' order by 1,2",
'indexes':"select tablename,indexname,indexdef from pg_indexes where schemaname='public' order by 1,2"}
d={'time':datetime.datetime.now().astimezone().isoformat(timespec='seconds'),'sql':sql}
for k,db,port in [('base','drvn202416568',46569),('fix','fixvn202416568',46571)]:
 with psycopg.connect(dbname=db,user=os.environ['POSTGRES_USER'],password=os.environ['POSTGRES_PASSWORD'],host='127.0.0.1',port=56568,options='-c default_transaction_read_only=on',connect_timeout=6) as con:
  d[k]={key:con.execute(q).fetchall() for key,q in sql.items()}
  print(k,len(set(x[0] for x in d[k]['columns'])),len(d[k]['keys']),len(d[k]['indexes']))
 with urllib.request.urlopen('http://127.0.0.1:'+str(port)+'/openapi.json',timeout=10) as res:
  doc=json.load(res);d[k]['routes']=[m.upper()+' '+p for p,methods in doc['paths'].items() for m in methods if m in ('get','put','patch','post','delete')]
  print(k,len(d[k]['routes']))
print('same',d['base']==d['fix'])
Path('AUDIT/structure08.json').write_text(json.dumps(d,ensure_ascii=False,indent=1),'utf8')
