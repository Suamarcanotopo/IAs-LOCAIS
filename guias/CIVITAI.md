# Civitai — curadoria visual local-first

Consulta 07/12/2026. Civitai é plataforma oficial de distribuição, não certificado de autoria de cada modelo. Esta revisão usa somente fontes públicas SFW; não recomenda modelos de identidade de terceiros sem autorização, conteúdo adulto ou espelhos não verificados. Tentativas diretas de consulta API no REX retornaram CERTIFICATE_VERIFY_FAILED: certificate has expired; nenhuma desativação TLS, autenticação ou download. Os 10 modelos abaixo foram conferidos via metadados do Hub e documentação relacionada, não via API Civitai. DreamShaper e RealVisXL têm links Civitai no card do publicador; não afirmar equivalência dos arquivos/version IDs. Nenhuma origem oficial presumida. Dados de clientes, chaves e mídia privada nunca são enviados automaticamente.

## Fontes oficiais
- [Civitai](https://civitai.com/) · [Developer docs](https://github.com/civitai/civitai-developer-docs) · [API modelos](https://github.com/civitai/civitai-developer-docs/blob/main/site/reference/models.md) · [Versões e hashes](https://github.com/civitai/civitai-developer-docs/blob/main/site/reference/model-versions.md)
- [MCP](https://github.com/civitai/civitai-mcp-server) · [CLI](https://github.com/civitai/cli) · [Skill Gen](https://github.com/civitai/civitai-gen-skill) · [SKILL.md](https://github.com/civitai/civitai-gen-skill/blob/main/civitai-gen/SKILL.md) · [Orquestração](https://github.com/civitai/civitai-developer-docs/blob/main/orchestration/guide/workflows.md)
- [Autenticação](https://github.com/civitai/civitai-developer-docs/blob/main/site/guide/authentication.md) · [Verificação de arquivos](https://github.com/civitai/civitai/blob/main/docs/features/model-file-scanning.md)
- [ComfyUI docs](https://docs.comfy.org/)

## Fichas desta revisão
| Ficha | Finalidade | Origem |
|---|---|---|
| [Juggernaut XL](../catalogo/rundiffusion/juggernaut-xl/README.md) | Imagem | Derivado — publicador identificado |
| [DreamShaper](../catalogo/lykon/dreamshaper/README.md) | Imagem | Derivado — publicador identificado |
| [DreamShaper XL 1.0](../catalogo/lykon/dreamshaper-xl-1-0/README.md) | Imagem | Derivado — publicador identificado |
| [RealVisXL V5.0](../catalogo/sg161222/realvisxl-v5-0/README.md) | Imagem | Derivado — publicador identificado |
| [SDXL-Lightning](../catalogo/bytedance/sdxl-lightning/README.md) | Imagem | Vínculo pendente |
| [AnimateDiff-Lightning](../catalogo/bytedance/animatediff-lightning/README.md) | Vídeo | Vínculo pendente |
| [IP-Adapter](../catalogo/h94/ip-adapter/README.md) | Edição de imagens | Projeto/publicador — conferir |
| [ControlNet Canny SDXL 1.0](../catalogo/diffusers/controlnet-canny-sdxl-1-0/README.md) | Edição de imagens | Projeto/publicador — conferir |
| [FLUX.1 Depth dev LoRA](../catalogo/black-forest-labs/flux-1-depth-dev-lora/README.md) | Edição de imagens | Verificado HF |
| [FLUX.1 Canny dev LoRA](../catalogo/black-forest-labs/flux-1-canny-dev-lora/README.md) | Edição de imagens | Verificado HF |
| [Civitai CLI](../catalogo/civitai/cli/README.md) | Ferramentas | Fonte primária — Civitai |
| [Civitai MCP Server](../catalogo/civitai/mcp-server/README.md) | Ferramentas | Fonte primária — Civitai |
| [Civitai Gen Skill (serviço remoto)](../catalogo/civitai/gen-skill/README.md) | Ferramentas | Fonte primária — Civitai |

## Tipos de ativo
Checkpoint (base ou derivado), LoRA (adaptação, não modelo completo), ControlNet (condicionamento), IP-Adapter (referência), VAE, upscaler, motion module, textual inversion e workflow. Separar cada dependência e compatibilidade de família. Não usar LoRA FLUX em SDXL ou vice-versa. Identificar variantes, encoder, VAE, scheduler, resolução e steps. Não confundir serviço remoto com inferência local.

## Protocolo de descoberta e validação
1. Consultar somente API oficial com TLS válido, nsfw=false, seleção SFW e filtro de finalidade; rejeitar recursos moderados, POI/menores ou sem consentimento. Paginar com cursor. Sem espelhos não verificados.
2. Registrar autor, modelId, modelVersionId, fileId, AIR, base, formato, tamanho, SHA-256 publicado, origem/licença/atribuição e direitos de derivados; SHA-256 real medido após download autorizado. API by-hash permite identificar arquivo existente; não é prova de licença ou autoria.
3. Verificar scan do serviço e scan próprio, preferir safetensors; formatos pickle/exec e custom nodes ficam bloqueados até revisão. Safetensors não valida conteúdo nem workflow. Fixar versão do runtime/nós. Workflow JSON não deve disparar instalação, upload, execução remota ou cobrança automaticamente.
4. Em ComfyUI usar loader da arquitetura e pasta apropriada (checkpoints, loras, controlnet, upscale_models, vae conforme runtime); confirmar nomes e requisitos na documentação atual. Não baixar ou instalar automaticamente. Registrar GPU, driver, RAM/VRAM, resolução, seed, scheduler, steps, CFG, pesos/strength e tempos. Na RX 9060 XT 8GB iniciar com SD1.5 e depois SDXL, um componente por vez, offload quando suportado; ROCm nativo antes de ZLUDA, sem prova da combinação.
5. Teste positivo e negativos: base divergente, arquivo trocado, licença ausente, nó desconhecido, input de cliente sem consentimento, job com timeout. Bloquear execução ou distribuição, não excluir histórico. Não usar material de clientes no canário.

## Skills e owners (candidatos)
Civitai-gen v1.0.5: MIT declarada, Node18+, API key, rede, geração remota. MCP: pesquisa read-only separada das ações de escrita, sem auto-post. CLI: consulta/download autorizado. Importar conhecimento, não instalar Skills externas automaticamente. Render-creators consome modelos via Generative Media Runtime; Pipeline Architect controla submit/poll/reconcile e orçamento; Runtime Engineer valida arquivos; Composer controla edição e máscaras; Director/VDG validam briefing; Voice Engine usa capacidade autorizada de áudio. TraceProof/CyberSec/Coliseu auditam. Nenhuma nova Skill canônica autorizada por esta ficha; donos e contratos existentes prevalecem.

## Próxima rodada
Após restabelecer TLS, consultar versões exatas, hashes e direitos Civitai, sem remover proteções. Candidatos ainda não verificados diretamente: 4x UltraSharp, workflows de ComfyUI, LoRAs de produto e iluminação, outros ControlNets. Não criar IDs de modelo/version fictícios. Priorizar comparação SD1.5/SDXL em 8GB, checkpoint original vs derivado, LoRA única vs sem LoRA. Critérios propostos: zero mismatch crítico, nenhuma alteração de geometria não autorizada, tempo e memória medidos, direitos comerciais comprovados antes de entrega. NOT_RUN.
