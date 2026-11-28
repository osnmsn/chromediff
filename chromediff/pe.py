import hashlib,uuid
def sha256(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()
def pdb_identity(path):
 import pefile
 try: pe=pefile.PE(str(path),fast_load=False)
 except Exception: return None
 try:
  for e in getattr(pe,"DIRECTORY_ENTRY_DEBUG",[]):
   if e.struct.Type!=2: continue
   cv=getattr(e,"entry",None)
   if cv is None: continue
   raw=getattr(cv,"PdbFileName",b"")
   name=raw.split(b"\\0",1)[0].decode("utf-8","replace") if isinstance(raw,bytes) else str(raw)
   name=name.replace(chr(92),"/").split("/")[-1]; g=getattr(cv,"Guid",None); age=getattr(cv,"Age",None)
   if not name or g is None or age is None: continue
   try: guid=uuid.UUID(bytes_le=bytes(g))
   except Exception:
    try: guid=uuid.UUID(str(g))
    except Exception: continue
   age=int(age); return {"pdb_name":name,"guid":guid.hex.upper(),"age":age,"key":guid.hex.upper()+f"{age:X}"}
 finally: pe.close()
 return None
def exports(path):
 import pefile
 pe=None
 try:
  pe=pefile.PE(str(path),fast_load=False); pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]])
  d=getattr(pe,"DIRECTORY_ENTRY_EXPORT",None); out=[]
  for x in (d.symbols if d else []):
   name=x.name.decode("utf-8","replace") if x.name else f"ordinal_{x.ordinal}"
   out.append({"name":name,"ordinal":int(x.ordinal),"rva":int(x.address)})
  return out
 except Exception as e: return [{"error":str(e)}]
 finally:
  if pe is not None: pe.close()
