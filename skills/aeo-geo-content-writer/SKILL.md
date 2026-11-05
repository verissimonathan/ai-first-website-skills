---
name: aeo-geo-content-writer
description: Use when a project needs SEO, AEO or GEO editorial research, briefs, outlines, articles, comparisons, FAQs, content revisions or topic planning grounded in verifiable evidence.
metadata:
  version: "2.0.0"
  language: "pt-BR"
  updated: "2026-11-05"
---

# Conteúdo para SEO, AEO e GEO

Produzir informação que resolva uma pergunta real e possa ser verificada. Português do Brasil por padrão; localizar idioma, mercado, fontes e termos conforme o público. Reutilizar briefing e pesquisa existentes.

## Selecionar a entrega

| Pedido | Entrega | Encerramento |
| --- | --- | --- |
| Pauta/calendário | Mapa de intenção e backlog priorizado | Pautas propostas, sem artigos inventados para preencher o plano. |
| Brief/estrutura | Brief e outline | Entrega solicitada concluída; texto não produzido nem aprovado. |
| Artigo | Corpo, metadados, fontes e QA | Rascunho ou texto revisado conforme evidências e autorização. |
| Revisão | Diagnóstico e texto ajustado | Mudanças e lacunas documentadas; preservar slug publicado. |

Uma pauta aprovada não equivale a brief ou texto aprovados. Preencher lacunas reversíveis como propostas e continuar a entrega pedida; não reabrir a aprovação do tema sem motivo. Se houver brief aprovado, preservar intenção, público, mercado e CTA. Divergência material de fontes pede ajuste explícito, não fabricação de prova.

## Processo

1. Definir pergunta central, público e decisão que o leitor conseguirá tomar. Separar artigo educativo de página comercial existente para evitar duplicação de intenção.
2. Consultar [pesquisa, evidências e revisão](references/research-and-qa.md). Reutilizar fontes datadas pertinentes; revalidar informações voláteis ou decisivas. Não repetir toda pesquisa apenas porque houve handoff.
3. Escolher contribuição própria demonstrável: análise, explicação especializada, exemplo, síntese crítica, método ou ferramenta. Dados próprios são uma possibilidade, não pré-requisito para todo guia.
4. Selecionar um [formato editorial](references/content-formats.md) se útil. Redigir para o leitor, com resposta clara, contexto, condições e fontes próximas. Não impor tamanho, FAQ ou fragmentação artificial para IA.
5. Revisar afirmações, links, autoria e alegações comerciais conforme o tipo de entrega. Avaliar artigo somente quando houver artigo. Não usar nota numérica como substituto de evidência.
6. Entregar o pacote abaixo. Para integração técnica, usar `seo-geo-implementation` se disponível e no escopo; para análise recorrente de resultados, `search-visibility-monitoring`, opcional. Sem ela, usar o protocolo mínimo na referência local. Um pedido editorial não autoriza deploy.

## Handoff editorial

Registrar em formato legível ou estruturado:

`project, article_id, deliverable_type, mode, intent, audience, market, language, approval_scope, artifacts_present, verified_facts, sources, proposed_url, existing_links, pending_claims, next_action, owner`

- `deliverable_type`: tipo principal `topic-plan | brief | outline | article | revision`; artefatos secundários vão em `artifacts_present`. `mode`: `plan | write | revise`.
- `approval_scope`: identificar separadamente pauta, brief, texto e publicação, com evidência da instrução/aceite. Reutilizar autorização existente; não criar gate adicional se o usuário já autorizou aquela ação.
- Metadados: title, description, H1 e slug proposto; indicar canonical/JSON-LD candidatos ao responsável técnico, sem alegar implementação.
- `existing_links`: distinguir destino informado, verificado e planejado. Destino futuro não vira link publicado.
- `artifacts_present`: listar somente arquivos/entregas realmente produzidos. Brief não é corpo publicável.
- `pending_claims`: afirmação, evidência faltante, responsável e impacto no texto.

## Publicação e qualidade

Sem inventar números, estudos, experiência, especialistas, avaliações ou resultados. Exemplos hipotéticos são identificados. Informação sensível recebe revisão proporcional ao tipo de alegação; ver critérios na referência.

FAQ útil é conteúdo. Elegibilidade de schema e rich results depende do recurso atual, não do formato editorial. Conferir a documentação quando recomendar recursos; o Google retirou FAQ rich results em 2026. Referência revisada em 2026-11-05: [entrada de maio de 2026](https://developers.google.com/search/updates#may-2026).

Não prometer indexação, ranking, menção ou citação. Não transformar correlação observacional em causalidade nem volume de buscas em volume de prompts de IA.

Concluir com entrega solicitada, evidências/pendências e próximo passo concreto. Se a publicação depender de revisão ainda não feita, entregar a parte concluída e identificar exatamente o que falta. Sem ferramentas de pesquisa, fontes não acessadas permanecem não verificadas.
