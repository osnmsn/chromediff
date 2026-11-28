from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
CACHE=ROOT/"cache"; DOWNLOADS=CACHE/"downloads"; EXTRACTED=CACHE/"extracted"
PDB_CACHE=CACHE/"pdb"; PDB_DUMPS=CACHE/"pdb_dumps"; STATE=ROOT/"state"; OUTPUT=ROOT/"output"
CFT_URL="https://googlechromelabs.github.io/chrome-for-testing/last-known-good-versions-with-downloads.json"
VERSION_URL="https://chromiumdash.appspot.com/fetch_version"
RELEASES_URL="https://chromiumdash.appspot.com/fetch_releases"
SYMBOL_SERVER="https://chromium-browser-symsrv.commondatastorage.googleapis.com"
SNAPSHOT="https://storage.googleapis.com/chromium-browser-snapshots/Win_x64"
CHANNELS=("stable","beta","dev","canary")
CORE={"chrome.exe","chrome.dll","chrome_elf.dll","chrome_child.dll","chrome_renderer.dll","chrome_wer.dll","eventlog_provider.dll"}
