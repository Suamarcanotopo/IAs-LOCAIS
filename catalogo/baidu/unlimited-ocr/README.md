# Unlimited-OCR

**Baidu · ERNIE, Unlimited · Texto, visão, OCR**

[Publicador baidu](../../../empresas/baidu/README.md) — VERIFICADO_HF. Estado: DOCUMENTADO_NAO_TESTADO; não homologado.

## Para que serve
Interpretação multimodal.

## Requisitos e acesso
Biblioteca declarada: transformers. Formatos: safetensors; 2 arquivo(s) com extensão de peso (não número de modelos). RAM/VRAM e compatibilidade AMD não medidas. Sem gate informado; download não testado.

## Orientação de uso
Consultar as instruções do card fixado (Release; Inference; Transformers; ── Single image supports two configs: gundam or base ──; gundam: base_size=1024, image_size=640, crop_mode=True; base: base_size=1024, image_size=1024, crop_mode=False; ── Multi page / PDF only uses base (image_size=1024) ──). Executar entrada sintética da tarefa; comparar saída com gabarito, memória e tempo; rejeitar formato inválido, falta de saída ou degradação. Fixar revisão, verificar dependências e licença; não habilitar código remoto sem revisão.

## Licença
Licença declarada no Hub: mit. Conferir texto, direitos de bases/derivados e uso comercial.

## Fontes
- [publicador](https://huggingface.co/baidu/Unlimited-OCR)
- [snapshot](https://huggingface.co/baidu/Unlimited-OCR/tree/17613a82366d5139300f00cf8984aef90dbfe57f)
- [model_card](https://huggingface.co/baidu/Unlimited-OCR/blob/17613a82366d5139300f00cf8984aef90dbfe57f/README.md)

**Evals: NOT_RUN.** [LOCK](LOCK.json) · [Voltar](../../../README.md)
