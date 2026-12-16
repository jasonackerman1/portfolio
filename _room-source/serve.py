# Preview server that can jump around inside songs: python3 _room-source/serve.py   then open http://localhost:8123
import http.server,os,re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def end_headers(self): self.send_header('Accept-Ranges','bytes'); self.send_header('Cache-Control','no-cache'); super().end_headers()
    def do_GET(self):
        r=re.fullmatch(r'bytes=(\d+)-(\d*)',self.headers.get('Range','')); f=self.translate_path(self.path)
        if not r or not os.path.isfile(f): return super().do_GET()
        n=os.path.getsize(f); a=int(r[1]); b=min(int(r[2] or n-1),n-1)
        if a>b: self.send_response(416); self.send_header('Content-Range',f'bytes */{n}'); self.end_headers(); return
        self.send_response(206); self.send_header('Content-Type',self.guess_type(f)); self.send_header('Content-Range',f'bytes {a}-{b}/{n}'); self.send_header('Content-Length',str(b-a+1)); self.end_headers()
        try:
            with open(f,'rb') as q: q.seek(a); self.wfile.write(q.read(b-a+1))
        except (BrokenPipeError,ConnectionResetError): pass
http.server.ThreadingHTTPServer(('127.0.0.1',8123),H).serve_forever()
