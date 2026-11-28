import html
from .util import write_json,write_lines
from .diff import compare
def create(folder,meta,chrome,chromium,previous):
 folder.mkdir(parents=True,exist_ok=True); exclusive=compare(chromium,chrome); delta=compare(previous,chrome)
 for name,obj in (("metadata.json",meta),("chrome_inventory.json",chrome),("chromium_inventory.json",chromium),("chrome_exclusive_diff.json",exclusive),("version_diff.json",delta),("modified_exports.json",delta.get("modified_exports",[]))): write_json(folder/name,obj)
 write_lines(folder/"chrome_exclusive_added.txt",exclusive["added"]); write_lines(folder/"version_added.txt",delta["added"]); write_lines(folder/"version_removed.txt",delta["removed"])
 rows=[]
 for mod,st in sorted(chrome.get("pdb_status",{}).items()):
  ident=st.get("identity") or {}; rows.append(f"{mod} | PDB={ident.get('pdb_name','N/A')} | downloaded={st.get('downloaded')} | command_succeeded={st.get('command_succeeded')} | parsed={st.get('parsed')}")
 write_lines(folder/"pdb_coverage.txt",rows)
 doc=("<!doctype html><html lang='en'><meta charset='utf-8'><title>ChromeDiff "+html.escape(meta["version"])+"</title><h1>ChromeDiff native symbol report</h1>"
 "<p>Channel: "+html.escape(meta["channel"])+"</p><p>Chrome: "+html.escape(meta["version"])+"</p><p>Chromium position: "+html.escape(meta["revision"])+"</p>"
 "<h2>Chrome-exclusive candidates</h2><p>"+str(len(exclusive["added"]))+" candidates</p><pre>"+html.escape("\n".join(exclusive["added"][:500]))+"</pre>"
 "<h2>Version delta</h2><p>Added "+str(len(delta["added"]))+"; removed "+str(len(delta["removed"]))+"; export RVA changes "+str(len(delta.get("modified_exports",[])))+"</p>"
 "<p>Public PDB coverage affects symbol results. RVA changes do not prove function-body changes.</p><h2>PDB coverage</h2><pre>"+html.escape("\n".join(rows))+"</pre></html>")
 (folder/"summary.html").write_text(doc,encoding="utf-8")
