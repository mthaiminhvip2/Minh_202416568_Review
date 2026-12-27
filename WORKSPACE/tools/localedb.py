import psycopg,os
from pathlib import Path
opts=dict(host='127.0.0.1',port=56568,user='review202416568',password=os.environ['POSTGRES_PASSWORD'])
with psycopg.connect(**opts,dbname='postgres',autocommit=True) as c:
 print('C',c.execute("""SELECT 'Áo khoác' ILIKE 'ÁO KHOÁC', current_setting('server_version'), (SELECT datctype FROM pg_database WHERE datname=current_database())""").fetchone())
 print(c.execute("select collname,collprovider from pg_collation where collname in ('und-x-icu','vi-x-icu','vi-VN-x-icu','default')").fetchall())
 for db in ['drvn202416568','fixvn202416568']:
  if c.execute('select datname from pg_database where datname=%s',(db,)).fetchone():print('preserved',db);continue
  for lang in ["LOCALE_PROVIDER=icu ICU_LOCALE='vi-VN'","LC_COLLATE='Vietnamese_Vietnam.1258' LC_CTYPE='Vietnamese_Vietnam.1258'","LOCALE='English_United States.1252'"]:
   try:
    c.execute('CREATE DATABASE '+db+' TEMPLATE template0 ENCODING \'UTF8\' '+lang)
    print(db,lang);break
   except Exception as ex:print(str(ex).splitlines()[0])
  with psycopg.connect(**opts,dbname=db) as t:
   print(db,t.execute("""SELECT 'Áo khoác' ILIKE 'ÁO KHOÁC', (SELECT datctype FROM pg_database WHERE datname=current_database())""").fetchone())
   assert t.execute("select count(*) from pg_tables where schemaname='public'").fetchone()[0]==0
   t.execute(Path('run08/database/init.sql').read_text(encoding='utf-8-sig'))
   print(t.execute("select tablename from pg_tables where schemaname='public' order by 1").fetchall())

