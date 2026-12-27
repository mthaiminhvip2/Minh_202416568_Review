from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse
import sys
port=int(sys.argv[1])
assert port in (46570,46572)
class Handler(SimpleHTTPRequestHandler):
 def do_GET(self):
  if urlparse(self.path).path=='/js/config.js':
   b=Path('js/config.js').read_bytes().replace(b'http://localhost:3000/api',f'http://127.0.0.1:{port-1}/api'.encode())
   self.send_response(200);self.send_header('Content-Type','text/javascript; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
  else:super().do_GET()
ThreadingHTTPServer(('127.0.0.1',port),Handler).serve_forever()
