# Qwen4 35B A3B GGUF

**PC avançado / híbrido — candidato** · DOCUMENTADO_NAO_TESTADO.

## Capacidades
Quantização do modelo Qwen publicada por ggml-org; baseline para comparação do derivado.

## Requisitos e limites
Runtime llama.cpp com suporte à arquitetura; Vulkan/ROCm candidatos; conferir tamanho real, RAM, VRAM e projeção visual.

## Fonte e plano de teste
[Abrir página do publicador](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF). Primeiro medir baseline CPU e Vulkan, depois ROCm se compatível. Comparar mesmo arquivo e contexto; não presumir equivalência de velocidade.

## Licença
Apache-2.0 declarada. Não equivale a autorização universal de uso comercial.

## Fontes
- [SRC-AI-ggml-org-qwen4-35b-a3b-gguf-1](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-ggml-org-qwen4-35b-a3b-gguf-2](https://huggingface.co/Qwen/Qwen4-35B-A3B) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-ggml-org-qwen4-35b-a3b-gguf-3](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-ggml-org-qwen4-35b-a3b-gguf-4](https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/inference/llamacpp.html) — FONTE_CONSULTADA_PIN_PENDENTE

**Eval: NOT_RUN.** [Registro técnico](LOCK.json) · [Guia AMD](../../../guias/AMD-ZLUDA.md) · [Voltar](../../../README.md)
