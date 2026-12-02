"""Read-only source metadata audit; no downloads of weights, no execution."""
from pathlib import Path
import json, urllib.request, urllib.parse, re
ROOT=Path(__file__).resolve().parents[1]
for f in sorted((ROOT/"catalogo").glob("*/*/LOCK.json")):
    r=json.loads(f.read_text(encoding="utf-8"))
    for s in r["sources"]:
        u=urllib.parse.urlparse(s["url"]); bits=u.path.strip("/").split("/")
        if u.scheme!="https" or len(bits)<2 or not all(re.fullmatch(r"[A-Za-z0-9_.-]+",x) for x in bits[:2]): continue
        if u.hostname=="huggingface.co" and bits[0] not in ("collections","docs"):
            endpoint="https://huggingface.co/api/models/"+"/".join(bits[:2]); field="sha"
        elif u.hostname=="github.com":
            endpoint="https://api.github.com/repos/"+"/".join(bits[:2])+"/commits/HEAD"; field="sha"
        else: continue
        try:
            request=urllib.request.Request(endpoint,headers={"User-Agent":"ias-locais-curadoria/1","Accept":"application/json"})
            with urllib.request.urlopen(request,timeout=15) as resp: meta=json.load(resp)
            observed=meta.get(field)
            state="PENDENTE_PIN" if not s["revision"] else ("IGUAL" if s["revision"]==observed else "REVISAR_MUDANCA")
            print(json.dumps({"source_id":s["id"],"observed":observed,"locked":s["revision"],"status":state},ensure_ascii=False))
        except Exception as e:
            print(json.dumps({"source_id":s["id"],"status":"BLOCKED","reason":type(e).__name__}))
