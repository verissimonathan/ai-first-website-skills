---
name: website-launch-readiness
description: Use when a completed or published website needs a launch-readiness audit, a prioritized SEO/AEO/GEO checklist, or coordinated fixes and verification before being considered ready.
metadata:
  version: "1.0.0"
  language: "pt-BR"
  updated: "2026-11-05"
---

# Prontidão de lançamento e descoberta

Determinar o que falta para um site cumprir o objetivo de acesso, descoberta e conversão. Usar em site existente ou pré-lançamento; não reiniciar estratégia e construção aprovadas. Português do Brasil por padrão.

## Entrada e modo

Identificar domínio, ambiente, versão, rotas prioritárias, objetivo, acessos e evidências existentes. Descobrir pelo projeto/conexões antes de perguntar. Separar:

- `audit`: inspecionar e entregar checklist/backlog; nenhuma correção ou publicação implícita.
- `fix-and-verify`: executar correções autorizadas, validar e publicar somente quando isso fizer parte da autorização vigente e suas condições forem atendidas.

Usar o [checklist de 40 verificações](references/launch-checklist.md) como cobertura, não como obrigação cega. Por item determinar aplicabilidade e evidência necessária. Diagnóstico somente local pode terminar, mas não sustenta um veredito de produção.

## Executar

1. Fixar escopo: URLs, ambiente, plataformas pretendidas e critérios de sucesso. Inventariar fatos, aprovações, relatórios e testes disponíveis.
2. Avaliar cada item: `PASSOU | FALHOU | NÃO_VERIFICADO | NÃO_SE_APLICA`. Registrar URL/arquivo, data, ambiente, evidência e origem (fornecida/observada). Não preencher ausência de teste como passou.
3. Priorizar: P0 para bloqueio/exposição indevida; P1 para base de lançamento; P2 para evolução opcional. A prioridade final depende do escopo. Falta de dado de campo ou ferramenta isolada não é automaticamente P0.
4. No modo correção, encaminhar técnica a `seo-geo-implementation` e conteúdo a `aeo-geo-content-writer` quando disponíveis. Reutilizar evidências e autorizações; receber retorno com versão e checks. Sem especialista, executar apenas capacidades disponíveis e registrar limitações.
5. Conferir a versão final: no mínimo, inspecionar conteúdo/HTML, canonical e robots das rotas afetadas, sitemap e links impactados, além dos scripts de projeto pertinentes; se houver deploy autorizado, publicar pelo processo existente e inspecionar as URLs em produção. Build aprovado não prova estado publicado.
6. Fechar com o [relatório de prontidão](references/readiness-report.md). Para baseline/medição, usar `search-visibility-monitoring` se disponível; senão registrar URLs, data, eventos pretendidos, dados existentes e responsável pela coleta.

Quando houver um relatório do $claude-seo, reaproveite os checks que cobrem a mesma versão e ambiente. Registre no veredito a evidência aplicável e as verificações de prontidão ainda pendentes.

## Regras de decisão

- P0 conhecido não resolvido impede prontidão no escopo afetado. P0 não verificado impede certificar esse requisito, mas não impede concluir a auditoria nem trabalho independente.
- P1 faltante precisa aparecer como pendência ou exceção justificada com efeito e responsável; não declarar aprovado globalmente ocultando a lacuna.
- NÃO_SE_APLICA exige motivo de escopo/tipo de negócio. Falta de credencial significa NÃO_VERIFICADO, não não aplicável.
- Não exigir Bing, acesso DNS, artigo novo, blog, llms.txt ou protocolo de agentes sem necessidade concreta.
- O relatório separa prontidão técnica, estado de medição e resultados externos. HTTP 200, sitemap aceito e log de bot não comprovam indexação/citação.
- O objetivo "acessível a IAs" exige identificar plataformas e funções: busca, acesso a pedido do usuário e treinamento não são equivalentes.

## Encerramento

| Veredito | Significado |
| --- | --- |
| `PRONTO_PARA_PUBLICAR` | Critérios locais do escopo atendidos; não implica autorização nem validação de produção. |
| `PRONTO_EM_PRODUÇÃO` | Critérios aplicáveis verificados na versão pública; exceções explícitas e acompanhamento definido. |
| `PENDENTE_DE_CORREÇÃO` | Falhas conhecidas impedem cumprir critérios do escopo. |
| `AUDITORIA_PARCIAL` | Evidências insuficientes para certificar o escopo; parte concluída e limitações descritas. |

Precedência: falha conhecida impeditiva → PENDENTE_DE_CORREÇÃO; sem falha impeditiva conhecida, mas com evidência obrigatória faltante → AUDITORIA_PARCIAL; prontidão somente quando os critérios aplicáveis estiverem sustentados. Registrar cobertura parcial mesmo quando o primeiro veredito prevalecer.

Sempre acompanhar o veredito de escopo e ambiente. Indexação/citação entram como observações separadas por URL/plataforma/data, nunca como consequência presumida de prontidão.

Uma autorização anterior para deploy após checks é reutilizada. Se uma decisão externa nova for indispensável, preparar alteração concreta e concluir os itens independentes antes de solicitar essa decisão.
