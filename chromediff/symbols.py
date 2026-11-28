import re,shutil,subprocess
from pathlib import Path
from urllib.parse import quote
from .config import *
from .net import download
from .pe import pdb_identity
from .util import log
def find_llvm():
 p=shutil.which("llvm-pdbutil.exe") or shutil.which("llvm-pdbutil")
 if p: return p
 import os
 for root in (os.environ.get("ProgramFiles",r"C:\Program Files"),os.environ.get("ProgramFiles(x86)",r"C:\Program Files (x86)")):
  q=Path(root)/"LLVM"/"bin"/"llvm-pdbutil.exe"
  if q.exists(): return str(q)
 winget=shutil.which("winget")
 if winget:
  try: subprocess.run([winget,"install","--id","LLVM.LLVM","--exact","--silent","--accept-package-agreements","--accept-source-agreements"],timeout=1800,check=False)
  except Exception as e: log(f"LLVM install attempt failed: {e}")
  return shutil.which("llvm-pdbutil.exe") or shutil.which("llvm-pdbutil")
 return None
def get_pdb(s,module,label):
 ident=pdb_identity(module)
 if not ident: return None,None
 p=PDB_CACHE/label/ident["key"]/ident["pdb_name"]
 if p.exists() and p.stat().st_size: return p,ident
 url=f"{SYMBOL_SERVER}/{quote(ident['pdb_name'])}/{ident['key']}/{quote(ident['pdb_name'])}"
 try: return download(s,url,p),ident
 except Exception as e: log(f"PDB unavailable {module.name}: {e}"); return None,ident
def parse_pdb(tool,pdb,dump_dir):
 dump_dir.mkdir(parents=True,exist_ok=True); raw=dump_dir/(pdb.stem+".txt")
 try:
  proc=subprocess.run([tool,"dump","-publics","-symbols",str(pdb)],capture_output=True,text=True,errors="replace",timeout=300)
  out=proc.stdout or ""; err=proc.stderr or ""; rc=proc.returncode
 except Exception as e: out=""; err=str(e); rc=-1
 raw.write_text(out+"\n"+err,encoding="utf-8",errors="replace")
 funcs=set(); pubs=set(); kind=None
 for line in out.splitlines():
  if "S_GPROC32" in line or "S_LPROC32" in line: kind="function"
  elif "S_PUB32" in line: kind="public"
  elif re.search(r"\bS_[A-Z0-9_]+\b",line): kind=None
  names=re.findall(r"`([^`]+)`",line)
  if names and kind: (funcs if kind=="function" else pubs).add(names[-1].strip())
 return {"functions":sorted(x for x in funcs if x),"publics":sorted(x for x in pubs if x),"command_succeeded":rc==0,"returncode":rc,"stderr":err[:2000],"raw_dump":str(raw)}
