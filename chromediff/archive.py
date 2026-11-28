import re,shutil,zipfile
from pathlib import Path
from .config import *
from .net import download
def extract(zipp,dest):
 dest=Path(dest); marker=dest/".extract_complete"
 if marker.exists(): return
 dest.mkdir(parents=True,exist_ok=True); root=dest.resolve()
 with zipfile.ZipFile(zipp) as z:
  infos=z.infolist()
  if len(infos)>100000 or sum(i.file_size for i in infos)>20*1024**3: raise RuntimeError("ZIP resource limit exceeded")
  for i in infos:
   n=i.filename.replace(chr(92),"/")
   if n.startswith("/") or re.match(r"^[A-Za-z]:",n): raise RuntimeError("Unsafe ZIP path")
   t=(dest/n).resolve()
   if t!=root and root not in t.parents: raise RuntimeError("ZIP path traversal")
  for i in infos:
   t=(dest/i.filename.replace(chr(92),"/")).resolve()
   if i.is_dir(): t.mkdir(parents=True,exist_ok=True)
   else:
    t.parent.mkdir(parents=True,exist_ok=True)
    with z.open(i) as a,t.open("wb") as b: shutil.copyfileobj(a,b)
 marker.write_text("ok",encoding="utf-8")
def chrome_root(p):
 found=sorted(Path(p).rglob("chrome.exe"),key=lambda x:(len(x.parts),str(x).lower()))
 if not found: raise FileNotFoundError("chrome.exe missing in extracted archive")
 return found[0].parent
def prepare(s,m):
 cz=DOWNLOADS/f"chrome-{m['version']}.zip"; rz=DOWNLOADS/f"chromium-{m['revision']}.zip"
 ce=EXTRACTED/f"chrome-{m['version']}"; re_=EXTRACTED/f"chromium-{m['revision']}"
 download(s,m["chrome_url"],cz); download(s,m["chromium_url"],rz); extract(cz,ce); extract(rz,re_)
 return chrome_root(ce),chrome_root(re_)
