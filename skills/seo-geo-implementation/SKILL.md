---
name: seo-geo-implementation
description: Use when a website needs technical SEO or AI-search discoverability auditing or fixes, including rendering, robots, sitemap, canonical URLs, structured data and webmaster integrations.
metadata:
  version: "2.0.0"
  language: "pt-BR"
  updated: "2026-11-05"
---

# SEO técnico e descoberta por IA

Corrigir acesso, compreensão técnica e elegibilidade das páginas públicas. Responder em português do Brasil, salvo preferência do projeto. Esta skill pode ser usada sozinha; auditoria de prontidão completa pertence a `website-launch-readiness`, conteúdo a `aeo-geo-content-writer` e análise de resultados a `search-visibility-monitoring`, quando disponíveis.

## Escolher o modo pelo pedido

| Modo | Entrega concluída quando |
| --- | --- |
| `plan` | Especificação e critérios de aceite estão documentados; nenhuma instalação é necessária. |
| `audit` | Achados têm URL, evidência, severidade e correção proposta; não editar apenas porque encontrou falha. |
| `implement` | Alterações autorizadas foram aplicadas e verificadas no ambiente disponível; pendências externas têm responsável. |

Reutilizar briefing, mapa de rotas, pesquisa, decisões e autorizações existentes. Pedir só o que bloquear uma ação concreta. Não reiniciar construção do site para corrigir canonical/sitemap.

## Executar

1. Identificar stack, domínio preferido, rotas públicas/restritas, deploy, política de bots e escopo autorizado. Inspecionar o estado atual antes de editar.
2. Ler [checklist técnico](references/technical-checklist.md), apenas itens aplicáveis. Resolver P0 antes de melhorias P1/P2. Prioridades expressam impacto operacional, não peso de ranking.
3. Na implementação, adaptar o mecanismo nativo existente. Consultar [receitas por stack](references/stack-recipes.md) somente quando necessário. Preservar URLs e SEO válidos; evitar metadados duplicados.
4. Para Search Console, Bing, sitemap e IndexNow, usar [operações de webmaster](references/webmaster-operations.md). Falta de Bing/DNS não bloqueia correções locais independentes.
5. Executar checks existentes pertinentes e inspecionar HTML/headers/XML do build alterado. Se publicação está autorizada e suas condições foram satisfeitas, prosseguir pelo mecanismo existente. Validar produção depois do deploy; não repetir aprovação já concedida.
6. Registrar evidências e encaminhar lacunas editoriais ou de medição ao especialista apropriado, sem expandir o pedido.

Quando disponível e pertinente ao escopo, use $claude-seo technical, page, sitemap ou schema para coletar evidências. Confirme os achados nas URLs ou no build alvo e registre-os no formato abaixo antes de propor uma ação.

## Invariantes

- Implementado, validado localmente, validado em produção, indexado e citado são estados distintos, vinculados a URL, mecanismo e data.
- Robots.txt não protege dados privados. Disallow não substitui noindex. Não expor staging para rastreamento.
- Busca, treinamento e navegação iniciada pelo usuário têm controles distintos; preservar preferências existentes. OAI-SearchBot e GPTBot são independentes.
- JSON-LD descreve fatos visíveis. Não inventar avaliações, endereço, credenciais, preços ou autoria.
- Consultar fontes oficiais atuais para controles, recursos e relatórios dependentes de plataforma. Registrar fonte/data; documentação antiga não decide suporte atual.
- llms.txt, schema, acesso de bot e submissão de sitemap não garantem ranking ou citação.

## Saída e handoff

Entregar diagnóstico, alterações, verificações executadas e pendências. Por achado registrar:

`id, URL, requisito, prioridade, status, ambiente, evidência, fonte_e_data, ação, responsável`

Status: `PASSOU | FALHOU | NÃO_VERIFICADO | NÃO_SE_APLICA`. Separar evidência fornecida da observada nesta execução. Caso restrições externas permaneçam, concluir o trabalho independente e indicar o que falta, sem chamar o site inteiro de pronto.

Handoff para outra skill: projeto/domínio, objetivo, modo, rotas/artefatos existentes, fatos confirmados, autorização vigente, evidências, pendências e próxima ação. Consultar a skill destino somente se essa próxima ação estiver no escopo. Se não estiver instalada, informar a capacidade ausente e fornecer um handoff utilizável; não simular execução.
