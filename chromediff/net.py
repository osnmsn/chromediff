import requests,zipfile
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from .util import log
def session():
 s=requests.Session(); s.headers["User-Agent"]="ChromeDiff/2.0"
 a=HTTPAdapter(max_retries=Retry(total=3,backoff_factor=.5,status_forcelist=(429,500,502,503,504),allowed_methods=("GET",)))
 s.mount("https://",a); s.mount("http://",a); return s
def get_json(s,url,params=None):
 r=s.get(url,params=params,timeout=90); r.raise_for_status(); return r.json()
def download(s,url,target):
 from pathlib import Path
 target=Path(target); target.parent.mkdir(parents=True,exist_ok=True)
 if target.exists() and target.stat().st_size:
  if target.suffix.lower()!=".zip": return target
  try:
   with zipfile.ZipFile(target) as z:
    if z.testzip() is None: return target
  except Exception: pass
  target.unlink()
 tmp=target.with_suffix(target.suffix+".part")
 if tmp.exists(): tmp.unlink()
 log("Downloading: "+url)
 try:
  with s.get(url,stream=True,timeout=90) as r:
   r.raise_for_status(); total=int(r.headers.get("content-length") or 0); n=0
   with tmp.open("wb") as f:
    for chunk in r.iter_content(1024*1024):
     if chunk: f.write(chunk); n+=len(chunk)
   if total and n!=total: raise IOError(f"Incomplete download {n}/{total}")
  if not tmp.stat().st_size: raise IOError("Empty download")
  if target.suffix.lower()==".zip":
   with zipfile.ZipFile(tmp) as z:
    bad=z.testzip()
    if bad: raise IOError("Corrupt ZIP member: "+bad)
  tmp.replace(target); return target
 except Exception:
  if tmp.exists(): tmp.unlink()
  raise
