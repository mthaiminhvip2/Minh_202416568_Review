from pathlib import Path
from urllib.request import urlopen,Request
from concurrent.futures import ThreadPoolExecutor
from zipfile import ZipFile
import io,sys,re
from lxml import html
folder='https://drive.google.com/drive/folders/'
base='https://drive.usercontent.google.com/download?export=download&id='
files={'15.xlsx':'1IRPuATtamUdS5WxBxqBsI-0sEDcFh0p3','08.xlsx':'12EKXmbElzCopf43nmz0G3ramEF5gfnNi','08v2.xlsx':'1C1IiGQUlYj78OfUwYOe19hLp__B1nqGP','guide.docx':'1Th31pCUD_C3ojJhbYKCHD8w8RVzZA4KC','online.xlsx':'https://docs.google.com/spreadsheets/d/1dColpzZAImzJr6DfYBqeHf_qmDTK0fMxehGuweaL5bc/export?format=xlsx','lib':folder+'1fh51QIvX1bhsjkdKGdQct51CUqj3Pvul','f15':folder+'1lqfEdpoH1bwqhVSIJ3CxZRItEYuK00tQ','f08':folder+'1vY2y1o5PyQe7sqicWVYHmIajnhGWzvdZ','demo':'https://it3180-project.onrender.com/'}
def get(it):
 k,url=it;p=Path('sources')/k
 if p.is_file():return
 if not url.startswith('https'):url=base+url
 try:
  with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60) as f:
   b=f.read();print(k,f.status,len(b),f.headers.get('Last-Modified'),f.headers.get('Content-Disposition'),flush=True)
   if k.endswith(('xlsx','docx')):
    z=ZipFile(io.BytesIO(b));assert not z.testzip();p.write_bytes(b)
   else:
    doc=html.fromstring(b.decode('utf8'))
    print(k,doc.xpath('//title/text()'),{i.get('data-id'):i.text_content()[:180] for i in doc.xpath('//*[@data-id]') if (k!='lib' or re.search(r'Nhóm (8|15)\b|hướng dẫn|mẫu|kiến trúc|github|review',i.text_content(),re.I))},flush=True)
 except Exception as e:print(k,e,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(6) as pool:list(pool.map(get,files.items()))
