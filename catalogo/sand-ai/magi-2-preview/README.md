# MAGI-2 Preview 114B

**Servidor / cluster — candidato** · DOCUMENTADO_NAO_TESTADO.

## Capacidades documentadas
Vídeo e áudio conjuntos em clipes de 10 segundos; dois estágios até 1080p; 114B totais e 6B ativos por token.

## Requisitos e limites
8 GPUs NVIDIA Hopper, Python 3.12, CUDA recente, FFmpeg; ~307 GB de checkpoints. Não é o modelo comercial de 480B.

## Fonte e instalação candidata
[Abrir fonte do publicador](https://huggingface.co/sand-ai/MAGI-2-preview)

Usar tag Docker por commit e checkpoints pinados; validar vídeo de 10 segundos com áudio, memória por GPU e custo. Conferir MagiAttention/MagiCompiler e licenças componentes.

## Licença
Apache-2.0 nos metadados HF; revisar componentes. Não é parecer jurídico nem prova de autorização para todos os usos.

## Fontes
- [SRC-AI-sand-ai-magi-2-preview-1](https://huggingface.co/sand-ai/MAGI-2-preview) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE
- [SRC-AI-sand-ai-magi-2-preview-2](https://github.com/SandAI-org/MAGI-2-preview) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE
- [SRC-AI-sand-ai-magi-2-preview-3](https://sand.ai/blog/magi-2-preview/) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE
- [SRC-AI-sand-ai-magi-2-preview-4](https://github.com/SandAI-org/MAGI-2-preview/blob/main/Dockerfile) — FONTE_OFICIAL_CONFERIDA_PIN_PENDENTE

**Eval: NOT_RUN.** [Registro técnico](LOCK.json) · [Voltar](../../../README.md)
