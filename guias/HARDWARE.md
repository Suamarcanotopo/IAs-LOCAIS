# Qual computador preciso?

RAM é memória do sistema; VRAM é memória da GPU; armazenamento guarda pesos. CPU pode executar alguns modelos mais lentamente. Quantização reduz tamanho, mas pode afetar qualidade; estimativa teórica de pesos = parâmetros × bits/8, antes de overhead, cache, buffers e ativação. MoE usa parte dos parâmetros por token, mas não elimina a necessidade de armazenar os demais. AMD/NVIDIA/Apple/CPU dependem do backend, drivers e versão; não presumir equivalência CUDA/ROCm/Metal/Vulkan. Perfis PC pessoal, avançado e servidor são triagem, não garantia. Registrar RAM, VRAM, GPU, SO, driver, modelo/revisão, contexto, latência e pico de memória em teste. Não baixar centenas de GB sem cálculo.

[Guia específico AMD, ROCm, Vulkan e ZLUDA](AMD-ZLUDA.md).
