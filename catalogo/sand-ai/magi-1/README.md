# MAGI-1 / 1.1 — família de checkpoints

**PC avançado / servidor — candidato** · DOCUMENTADO_NAO_TESTADO.

## Capacidades documentadas
Geração de vídeo por blocos temporais, extensão, condicionamento por imagem e texto; nós ComfyUI e Dify DSL anunciados no README oficial.

## Requisitos e limites
4.5B: 24 GB VRAM recomendados; variante distill+FP8 com window_size=1: mínimo documentado 12 GB; 24B base/distill: 8 H100/H800; quantizado: 4 H100/H800 ou 8 RTX 4090. Compatibilidade AMD não comprovada.

## Fonte e instalação candidata
[Abrir fonte do publicador](https://huggingface.co/sand-ai/MAGI-1)

Escolher variante e conferir config, T5, VAE e runtime oficial. Testar extensão de três blocos de vídeo, continuidade de produto, VRAM e tempo. Não baixar no hardware abaixo do mínimo documentado.

## Licença
Apache-2.0 nos metadados HF e GitHub; conferir dependências. Não é parecer jurídico nem prova de autorização para todos os usos.

## Fontes
- [SRC-AI-sand-ai-magi-1-1](https://huggingface.co/sand-ai/MAGI-1) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE
- [SRC-AI-sand-ai-magi-1-2](https://github.com/SandAI-org/MAGI-1) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE
- [SRC-AI-sand-ai-magi-1-3](https://huggingface.co/sand-ai/MAGI-1/tree/main/ckpt/magi/4.5B_base) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE
- [SRC-AI-sand-ai-magi-1-4](https://huggingface.co/sand-ai/MAGI-1/tree/main/ckpt/magi/4.5B_distill_quant) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE
- [SRC-AI-sand-ai-magi-1-5](https://huggingface.co/sand-ai/MAGI-1/tree/main/ckpt/magi1.1/24B_base) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE
- [SRC-AI-sand-ai-magi-1-6](https://arxiv.org/abs/2505.13211) — REFERENCIA_BIBLIOGRAFICA_PIN_PENDENTE

**Eval: NOT_RUN.** [Registro técnico](LOCK.json) · [Voltar](../../../README.md)
