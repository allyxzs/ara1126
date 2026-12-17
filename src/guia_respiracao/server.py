
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from .core import demo, guide, grafico
from .web import PAGINA
PORTA=11260
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def _send(self,code,body,ctype):
        b=body.encode() if isinstance(body,str) else body
        self.send_response(code); self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u=urlparse(self.path); q=parse_qs(u.query)
        if u.path=="/": self._send(200,PAGINA,"text/html; charset=utf-8")
        elif u.path=="/assets/grafico.svg": self._send(200,grafico(),"image/svg+xml")
        elif u.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1126","porta":PORTA}),"application/json")
        elif u.path=="/api/demo": self._send(200,json.dumps(demo(q.get("lang",["en"])[0]),ensure_ascii=False),"application/json; charset=utf-8")
        else: self._send(404,json.dumps({"error":"not found"}),"application/json")
    def do_POST(self):
        if urlparse(self.path).path!="/api/guide": return self._send(404,json.dumps({"error":"not found"}),"application/json")
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            out=guide(data.get("goal","calm"),data.get("minutes",5),data.get("experience","beginner"),data.get("lang","en"))
            self._send(200,json.dumps(out,ensure_ascii=False),"application/json; charset=utf-8")
        except Exception as e: self._send(400,json.dumps({"error":str(e)}),"application/json")
def serve():
    print(f"ARA 1126 at http://127.0.0.1:{PORTA}/")
    ThreadingHTTPServer(("127.0.0.1",PORTA),H).serve_forever()
