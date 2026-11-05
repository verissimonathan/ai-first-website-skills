---
name: ai-first-website-builder
description: Use when planning, building or substantially redesigning a commercial website from a business brief, with coordinated architecture, UX, content and SEO/AEO/GEO requirements.
metadata:
  version: "2.0.0"
  language: "pt-BR"
  updated: "2026-11-05"
---

# Construção de sites orientados a descoberta

Coordenar o projeto a partir do contexto real do negócio. Português do Brasil por padrão. Entrar no estágio em que o projeto está; preservar trabalho, decisões e autorizações existentes.

## Selecionar escopo

- `plan`: entregar estratégia, mapa de páginas, direção de experiência e backlog. O plano solicitado termina como entrega concluída; não exige instalação, código ou aprovação para poder ser entregue.
- `build`: implementar o escopo pedido, reutilizando estratégia aprovada e resolvendo lacunas materiais antes de depender delas.
- Site já construído pedindo prontidão: encaminhar a `website-launch-readiness`, se disponível. Correção técnica pontual: `seo-geo-implementation`. Artigo isolado: `aeo-geo-content-writer`. Não reiniciar a construção nesses casos.

## Responsabilidades

| Frente | Proprietário | Entrada/retorno |
| --- | --- | --- |
| Negócio, arquitetura, UX/copy e prioridades | Esta skill | Brief real → plano ou site coerente com oferta e conversão |
| Renderização, SEO técnico e integrações | `seo-geo-implementation` | Rotas/stack/modo → blueprint ou implementação e evidências |
| Pesquisa editorial e conteúdo | `aeo-geo-content-writer` | Pauta/entrega/aprovação → brief, outline, artigo ou revisão |
| QA de lançamento e produção | `website-launch-readiness` | Versão/checks/autorização → veredito de prontidão e pendências |
| Baseline e evolução | `search-visibility-monitoring` | Publicação/dados/objetivo → medição e backlog |

As outras skills são capacidades complementares. Ler apenas a que atende à próxima ação autorizada; não carregar todas por padrão. Se alguma faltar, concluir a parte independente e declarar a lacuna. Não simular que ela rodou. A execução pode ser sequencial; delegar somente quando permitido pelo ambiente e útil ao projeto.

## Processo adaptável

1. **Consolidar contexto:** oferta, público, mercado, diferenciais comprovados, CTA, stack, domínio, ativos e restrições. Usar [brief e entregáveis](references/project-workflow.md) quando precisar de estrutura. Não exigir formulário novo se já existe briefing.
2. **Propor arquitetura e experiência:** associar intenção/tarefa a cada URL, evidência, CTA e relações internas. Nas migrações, preservar/mapear URLs existentes. Usar pesquisa disponível; distinguir demanda observada de hipótese.
3. **Definir o trabalho editorial:** separar páginas comerciais de artigos; priorizar contribuição real. Usar a mesma pesquisa datada entre frentes, revalidando fatos decisivos ou voláteis.
4. **Resolver decisões materiais:** apresentar proposta concreta quando falta autorização para escolha/publicação. Reutilizar aprovação anterior dentro de seu alvo e condições; não criar aprovação por trilha automaticamente. Em modo plan, entregar plano e registrar decisões para execução futura.
5. **Construir se solicitado:** técnica e conteúdo integram-se às rotas reais. Revalidar briefing se pesquisa contradizer uma alegação comercial; não inventar provas para concluir uma seção.
6. **Concluir o escopo:** plano termina com plano; build inclui checks pertinentes. Publicação autorizada prossegue quando condições estiverem satisfeitas, seguida de verificação em produção. Para prontidão abrangente, usar a skill correspondente.
7. **Preparar operação:** registrar versão, data, URLs, conversão esperada, baseline disponível e responsáveis. Medição recorrente só quando pedida; não criar automação ou notificações por conta própria.

## Critérios e limites

Arquitetura deve servir necessidades reais; não gerar páginas em massa por cidade/keyword. Provas, contatos, qualificações e resultados precisam ser verificáveis. Páginas sensíveis recebem evidências proporcionais ao risco.

Não substituir produto, stack ou estratégia aprovada sem justificativa concreta. Não expor dados privados/staging para descoberta. Política de treinamento de IA permanece uma decisão separada de busca.

Qualidade técnica não garante indexação ou citações. Tratar `llms.txt`, protocolos de agentes e integrações extras como condicionais a objetivo/consumidor real.

## Saída

Objetivo e modo; entregáveis realmente presentes; decisões/fatos/hipóteses; verificações com ambiente; pendências, responsáveis e próxima ação. Não chamar plano de implementado nem build local de produção validada.

Handoff: `project, domain, mode, objective, existing_artifacts, routes, verified_facts, sources, approvals, checks, pending, next_action, owner`. Detalhes de entrega ficam na referência; caminhos seguem a organização do projeto, sem exigir uma nova árvore de pastas.
