from pathlib import Path
from .config import CORE,PDB_DUMPS
from .pe import sha256,exports
from .symbols import get_pdb,parse_pdb
def build_inventory(s,root,label,llvm):
 out={"label":label,"modules":{},"pdb_status":{},"pdb_functions":[],"pdb_publics":[],"exports":[]}
 paths=sorted(p for p in Path(root).rglob("*") if p.is_file() and p.suffix.lower() in (".exe",".dll") and p.name.lower() in CORE)
 for p in paths:
  rel=str(p.relative_to(root)).replace(chr(92),"/"); ex=exports(p)
  out["modules"][rel]={"sha256":sha256(p),"size":p.stat().st_size,"exports":ex}
  for x in ex:
   if "name" in x: out["exports"].append({"module":rel,**x})
  pdb,ident=get_pdb(s,p,label); st={"identity":ident,"downloaded":bool(pdb),"command_succeeded":False,"parsed":False}; out["pdb_status"][rel]=st
  if pdb and llvm:
   z=parse_pdb(llvm,pdb,PDB_DUMPS/label)
   st.update({"command_succeeded":z["command_succeeded"],"parsed":z["command_succeeded"],"returncode":z["returncode"],"stderr":z["stderr"],"raw_dump":z["raw_dump"],"function_count":len(z["functions"]),"public_count":len(z["publics"])})
   out["pdb_functions"].extend({"module":rel,"name":n} for n in z["functions"])
   out["pdb_publics"].extend({"module":rel,"name":n} for n in z["publics"])
 return out
