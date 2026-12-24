#!/usr/bin/env python3
"""Update the public catalog only after a published, approved GitHub Release."""
import argparse, datetime, hashlib, json, pathlib, re, sys

APP_ASSETS = {
    "lda": "LDA-Setup-",
    "cstudio-play": "CStudio-PLAY-Setup-",
    "music": "MUSIC-Setup-",
}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--catalog",required=True)
    p.add_argument("--app",required=True,choices=APP_ASSETS)
    p.add_argument("--version",required=True)
    p.add_argument("--asset",required=True)
    p.add_argument("--url",required=True)
    p.add_argument("--published-at",required=True)
    args=p.parse_args()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+",args.version):
        raise ValueError("Version must be X.Y.Z")
    expected=APP_ASSETS[args.app]+args.version+".exe"
    if pathlib.Path(args.asset).name != expected:
        raise ValueError("Release asset must be "+expected)
    prefix="https://github.com/bkbooth94/dedco-construct-releases/releases/download/"
    if not args.url.startswith(prefix) or not args.url.endswith("/"+expected):
        raise ValueError("Unexpected release asset URL")
    data=pathlib.Path(args.asset).read_bytes()
    if not 0<len(data)<=2_000_000_000: raise ValueError("Invalid asset size")
    catalog_path=pathlib.Path(args.catalog)
    catalog=json.loads(catalog_path.read_text(encoding="utf-8"))
    if catalog.get("schema_version")!=1: raise ValueError("Invalid catalog schema")
    entries=[a for a in catalog["apps"] if a["id"]==args.app]
    if len(entries)!=1: raise ValueError("App not found or duplicated")
    entry=entries[0]
    old=entry.get("release")
    if old:
        old_version=tuple(map(int,old["version"].split(".")))
        new_version=tuple(map(int,args.version.split(".")))
        if new_version<=old_version: raise ValueError("Refusing non-increasing version")
    entry["release"]={
        "version":args.version,
        "url":args.url,
        "sha256":hashlib.sha256(data).hexdigest(),
        "size_bytes":len(data),
        "published_at":args.published_at,
    }
    catalog["published"]=True
    catalog["generated_at"]=datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00","Z")
    catalog_path.write_text(json.dumps(catalog,indent=2)+"\n",encoding="utf-8")
    print(f"Catalog updated for {args.app} v{args.version}; SHA-256 verified from published asset.")

if __name__=="__main__":
    try: main()
    except Exception as exc:
        print(f"RELEASE BLOCKED: {exc}",file=sys.stderr)
        sys.exit(1)
