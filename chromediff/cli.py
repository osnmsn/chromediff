import argparse,os,platform,subprocess,sys
from .config import *
from .net import session
from .symbols import find_llvm
from .analyzer import analyze
from .util import log
def main():
 p=argparse.ArgumentParser(description="Chrome native symbol diff analyzer")
 p.add_argument("-v","--version",dest="channel",default="canary",choices=(*CHANNELS,"all"))
 p.add_argument("--force",action="store_true"); p.add_argument("--no-cache",action="store_true"); a=p.parse_args()
 if os.name!="nt": raise RuntimeError("This build targets Windows 10/11 x64.")
 if platform.machine().lower() not in ("amd64","x86_64"): log("WARNING: host architecture is not reported as x64")
 missing=[]
 for mod,pkg in (("requests","requests"),("pefile","pefile")):
  try: __import__(mod)
  except ImportError: missing.append(pkg)
 if missing: subprocess.check_call([sys.executable,"-m","pip","install","--disable-pip-version-check",*missing])
 for d in (DOWNLOADS,EXTRACTED,PDB_CACHE,PDB_DUMPS,STATE,OUTPUT): d.mkdir(parents=True,exist_ok=True)
 llvm=find_llvm()
 if not llvm: log("WARNING: llvm-pdbutil unavailable; PDB enumeration will be skipped.")
 s=session(); channels=CHANNELS if a.channel=="all" else (a.channel,); failures=[]
 for c in channels:
  log("="*65); log("START "+c)
  try: analyze(s,c,a,llvm)
  except Exception as e: failures.append((c,str(e))); log(f"ERROR {c}: {e}")
 if failures:
  for c,e in failures: log(f"FAILED {c}: {e}")
  raise SystemExit(1)
 log("ALL DONE. Reports: "+str(OUTPUT))
