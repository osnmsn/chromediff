from urllib.parse import urlparse
from .config import *
from .net import get_json
from .util import log
def resolve(s,channel):
 data=get_json(s,CFT_URL); key=channel.capitalize(); rel=data.get("channels",{}).get(key)
 if not rel: raise RuntimeError(f"No Chrome {key} channel metadata")
 ver=rel["version"]; asset=next((x for x in rel.get("downloads",{}).get("chrome",[]) if x.get("platform")=="win64"),None)
 if not asset: raise RuntimeError(f"No win64 download for {ver}")
 u=urlparse(asset["url"])
 if u.scheme!="https" or u.hostname not in {"storage.googleapis.com","edgedl.me.gvt1.com"}: raise RuntimeError("Unexpected Chrome download URL")
 rev=None
 try: rev=get_json(s,VERSION_URL,{"version":ver}).get("chromium_main_branch_position")
 except Exception as e: log(f"Version lookup failed: {e}")
 if not rev:
  rows=get_json(s,RELEASES_URL,{"platform":"Windows","channel":key,"num":200,"offset":0})
  hit=next((x for x in rows if x.get("version")==ver),None)
  if hit: rev=hit.get("chromium_main_branch_position")
 if not rev: raise RuntimeError(f"Cannot map Chrome {ver} to Chromium revision; refusing to guess")
 rev=str(rev); log(f"Chrome {key} {ver}; Chromium position {rev}")
 return {"channel":channel,"version":ver,"revision":rev,"chrome_url":asset["url"],"chromium_url":f"{SNAPSHOT}/{rev}/chrome-win.zip"}
