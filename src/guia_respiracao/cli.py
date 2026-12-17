
import json, sys
from .core import demo, guide, grafico
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    lang="en"
    argv=[a for a in argv if not a.startswith("--lang=") or not (lang:=a[7:])]
    cmd=argv[0] if argv else ""
    if cmd in ("--version","version"): print("ara1126 1.0.0"); return 0
    if cmd=="demo":
        d=demo(lang); print(f"ARA 1126 Breathing Guide — demo (2026-12-17)\n{d['technique']} {d['pattern']} · {d['cycles']} cycles · {d['plannedMinutes']} min")
        for s in d["steps"]: print(" -",s)
        return 0
    if cmd=="guide":
        data=json.load(open(argv[1],encoding="utf-8")); data.setdefault("lang",lang)
        print(json.dumps(guide(**data),ensure_ascii=False,indent=2)); return 0
    if cmd=="grafico":
        if len(argv)>1: open(argv[1],"w",encoding="utf-8").write(grafico())
        else: sys.stdout.write(grafico())
        return 0
    if cmd=="serve":
        from .server import serve; serve(); return 0
    print("Usage: ara1126 demo|guide <file.json>|grafico [out.svg]|serve|--version [--lang=en|pt|es]"); return 1 if cmd else 0
