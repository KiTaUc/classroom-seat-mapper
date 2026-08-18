from __future__ import annotations
import argparse,json
from pathlib import Path
def load(store): return json.loads(store.read_text(encoding="utf-8")) if store.exists() else {}
def save(store,data): store.parent.mkdir(parents=True,exist_ok=True); store.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
def assign(store,seat,student_code):
 data=load(store)
 if seat in data and data[seat]!=student_code: raise ValueError("Место уже занято")
 if student_code in data.values(): raise ValueError("Ученик уже размещён")
 data[seat]=student_code; save(store,data); return data
def render_html(store,rows,cols):
 data=load(store); cells=[]
 for r in range(1,rows+1):
  for c in range(1,cols+1):
   seat=f"{chr(64+c)}{r}"; cells.append(f"<div><b>{seat}</b><br>{data.get(seat,'свободно')}</div>")
 return "<html><meta charset='utf-8'><body><section style='display:grid;grid-template-columns:repeat("+str(cols)+",1fr);gap:8px'>"+"".join(cells)+"</section></body></html>"
def main():
 p=argparse.ArgumentParser(); p.add_argument("--store",type=Path,default=Path("data/seats.json")); s=p.add_subparsers(dest="cmd",required=True); a=s.add_parser("assign"); a.add_argument("--seat",required=True); a.add_argument("--student-code",required=True); r=s.add_parser("render"); r.add_argument("output",type=Path); r.add_argument("--rows",type=int,default=5); r.add_argument("--cols",type=int,default=4); x=p.parse_args()
 if x.cmd=="assign": print(json.dumps(assign(x.store,x.seat,x.student_code),ensure_ascii=False))
 else: x.output.write_text(render_html(x.store,x.rows,x.cols),encoding="utf-8"); print(x.output)
if __name__=="__main__": main()
