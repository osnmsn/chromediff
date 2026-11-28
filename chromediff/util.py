import time,json
from pathlib import Path
def log(s): print(f"[{time.strftime('%H:%M:%S')}] {s}",flush=True)
def read_json(p): return json.loads(Path(p).read_text(encoding="utf-8"))
def write_json(p,obj):
 p=Path(p); p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(obj,indent=2,ensure_ascii=False),encoding="utf-8")
def write_lines(p,lines):
 p=Path(p); p.parent.mkdir(parents=True,exist_ok=True); p.write_text("\n".join(lines)+("\n" if lines else ""),encoding="utf-8")
