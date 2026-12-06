# AMD: escolha o backend antes do modelo

Data: 06/12/2026. Nenhum teste próprio em GPU. ZLUDA não é uma IA e não garante compatibilidade CUDA universal. Preferir Vulkan ou ROCm nativo para GGUF. Em Windows, conferir versão e GPU na matriz AMD; suporte HIP não equivale a suporte de todas as bibliotecas PyTorch. RX 9060 XT = RDNA4/gfx1200.

## Fontes
- [Matriz AMD Windows](https://rocm.docs.amd.com/projects/radeon-ryzen/en/latest/docs/compatibility/compatibilityrad/windows/windows_compatibility.html)
- [HIP SDK: requisitos](https://rocm.docs.amd.com/projects/install-on-windows/en/latest/reference/system-requirements.html)
- [llama.cpp: build Vulkan/HIP](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md)
- [AMD: inferência llama.cpp](https://rocm.docs.amd.com/projects/ai-ecosystem/en/latest/inference/llamacpp.html)
- [ZLUDA upstream](https://github.com/vosen/ZLUDA) · [limitações HIP SDK](https://github.com/vosen/ZLUDA/blob/master/docs/src/hip_sdk.md)
- [ComfyUI-Zluda, fork comunitário](https://github.com/patientx/ComfyUI-Zluda)

## Candidatos por prioridade
| Prioridade | Modelo | Caminho | Evidência |
|---|---|---|---|
| 1 | [SD1.5](../catalogo/stabilityai/stable-diffusion-1-5/README.md) | ROCm / fork ZLUDA | Família listada pelo fork; NOT_RUN |
| 2 | [SDXL](../catalogo/stabilityai/sdxl-base-1-0/README.md) | ROCm / fork ZLUDA | Família listada; NOT_RUN |
| 3 | [Qwen4 GGUF original](../catalogo/ggml-org/qwen4-35b-a3b-gguf/README.md) | Vulkan / ROCm | Backends documentados; combinação NOT_RUN |
| 4 | [Qwen4 derivado](../catalogo/openuncensored/qwen4-35b-a3b-uncensored-gguf/README.md) | Vulkan / ROCm | Candidato isolado; comparar baseline |
| 5 | [SD3.5](../catalogo/stabilityai/stable-diffusion-3-5-medium/README.md), [Z-Image](../catalogo/alibaba/z-image-turbo/README.md), [FLUX](../catalogo/black-forest-labs/flux-1-schnell/README.md) | ROCm / fork | Famílias listadas; memória e versão pendentes |
| 6 | [Wan 2.2](../catalogo/wan/wan-2-2/README.md), [HunyuanVideo](../catalogo/tencent/hunyuanvideo-1-5/README.md) | ROCm / fork | Famílias listadas; alto risco de falta de VRAM |

## Protocolo de aceite
Fixar SO, driver, backend, GPU, versão, modelo, checksum e configuração. Usar entrada sintética, seed quando aplicável, contexto reduzido e execução isolada. Medir pico RAM/VRAM, tempo, tokens/s ou segundos/imagem, falhas e qualidade. Comparar CPU/Vulkan/ROCm antes de ZLUDA; não substituir ambiente estável. Rejeitar saída preta, travamento, OOM, regressão de qualidade ou consumo excessivo. Derivados com alterações comportamentais não devem receber credenciais, ferramentas ou acesso autônomo; comparar modelo-base e registrar risco. Nenhuma combinação marcada como homologada.
