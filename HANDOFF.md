# Handoff — checkpoint inicial

02/12/2026: repositório inicialmente vazio, bootstrap 882b8240c66671b178a7820eb3f95069c83ad052. R1: 19 fichas, 18 candidatos/ferramentas e 1 referência sem pesos confirmados. Fontes primárias consultadas, revisões imutáveis e hashes pendentes; nenhum modelo baixado/testado. AWS PT indisponível. Próximos passos: pin de revisões/licenças, teste de hardware por variante, ampliar categorias, verificar derivados comunitários e ativar monitoramento read-only mediante revisão. CI remoto e revisão independente NOT_RUN. Validador escrito; resultado de execução deve ser registrado separadamente. Não inferir acesso público pelo nome.

## R1.1 — índice e auditoria
Commit 60dfc42df998c3654501cbc7623957544cc141aa: gerador determinístico, workflow GitHub Actions e auditoria de metadados upstream somente leitura, agendada semanalmente. Releitura via conector de todas as 19 fichas: 19/19 verificações de estrutura, IDs por ficha, vínculos de fontes e não promoção; nas primeiras 9 também igualdade completa com INDEX, nas outras 10 identidade por path. 204 IDs verificados por namespace; não é execução do validador Python. CI remoto sem execução retornada na consulta; clone no ambiente isolado bloqueado por DNS. Sem prova de execução do monitor, sem pin/hash homologado e sem proteção de branch comprovada. Repositório público confirmado. Não alegar autoatualização contínua: mudança detectada é candidata à revisão, não publicação automática.

## R2 — expansão pública
20 novos candidatos de fontes de publicadores confirmadas por metadados HF; total 39 fichas, nenhuma instalação homologada. Navegação rápida, sugestões, revisão de tráfego e teste de aceite por ficha nova. Revisões e checksums pendentes. [Revisão R2](governanca/REVISAO-R2.md). Preservar 19 fichas anteriores. Não publicar números de tráfego sem medição; revisão independente NOT_RUN. Papers novos referenciados, leitura integral pendente.

### Evidência R2
Commit 9570489e10af7eb4275c31fd850ae3b363bb80d8 publicado. Gate JS pré-publicação: 39 IDs/path únicos; 20 fichas novas, 208 IDs internos distintos no lote; vínculos de fonte e NOT_RUN conferidos; contraprovas de duplicação e path inválido rejeitadas. Releitura remota pós-publicação: 39/39 IDs e links no README, 16 categorias, 46 arquivos modificados/adicionados. 19 fichas anteriores preservadas. GitHub Actions sem execução retornada; Python e modelos NOT_RUN. Métricas de tráfego ainda não observadas. Revisão interna aplicou contrato Coliseum; sem atestação independente.

## R3.1 — modelos leves e desenvolvimento
10 novas fichas com metadados de publicadores no Hub, total 49; links, testes previstos e licenças preliminares. Sem instalação, pin ou licença integral homologados. Curadoria de prompts e fontes de aprendizado pertence a biblioteca separada; não replicar em catálogo local nem expor conteúdo privado. ECP/Coliseum aplicados metodologicamente; revisão independente NOT_RUN.

## R4.1 — áudio e multimídia
Baseline 73cc744e2931e2a2b40a6a5ec6184a02c3295856. 19 fichas adicionais, total 68, 17 categorias. Metadados HF conferidos; IDs, URLs primárias e caminhos únicos, 49 fichas preservadas, 68 links no README. Licenças e variantes claramente diferenciadas; MusicGen NC não recomendado para comércio. Demucs: consulta HF sem resultado, não incluído; investigar GitHub oficial em lote posterior. ACE-Step e CogVideoX usam IDs canônicos retornados. Nenhuma instalação, download de pesos ou teste de modelo; pin/checksum e CI pendentes. Revisão interna RETEST. Não copiar conteúdo da biblioteca de prompts nem expor repositório privado. Rollback por revert.

### Evidência posterior R4.1
Commit c2404e7c86a2279009a03860f52b90debd6e32dd: [GitHub Actions #46950595720](https://github.com/Suamarcanotopo/IAs-LOCAIS/actions/runs/46950595720) retornou completed/success para push. Releitura remota: 68 IDs distintos e 68 links no README; gate JS de pré-publicação positivo, duplicidade e path inválido rejeitados; 190 IDs novos. Workflow estrutural, não teste de modelos, nem comprovação de execução do monitor agendado. A evidência se refere ao commit R4.1, não ao commit documental posterior. Revisão independente NOT_RUN.

## R4.2 — Sand.ai (03/12/2026)
7 fichas novas: 3 famílias de pesos publicados, 2 ferramentas e 2 referências sem pesos localizados. 75 fichas no total; 68 anteriores preservadas. Diferenciar MAGI-2 Preview 114B e MAGI-2 comercial 480B. Fontes oficiais e requisitos registrados; sem instalação, uso de API ou pagamento. AMD não homologado. Guia de prompts pertence à curadoria de aprendizagem; integração audiovisual pertence ao projeto executor. Não expor repositório privado. ECP/Coliseum aplicados metodologicamente, revisão independente NOT_RUN. Rollback por revert.

## R4.3 — 2026-12-06 — Qwen4 e AMD
Baseline 41dad72042c493fd6d0ed6e8b5aca2d14fc5b6c8. 8 fichas novas (3 Qwen/derivado, 2 ferramentas, 3 modelos visuais), total 83. Guia AMD com prioridade de backend nativo, fork experimental e comparação com modelo original. Nenhum modelo/driver instalado. Fontes consultadas, licença integral, revisão/hash e execução pendentes. Preservar 75 registros; sem alteração no ListOFprompts ou Render-creators. Gate JS positivo e contraprovas de duplicação e referência órfã; revisão independente NOT_RUN. Rollback por revert.

## R5.1 — 2026-12-06 — diretório de publicadores
Baseline 9e37207f8470eb0c2cbcad77c15d2e94bbbee70f. 78 perfis corporativos/declarados consultados: 47 com selo HF, 2 corroborados por fonte primária, 29 pendentes; 13 perfis separados por não serem fontes corporativas confirmadas. 11.507 registros somados no Hub, não modelos únicos nem instalações; 355 links representativos. 83 fichas e IDs anteriores preservados; expansão individual em lote seguinte. Somente evidência pública de perfis; sem publicar associação pessoal de seguimento. Nenhuma instalação, auditoria independente ou licença integral comprovada. CI pendente. Rollback por revert.

## R5.2 — 2026-12-06
Base d2d3ddbfc37161208e165274f29e079d62234b0e. 64 fichas adicionadas (147 total); 77 metadados consultados, 64 cards recuperados com títulos de seções, 13 não recuperados; 13 duplicatas/entradas já existentes não recriadas. Revisões do Hub fixadas nas novas fichas, sem checksum de pesos. 78 READMEs de publicadores vinculados ao catálogo. 355 links representativos, expansão individual incompleta. Não instalar nem promover. Teste JS de unicidade/referência, contraprova de duplicação e ID órfão; CI e revisão independente pendentes. Rollback por revert.

## R5.3 — 2026-12-07
Baseline 49bafe63033db969a6bd1eff66f5fc770686659e. 10 modelos e 3 ferramentas/referências adicionados; 160 fichas, 147 IDs anteriores preservados. API Civitai REX TLS BLOCKED; metadados HF 10/10 consultados; dois links cruzados de autores, não versões/bytes verificados. Guia Civitai; nenhuma execução/download/API paga, revisão de licença e pins pendentes; CI pendente. Skill externa não instalada. Rollback por revert.

## Curadoria de código — 08/12/2026 (Draft)
Baseline d8a9cb398459fc9b5523542868e0f3901f1b0847. 160 fichas preservadas, 16 novas fichas, total 176; 7 modelos, 4 ferramentas, 5 serviços. Guia conecta fichas existentes e novas. Fontes de publicadores consultadas, Qwen serviço conteúdo indisponível; pin, licença integral, execução, CI e revisão independente NOT_RUN. PR #1 aberta com paths README/HANDOFF; reconciliar antes de merge. Nenhuma informação privada publicada. Rollback: fechar PR.
