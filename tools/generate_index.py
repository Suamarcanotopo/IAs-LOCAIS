from pathlib import Path
import json, sys
ROOT=Path(__file__).resolve().parents[1]
items=[]
for f in sorted((ROOT/"catalogo").glob("*/*/LOCK.json")):
    r=json.loads(f.read_text(encoding="utf-8"))
    items.append({**{k:r[k] for k in ("id","name","category","tier","status")},"path":f.parent.relative_to(ROOT).as_posix(),"url":r["asset"]["upstream"]})
    # Canonical order matches the published index.
    items[-1]={k:items[-1][k] for k in ("id","path","name","category","tier","status","url")}
# Publisher classification is independent of model availability and license.
orgs=json.loads((ROOT/"empresas/INDEX.json").read_text(encoding="utf-8"))["items"]
by_profile={o["profile"].lower():o for o in orgs}
aliases={"anthropic":"Anthropic","openai":"openai","alibaba":"Qwen","wan":"Wan-AI","paddlepaddle":"PaddlePaddle","lightricks":"Lightricks","sand-ai":"sand-ai","comfy-org":"Comfy-Org"}
special={"catalogo/openuncensored/qwen4-35b-a3b-uncensored-gguf":"Derivado comunitário","catalogo/patientx/comfyui-zluda":"Fork comunitário","catalogo/ggml-org/qwen4-35b-a3b-gguf":"Conversão de terceiro","catalogo/stabilityai/stable-diffusion-1-5":"Espelho comunitário","catalogo/rundiffusion/juggernaut-xl":"Derivado — publicador identificado","catalogo/lykon/dreamshaper":"Derivado — publicador identificado","catalogo/lykon/dreamshaper-xl-1-0":"Derivado — publicador identificado","catalogo/sg161222/realvisxl-v5-0":"Derivado — publicador identificado","catalogo/h94/ip-adapter":"Projeto/publicador — conferir","catalogo/diffusers/controlnet-canny-sdxl-1-0":"Projeto/publicador — conferir","catalogo/civitai/cli":"Fonte primária — Civitai","catalogo/civitai/mcp-server":"Fonte primária — Civitai","catalogo/civitai/gen-skill":"Fonte primária — Civitai"}
def origin(i):
    if i["path"] in special: return special[i["path"]]
    u=i["url"]
    if u.lower().startswith("https://huggingface.co/"):
        o=by_profile.get(u.split("/")[3].lower())
    else:
        o=by_profile.get(aliases.get(i["path"].split("/")[1],"").lower())
    if not o: return "Fora do diretório — conferir"
    return {"VERIFICADO_HF":"Verificado HF","CORROBORADO_FONTE_PRIMARIA":"Fonte primária","VINCULO_DECLARADO_PENDENTE":"Vínculo pendente"}[o["status"]]
cats=sorted({i["category"] for i in items})
block=f"**Estado:** {len(items)} fichas documentais; nenhuma instalação homologada nesta revisão.\n\n## Encontre por finalidade\n\n"
tables=[]
for c in cats:
    lines=[f"### {c}","","| IA ou ferramenta | Perfil | Origem | Guia e fonte |","|---|---|---|---|"]
    for i in items:
        if i["category"]!=c: continue
        label="Referência" if i["status"]=="REFERENCIA_SEM_PESOS" else "Fonte do publicador"
        lines.append(f'| [{i["name"]}]({i["path"]}/README.md) | {i["tier"]} | {origin(i)} | [{label}]({i["url"]}) |')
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
