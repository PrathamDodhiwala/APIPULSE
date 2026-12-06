import json,time,threading,urllib.request,urllib.error,statistics
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  payload={'status':'ok'} if self.path=='/health' else {'items':[{'id':1,'name':'sample'}]} if self.path=='/items' else {'error':'not found'}
  self.send_response(404 if 'error' in payload else 200);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(json.dumps(payload).encode())
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),Handler);t=threading.Thread(target=server.serve_forever,daemon=True);t.start();url=f'http://127.0.0.1:{server.server_port}';times=[]
try:
 for i in range(100):
  start=time.perf_counter()
  with urllib.request.urlopen(url+('/health' if i%2 else '/items')) as r:assert r.status==200;json.load(r)
  times.append((time.perf_counter()-start)*1000)
 try:urllib.request.urlopen(url+'/missing')
 except urllib.error.HTTPError as e:assert e.code==404
 print(json.dumps(dict(requests=100,median_ms=round(statistics.median(times),3),p95_ms=round(sorted(times)[94],3),not_found=404)))
finally:server.shutdown();server.server_close()
