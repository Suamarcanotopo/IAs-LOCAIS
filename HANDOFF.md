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
