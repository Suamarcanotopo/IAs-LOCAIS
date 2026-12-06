# language-perceiver

**Google · Perceiver · Pesquisa multimodal**

[Publicador deepmind](../../../empresas/deepmind/README.md) — VINCULO_DECLARADO_PENDENTE. Estado: DOCUMENTADO_NAO_TESTADO; não homologado.

## Para que serve
Predição de texto mascarado.

## Requisitos e acesso
Biblioteca declarada: transformers. Formatos: bin, safetensors; 2 arquivo(s) com extensão de peso (não número de modelos). RAM/VRAM e compatibilidade AMD não medidas. Sem gate informado; download não testado.

## Orientação de uso
Consultar as instruções do card fixado (Perceiver IO for language; Model description; Intended uses & limitations; How to use; prepare input; mask " missing.". Note that the model performs much better if the masked span starts with a spa; forward pass). Executar entrada sintética da tarefa; comparar saída com gabarito, memória e tempo; rejeitar formato inválido, falta de saída ou degradação. Fixar revisão, verificar dependências e licença; não habilitar código remoto sem revisão.

## Licença
Licença declarada no Hub: apache-2.0. Conferir texto, direitos de bases/derivados e uso comercial.

## Fontes
- [publicador](https://huggingface.co/deepmind/language-perceiver)
- [snapshot](https://huggingface.co/deepmind/language-perceiver/tree/47a1ba43d8198ea10cf9a158fce114953e9441a1)
- [model_card](https://huggingface.co/deepmind/language-perceiver/blob/47a1ba43d8198ea10cf9a158fce114953e9441a1/README.md)

**Evals: NOT_RUN.** [LOCK](LOCK.json) · [Voltar](../../../README.md)
