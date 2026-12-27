import psycopg,os
from pathlib import Path
opts=dict(host='127.0.0.1',port=56568,user='review202416568',password=os.environ['POSTGRES_PASSWORD'])
with psycopg.connect(**opts,dbname='postgres',autocommit=True) as c:
 print(c.execute('select version(),current_user,inet_server_port()').fetchone())
 for db in ['dr202416568','fix202416568','ur202416568','urtest202416568']:
  if c.execute('select datname from pg_database where datname=%s',(db,)).fetchone():print('preserved',db);continue
  c.execute('create database '+db)
  print('created',db)
  if db.startswith(('dr','fix')):
   with psycopg.connect(**opts,dbname=db) as t:
    assert t.execute("select count(*) from pg_tables where schemaname='public'").fetchone()[0]==0
    t.execute(Path('run08/database/init.sql').read_text(encoding='utf-8-sig'))
    print(t.execute("select tablename from pg_tables where schemaname='public' order by 1").fetchall())
