def symbol_set(inv):
 s=set()
 for x in inv.get("pdb_functions",[]): s.add(f"{x['module']}!FUNCTION:{x['name']}")
 for x in inv.get("pdb_publics",[]): s.add(f"{x['module']}!PUBLIC:{x['name']}")
 for x in inv.get("exports",[]): s.add(f"{x['module']}!EXPORT:{x['name']}")
 return s
def compare(old,new):
 ns=symbol_set(new)
 if old is None: return {"baseline_available":False,"added":sorted(ns),"removed":[],"modified_exports":[]}
 os=symbol_set(old); a=old.get("modules",{}); b=new.get("modules",{}); changed=[]
 for k in sorted(a.keys()&b.keys()):
  if a[k].get("sha256")!=b[k].get("sha256"): changed.append({"module":k,"old_sha256":a[k].get("sha256"),"new_sha256":b[k].get("sha256")})
 cov=[]
 for k in sorted(old.get("pdb_status",{}).keys()|new.get("pdb_status",{}).keys()):
  x=old.get("pdb_status",{}).get(k,{}); y=new.get("pdb_status",{}).get(k,{})
  if bool(x.get("parsed"))!=bool(y.get("parsed")): cov.append({"module":k,"old_parsed":bool(x.get("parsed")),"new_parsed":bool(y.get("parsed"))})
 om={f"{x['module']}!{x['name']}":x for x in old.get("exports",[]) if "name" in x}; nm={f"{x['module']}!{x['name']}":x for x in new.get("exports",[]) if "name" in x}
 mod=[{"symbol":k,"old_rva":om[k].get("rva"),"new_rva":nm[k].get("rva"),"note":"RVA change does not prove code-body change."} for k in sorted(om.keys()&nm.keys()) if om[k].get("rva")!=nm[k].get("rva")]
 return {"baseline_available":True,"added":sorted(ns-os),"removed":sorted(os-ns),"modified_exports":mod,"module_hash_changes":changed,"pdb_coverage_changes":cov}
