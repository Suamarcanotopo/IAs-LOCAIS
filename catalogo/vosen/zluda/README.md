# ZLUDA

**AMD / CUDA experimental** · DOCUMENTADO_NAO_TESTADO.

## Capacidades
Camada de compatibilidade CUDA em GPUs não NVIDIA; não é modelo. Suporte depende de aplicativo, build e backend.

## Requisitos e limites
GPU/driver/HIP suportados; upstream e forks diferem. Guia HIP SDK alerta falta de suporte ML nessa rota; não presumir PyTorch universal.

## Fonte e plano de teste
[Abrir página do publicador](https://github.com/vosen/ZLUDA). Testar aplicação benigna em ambiente separado; comparar backend nativo; verificar versão, hash, DLLs e saída; rollback sem alterar instalação estável.

## Licença
Revisar licenças do release e componentes. Não equivale a autorização universal de uso comercial.

## Fontes
- [SRC-AI-vosen-zluda-1](https://github.com/vosen/ZLUDA) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-vosen-zluda-2](https://vosen.github.io/ZLUDA/) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-vosen-zluda-3](https://zluda.readthedocs.io/latest/faq.html) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-vosen-zluda-4](https://github.com/vosen/ZLUDA/blob/master/docs/src/hip_sdk.md) — FONTE_CONSULTADA_PIN_PENDENTE
- [SRC-AI-vosen-zluda-5](https://rocm.docs.amd.com/projects/radeon-ryzen/en/latest/docs/compatibility/compatibilityrad/windows/windows_compatibility.html) — FONTE_CONSULTADA_PIN_PENDENTE

**Eval: NOT_RUN.** [Registro técnico](LOCK.json) · [Guia AMD](../../../guias/AMD-ZLUDA.md) · [Voltar](../../../README.md)
