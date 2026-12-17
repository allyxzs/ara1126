
import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from guia_respiracao.core import guide, demo, grafico
from guia_respiracao.web import PAGINA
ROOT=os.path.join(os.path.dirname(__file__),"..")
class T(unittest.TestCase):
    def test_guide(self):
        g=guide("calm",5,"regular","en"); self.assertEqual((g["pattern"],g["cycles"]),( "4-2-6",25))
        self.assertEqual(guide("sleep",10,"beginner","pt")["pattern"],"4-4-8")
        self.assertLessEqual(guide("sleep",30,"regular")["cycles"],4)
        with self.assertRaises(ValueError): guide("nope")
        with self.assertRaises(ValueError): guide("calm",99)
    def test_demo_chart(self):
        self.assertEqual(demo(),demo()); self.assertIn("calm 12s",grafico())
        self.assertIn("Expiração",demo("pt")["technique"])
    def test_i18n(self):
        import re; d=json.loads(re.search(r"const I18N=(\{.*?\});let lang",PAGINA,re.S).group(1))
        self.assertEqual(sorted(d["en"]),sorted(d["pt"])); self.assertEqual(sorted(d["en"]),sorted(d["es"]))
        for s in ['data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1126-lang","chest pain","dor no peito","dolor en el pecho"]:
            self.assertIn(s,PAGINA)
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            s=open(os.path.join(ROOT,f),encoding="utf-8").read()
            self.assertIn("README.pt-BR.md",s); self.assertIn("README.es.md",s); self.assertIn("assets/demo.gif",s)
    def test_api(self):
        from http.server import ThreadingHTTPServer
        from guia_respiracao.server import H
        srv=ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
        base=f"http://127.0.0.1:{srv.server_address[1]}"
        h=json.load(urllib.request.urlopen(base+"/api/health")); self.assertEqual(h,{"ok":True,"agente":"ara1126","porta":11260})
        req=urllib.request.Request(base+"/api/guide",data=json.dumps({"goal":"focus","minutes":4,"lang":"es"}).encode(),headers={"Content-Type":"application/json"})
        g=json.load(urllib.request.urlopen(req)); self.assertEqual(g["technique"],"Respiración cuadrada")
        srv.shutdown()
if __name__=="__main__": unittest.main()
