# Qwen4 35B A3B Uncensored GGUF

**PC avançado / híbrido — candidato** · DOCUMENTADO_NAO_TESTADO.

## Capacidades
Derivado comunitário com comportamento de recusa modificado; texto e imagem. Não é release oficial Qwen. Não usar como agente autônomo privilegiado.

## Requisitos e limites
Q4_K_M 36 GB; Q6_K 51 GB; Q8_0 59,4 GB; mmproj 903 MB. Metadados do Hub indicam 56B parâmetros; nome comercial 35B A3B não equivale a tamanho total; tabela de embeddings adicional, conforme ficha. RAM/VRAM e contexto não medidos. Vulkan/ROCm candidatos; ZLUDA não comprovada.

## Fonte e plano de teste
[Abrir página do publicador](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF). Comparar original GGUF com derivado, mesma quantização e tarefas benignas em português; medir qualidade, memória, latência e respostas inseguras sem executar ações. Isolar sem credenciais, rede externa ou ferramentas; não promover se controles falharem.

## Licença
Apache-2.0 declarada pelo publicador; revisar cadeia de derivados. Não equivale a autorização universal de uso comercial.

## Fontes
- [SRC-AI-openuncensored-qwen4-35b-a3b-uncensored-gguf-1](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-openuncensored-qwen4-35b-a3b-uncensored-gguf-2](https://huggingface.co/Qwen/Qwen4-35B-A3B) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-openuncensored-qwen4-35b-a3b-uncensored-gguf-3](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-openuncensored-qwen4-35b-a3b-uncensored-gguf-4](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-openuncensored-qwen4-35b-a3b-uncensored-gguf-5](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-openuncensored-qwen4-35b-a3b-uncensored-gguf-6](https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/inference/llamacpp.html) — FONTE_CONSULTADA_PIN_PENDENTE

**Eval: NOT_RUN.** [Registro técnico](LOCK.json) · [Guia AMD](../../../guias/AMD-ZLUDA.md) · [Voltar](../../../README.md)
