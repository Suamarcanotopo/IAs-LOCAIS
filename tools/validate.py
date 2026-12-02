from pathlib import Path
import json, sys, copy, re
ROOT=Path(__file__).resolve().parents[1]
def validate(data):
    errors=[]; ids=set(); paths=set()
    def unique(i):
        if not isinstance(i,str) or not i or i in ids: errors.append("ID inválido/duplicado")
        else: ids.add(i)
    for item in data["items"]:
        p=item["path"]
        if p in paths or not re.fullmatch(r"catalogo/[a-z0-9-]+/[a-z0-9-]+",p): errors.append("path inválido/duplicado"); continue
        paths.add(p)
        f=ROOT/p/"LOCK.json"
        if not f.is_file() or not (ROOT/p/"README.md").is_file(): errors.append("ficha ausente"); continue
        r=json.loads(f.read_text(encoding="utf-8")); unique(r["id"])
        if any(r[k]!=item[k] for k in ("id","name","category","tier","status")): errors.append("índice divergente")
        for k in ("asset","tutorial","requirements","features","license","evals","knowledge","wiring"): unique(r[k]["id"])
        src=set()
        for s in r["sources"]:
            unique(s["id"]); src.add(s["id"])
            if not s["url"].startswith("https://"): errors.append("fonte insegura")
        if not src: errors.append("fonte ausente")
        for k in ("tutorial","requirements","features"):
            if not r[k]["source_ids"] or not set(r[k]["source_ids"])<=src: errors.append("source ID inválido")
        if r["download_status"]!="NAO_HOMOLOGADO": errors.append("promoção não autorizada em R1")
        if r["evals"]["lock"]!="NOT_RUN": errors.append("eval sem prova em R1")
        if item["url"]!=r["asset"]["upstream"]: errors.append("origem divergente")
    expected={str(f.parent.relative_to(ROOT)).replace("\\","/") for f in (ROOT/"catalogo").glob("*/*/LOCK.json")}
    if expected!=paths: errors.append("inventário divergente")
    readme=(ROOT/"README.md").read_text(encoding="utf-8")
    if any(f'{i["path"]}/README.md' not in readme for i in data["items"]): errors.append("README incompleto")
    return errors
def main():
    d=json.loads((ROOT/"catalogo/INDEX.json").read_text(encoding="utf-8"))
    e=validate(d)
    if e: print(e); return 1
    if "--self-test" in sys.argv:
        tests=[]
        a=copy.deepcopy(d); a["items"].append(copy.deepcopy(a["items"][0])); tests.append(a)
        a=copy.deepcopy(d); a["items"][0]["id"]="INVALID"; tests.append(a)
        a=copy.deepcopy(d); a["items"].pop(); tests.append(a)
        a=copy.deepcopy(d); a["items"][0]["path"]="../escape"; tests.append(a)
        a=copy.deepcopy(d); a["items"][0]["url"]="https://invalid.example"; tests.append(a)
        if not all(validate(t) for t in tests): print("contraprova falhou"); return 1
        print("PASS: 1 positivo + 5 negativos")
    else: print("PASS: estrutura do catálogo")
    return 0
if __name__=="__main__": sys.exit(main())
