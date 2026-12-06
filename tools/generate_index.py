from pathlib import Path
import json, sys
ROOT=Path(__file__).resolve().parents[1]
items=[]
for f in sorted((ROOT/"catalogo").glob("*/*/LOCK.json")):
    r=json.loads(f.read_text(encoding="utf-8"))
    items.append({**{k:r[k] for k in ("id","name","category","tier","status")},"path":f.parent.relative_to(ROOT).as_posix(),"url":r["asset"]["upstream"]})
    # Canonical order matches the published index.
    items[-1]={k:items[-1][k] for k in ("id","path","name","category","tier","status","url")}
cats=sorted({i["category"] for i in items})
block=f"**Estado:** {len(items)} fichas documentais; nenhuma instalação homologada nesta revisão.\n\n## Encontre por finalidade\n\n"
tables=[]
for c in cats:
    lines=[f"### {c}","","| IA ou ferramenta | Perfil | Guia e fonte |","|---|---|---|"]
    for i in items:
        if i["category"]!=c: continue
        label="Referência" if i["status"]=="REFERENCIA_SEM_PESOS" else "Fonte do publicador"
        lines.append(f'| [{i["name"]}]({i["path"]}/README.md) | {i["tier"]} | [{label}]({i["url"]}) |')
    tables.append("\n".join(lines))
block+="\n\n".join(tables)+"\n\n"
p=ROOT/"README.md"; old=p.read_text(encoding="utf-8")
begin="<!-- INDEX:BEGIN -->\n"; end="<!-- INDEX:END -->"
if old.count(begin)!=1 or old.count(end)!=1: raise SystemExit("marcadores inválidos")
new=old.split(begin)[0]+begin+block+end+old.split(end)[1]
index=ROOT/"catalogo/INDEX.json"; data=json.dumps({"schema":1,"items":items},ensure_ascii=False,indent=2)+"\n"
if "--check" in sys.argv:
    if new!=old or data!=index.read_text(encoding="utf-8"): raise SystemExit("Índice desatualizado: execute python tools/generate_index.py")
    print("PASS: README e índice sincronizados")
else:
    p.write_text(new,encoding="utf-8"); index.write_text(data,encoding="utf-8")
    print("Índices atualizados")
