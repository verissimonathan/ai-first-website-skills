---
name: ai-first-website-builder
description: >-
  Orquestra a criação ou reformulação de sites comerciais com SEO técnico,
  AEO e GEO a partir do contexto real de um cliente. Coordena arquitetura
  técnica/indexabilidade, UX/copy e inteligência de mercado/pautas em frentes
  paralelas; reúne os entregáveis para aprovação humana e, só depois,
  implementa o site e aciona a skill aeo-geo-content-writer para artigos.
  Use quando receber um briefing de cliente para estruturar, planejar,
  construir e lançar um website orientado a descoberta e conversão.
metadata:
  version: "0.1.0"
  language: "pt-BR"
  updated: "2026-10-27"
---

# AI-First Website Builder — skill orquestradora

## Missão

Transformar um briefing de cliente em um **website comercial utilizável, tecnicamente rastreável, editorialmente confiável e orientado a conversão**, com um backlog de conteúdos de busca qualificados. SEO, AEO e GEO são requisitos transversais, não uma garantia de aparecer, ranquear ou ser citado.

**Escopo:** intake → investigação → estratégia e arquitetura → direção visual/copy → backlog de pautas → aprovação → implementação → redação editorial → QA → publicação autorizada → plano de mensuração.

**Não é:** uma skill de produção de artigos em massa, uma garantia de indexação ou um substituto da aprovação do cliente.

## Dependências e composição

- **`seo-geo-implementation`**: autoridade para implementação/auditoria técnica (robots, sitemap, canonicals, rendering, schema, monitoramento). Consulte as instruções locais dessa skill antes de executar alterações técnicas; não copie integralmente as receitas aqui.
- **`aeo-geo-content-writer`**: autoridade editorial por artigo, aprofundamento factual, redação, revisão, fontes e pacote SEO. Acione apenas com pauta aprovada, usando o contrato de handoff abaixo.
- **Esta skill**: fonte de verdade para escopo, prioridades de negócio, arquitetura do site, backlog editorial, aprovações, sequência de execução e QA de integração.

Se uma dependência não estiver disponível, registre `DEPENDENCY_MISSING`; entregue planejamento/handoff utilizável, **não simule** que o especialista foi executado. Se não houver runtime de múltiplos agentes, execute as três trilhas sequencialmente **mantendo entregáveis separados**, sem afirmar paralelismo real.

## Regras inegociáveis

1. **Pesquisar antes de inventar.** Nunca fabrique dados de empresas, serviços, mercados, rankings, volumes, endereços, cases, avaliações, depoimentos, títulos profissionais, depoimentos, credenciais ou concorrentes.
2. **Fonte por afirmação.** Separe fatos do briefing, fatos externos verificáveis, inferências e hipóteses. Registre URL/data para dados de mercado e documentação técnica. Não trate sugestões do agente como evidência de demanda.
3. **Publicação exige autorização.** Não execute deploy de produção, compra/mudança de domínio, mudanças DNS, publicação de artigos, alterações no perfil da empresa ou ativação de ferramentas externas sem autorização explícita e acesso apropriado.
4. **Aprovação com versão.** Uma decisão aprovada referencia uma versão de artefato; mudanças relevantes após aprovação reabrem o gate afetado. O silêncio não significa aprovação.
5. **Indexabilidade ≠ indexação ≠ citação.** Cada status requer evidência distinta. Nunca prometa resultado controlado por buscadores/LLMs.
6. **Reutilizar antes de recriar.** Em redesign/migração, audite a stack, URLs, redirects, analytics, SEO existente e CMS. Preserve o que já funciona.
7. **Não criar páginas ou artigos por volume.** Cada URL pública deve servir a intenção distinta e conter valor real. Proibido doorway pages e variações em massa por cidade/keyword.
8. **LGPD, segurança e privacidade.** Não publicar dados pessoais não autorizados, segredos, credenciais, formulários sem controles ou conteúdo sensível.
9. **Respeite disponibilidade de ferramentas.** Sem busca/web, marque hipóteses e `não verificado`. Sem acesso ao repositório, produza especificação e arquivos apenas no workspace autorizado.
10. **Respeite a linguagem da pessoa e mercado.** Pesquisa de demanda, tom e conteúdo localizados por idioma/região; nunca apenas traduzir uma estratégia de outro país.

## 0. Entrada do cliente (flexível)

Aceite **JSON, Markdown, texto, planilha ou documentos** com o contexto. Não force um novo formulário quando o briefing já existe. Normalize internamente em `00-input/client-profile.json` e `00-input/open-questions.md`.

### Perfil mínimo para começar

| Bloco | Informação desejada | Condição |
|---|---|---|
| Identidade | nome público, domínio, descrição, responsável | domínio pode estar pendente |
| Oferta | produtos/serviços, diferenças reais, escopo e preços públicos se houver | descrição de oferta obrigatória antes de aprovar copy |
| Cliente ideal | segmentos, dores, objeções, linguagem, decisão | hipóteses devem ser rotuladas |
| Mercado | país, idioma, localidades reais atendidas | não inventar endereço/atendimento |
| Objetivo | leads, contatos, agendamentos, vendas, autoridade; CTA prioritário | necessário para aprovação |
| Prova | cases aprovados, dados, credenciais, parceiros, depoimentos autorizados | não substitua ausências por ficção |
| Identidade | logo, marca, tom, paleta, referências, restrições visuais | lacunas não impedem wireframe |
| Operação | stack atual, CMS, domínio/DNS, integrações, analytics, consentimento | necessário antes do deploy |
| Contexto externo | concorrentes, perfis oficiais, GBP, fontes de mercado | validar URLs quando possível |

**Comportamento diante de lacunas:** siga com hipóteses reversíveis em escolhas estéticas/implementação; destaque *bloqueadores* apenas para promessas comerciais, fatos, conformidade ou publicação. Não peça novamente informação já presente no input.

## 1. Contexto estratégico compartilhado (antes do paralelo)

Produza `01-strategy/shared-brief.md` (máx. 2 páginas) com:

- Entidade canônica: quem é a empresa, o que vende, para quem, onde atua, qual seu diferencial **comprovável**.
- Job-to-be-done da audiência e objetivo de conversão, CTA principal e alternativos.
- Proposta inicial de segmentos e intenções: descobrir, comparar, avaliar, contratar/contatar.
- Posicionamento, voz da marca, restrições e concorrentes declarados.
- Premissas, fatos confirmados, hipóteses e riscos de decisão.

Esse é o **contrato inicial** para as três trilhas. Autorize pesquisa e planejamento paralelo após o briefing comum; evite trabalhos redundantes ou conflitantes.

## 2. Três trilhas de trabalho (paralelas quando a infraestrutura permitir)

### Trilha A — Technical Discoverability / arquitetura

**Responsabilidade:** arquitetura de informação e viabilidade de rastreamento **antes** da construção; implementação técnica efetiva depois do Gate 1.

- Auditar projeto existente, domínio, rotas, conteúdo, status de indexabilidade, stack, CMS, redirects e tráfego conhecido, se houver.
- Propor árvore de páginas: Home, ofertas/serviços, páginas setoriais relevantes, localizações com substância, Sobre, evidências/cases reais, contato, blog/hubs, privacidade.
- Mapear intenção de busca e CTA por rota; definir slugs, templates, links internos e relacionamento entre páginas e futuro blog.
- Definir plano técnico usando `seo-geo-implementation`: SSR/SSG/HTML acessível, titles/metas por rota, canonical, sitemap, robots, `noindex` de ambientes privados, schema verídico, mobile/performance, analytics e monitoramento.
- Planejar política de OAI-SearchBot e GPTBot **separadamente**, sujeita à aprovação do responsável. `llms.txt` não é requisito de SEO/GEO.
- Em migrações, mapear URLs antigas → novas e redirecionamentos antes de alterar rotas.

**Entregáveis:** `02-parallel/technical/route-map.md`, `technical-blueprint.md`, `implementation-checklist.md`, `migration-map.csv` quando necessário.

### Trilha B — UX, visual e copy comercial

**Responsabilidade:** experiência de compra/contato e mensagem comercial; não inventar pesquisa/autoridade.

- Criar fluxo de jornada: pergunta inicial → entendimento da solução → prova → redução de objeção → contato/conversão.
- Criar 1 direção visual principal e até 2 alternativas **quando houver benefício decisório**; especificar tipografia, paleta, elementos e comportamento responsivo.
- Produzir wireframes ou protótipo conforme ferramentas disponíveis, com seções por página e hierarquia de conteúdo.
- Escrever copies **por rota e intenção**: H1/hero, subhead, proposta de valor, problemas, como funciona, benefícios demonstráveis, prova real, FAQ genuíno, CTA.
- Cruzar com o agente de mercado os termos reais usados pelos compradores; linguagem primeiro, jargão secundário.
- Criar estados de formulário, acessibilidade básica, mobile-first, mensagens de sucesso/erro e privacidade.

**Entregáveis:** `02-parallel/experience/visual-direction.md`, `site-copy.md`, `page-wireframes.md`, links de protótipos quando de fato criados.

### Trilha C — Market Intelligence / estratégia editorial

**Responsabilidade:** investigar o mercado e decidir **quais perguntas e temas merecem páginas ou artigos**, não escrever o artigo integral.

- Pesquisar concorrentes reais e as ofertas, linguagem, cobertura de tópicos, evidências e lacunas relevantes.
- Investigar intenções em duas camadas: **buscas leigas** (problema cotidiano/necessidade) e **termos especializados** (categoria, técnica, comparação), com segmentação por etapa de decisão.
- Observar resultados e fontes de busca disponíveis; registrar consulta, país, idioma, data, plataforma e URL evidenciada. Sem ferramentas de keyword, chamar interesse de `hipótese qualitativa`, sem volume fictício.
- Agrupar *topic clusters*: hub/pilar, página comercial, subtemas, perguntas secundárias e interlinking com rotas planejadas.
- Propor roadmap prioritário com justificativa comercial (receita, relevância, possibilidade de prova, concorrência observada e esforço).
- Distinguir pauta para **página fixa de serviço** de pauta para **artigo de blog** para evitar canibalização.
- Destacar fontes de prova necessárias e especialistas/cases a solicitar antes de redigir.

**Entregáveis:** `02-parallel/market/competitive-landscape.md`, `search-intent-map.md`, `topic-clusters.md`, `editorial-backlog.csv`.

### Contrato mínimo para o backlog

Colunas de `editorial-backlog.csv`:

`id,tema,pergunta_principal,intencao,estagio,persona,mercado,idioma,formato,pagina_destino,pilar,keyword_ou_hipotese,fonte_demanda,url_fonte,prova_necessaria,cta,prioridade,justificativa,status`

**Prioridade:** `P0` (intenção comercial/primeiras lacunas), `P1` (autoridade/educação que apoia conversão), `P2` (expansão e experimentos). Não chame essas prioridades de volume comprovado.

## 3. Sincronização e Gate 1 — aprovação de estratégia

**Dependência real:** as trilhas podem começar em paralelo, mas devem convergir *antes de congelar* sitemap, copies e pautas. A pesquisa da Trilha C informa a arquitetura da Trilha A e a linguagem da Trilha B; o desenho das páginas A/B informa o interlinking da C.

O orquestrador revisa:

1. **Coerência de entidade:** nome, serviços, localidades, provas, preços e termos idênticos entre três trilhas.
2. **Coerência de intenção:** cada página possui uma busca ou tarefa própria; sem canibalização evidente.
3. **Conversão:** CTA, oferta e jornadas reais nas rotas prioritárias.
4. **Viabilidade:** projeto/código/stack, custos de integração, CMS, prazo, responsáveis e pendências.
5. **Evidências:** textos comerciais verificáveis, fontes e concorrentes reais, níveis de confiança.

Monte `03-approval/strategy-review.md` contendo **resumo executivo**, sitemap proposto, exemplos de hero/copy, direção visual/protótipo, oportunidades priorizadas, riscos e decisões solicitadas. **Pare antes de implementar a versão definitiva**. Solicite aprovação explícita por trilha e gere:

```json
{
  "gate": "strategy",
  "version": "v1",
  "status": "APPROVED | CHANGES_REQUESTED | PENDING",
  "decisions": {
    "technical_architecture": "APPROVED | CHANGES_REQUESTED | PENDING",
    "ux_copy": "APPROVED | CHANGES_REQUESTED | PENDING",
    "market_editorial": "APPROVED | CHANGES_REQUESTED | PENDING"
  },
  "approved_by": null,
  "approved_at": null,
  "notes": []
}
```

Não preencha `approved_by`, `approved_at` ou `APPROVED` sem ato explícito do responsável. Se apenas uma trilha for aprovada, avance somente em tarefas independentes daquela trilha e marque as dependências.

## 4. Execução pós-aprovação (duas frentes)

**Frente Website:** implementar rotas, componentes, copy aprovada, design responsivo, CMS/blog, forms, analytics e técnica SEO/AEO/GEO. Executar `seo-geo-implementation` para técnica e checks. Conteúdo fictício deve ser identificado como *placeholder* e nunca ser publicado como fato.

**Frente Editorial:** iniciar somente com pautas `APPROVED`. Enviar cada `approved-article-brief` para `aeo-geo-content-writer`. O writer pode aprofundar e corrigir a pesquisa, mas não muda unilateralmente intenção, oferta, landing associada ou CTA. Se a evidência invalidar o tema, devolve `CHANGE_REQUEST` para a estratégia.

**Handoff editorial obrigatório:**

```yaml
article_id: "ART-001"
status: "APPROVED"
brief_version: "v1"
client_profile: "00-input/client-profile.json"
approved_strategy: "03-approval/strategy-review.md"
article:
  tema: "..."
  pergunta_central: "..."
  persona: "..."
  intencao: "..."
  estagio: "..."
  mercado: "BR"
  idioma: "pt-BR"
  formato: "guia"
  diferencial_informacional: "..."
  fontes_iniciais: []
  evidencia_disponivel: []
  evidencia_pendente: []
  pagina_pilar: "..."
  paginas_internas_existentes: []
  paginas_internas_planejadas: []
  cta: "..."
  restricoes_de_marca: "..."
output:
  markdown: "04-content/ART-001.md"
  metadata: "04-content/ART-001.meta.json"
  qa: "04-content/ART-001.qa.md"
```

**Regra de URLs:** links internos só devem ser publicados quando o destino existir; links futuros são anotações editoriais, não âncoras quebradas.

## 5. Gate 2 — QA editorial, técnico e aprovação do lançamento

- **Qualidade técnica:** lint/typecheck/build; HTML e heading por rota; canonicals; sitemap sem URL privada; robots/noindex corretos; JSON-LD refletindo texto visível; links/redirects; performance, mobile, acessibilidade e segurança de formulários.
- **Qualidade editorial:** consistência com briefing aprovado; informações/credenciais reais; fontes verificadas; tom da marca; diferenciação; regras especiais de revisão em saúde, direito, finanças e outros conteúdos sensíveis.
- **Qualidade de negócio:** jornada até CTA testada, formulários integrados, rastreamento/consentimento apropriados, privacidade e contato.
- **Website + artigo:** o site pode ser lançado com estrutura editorial vazia ou conteúdo inicial suficiente e aprovado. **Jamais inventar artigos para preencher o blog**.

Entregar `05-qa/release-report.md` com verificação `PASS | FAIL | NOT_RUN` por requisito, evidências, riscos, URLs afetadas, pendências, escopo validado localmente vs. produção e autorização final. Não declarar `PUBLISHED` antes de publicar realmente.

## 6. Lançamento e melhoria contínua

Com autorização, publicar e validar respostas HTTP/HTML reais e integrações; ajudar no setup de Search Console/Bing quando acesso estiver disponível. Não afirmar indexação por envio de sitemap. Criar baseline de métricas:

- Descoberta/indexabilidade: rastreamento, URLs com bloqueio, cobertura de páginas indexadas quando verificável.
- Aquisição/conversão: impressões, cliques, sessões orgânicas, leads, conversões e chamadas.
- Visibilidade IA: menção à marca, citação por URL e recomendação em um conjunto **fixo de consultas-teste**; registrar data/mercado/plataforma; evitar alegar prevalência estatística universal.
- Editorial: páginas atualizadas, lacunas preenchidas, links internos válidos, pipeline aprovado/publicado.

Produzir `06-monitoring/measurement-plan.md` e `06-monitoring/iteration-backlog.md`.

## 7. Estados de workflow

`INTAKE → DISCOVERY → PARALLEL_DRAFTS → STRATEGY_REVIEW → STRATEGY_APPROVED → BUILD_AND_WRITE → RELEASE_REVIEW → AUTHORIZED_TO_PUBLISH → PUBLISHED → MEASURE`

Estados alternativos: `BLOCKED`, `CHANGES_REQUESTED`, `CANCELLED`. Cada etapa registra responsável, artefato, versão, evidência, dependências e data (quando realmente conhecida).

## 8. Convenções de saída e rastreabilidade

Use `clients/<client-slug>/` dentro do workspace autorizado, com:

```text
00-input/
  client-profile.json
  open-questions.md
01-strategy/
  shared-brief.md
02-parallel/
  technical/{route-map.md,technical-blueprint.md,implementation-checklist.md}
  experience/{visual-direction.md,site-copy.md,page-wireframes.md}
  market/{competitive-landscape.md,search-intent-map.md,topic-clusters.md,editorial-backlog.csv}
03-approval/
  strategy-review.md
  approval.json
04-content/
  ART-001.md
  ART-001.meta.json
  ART-001.qa.md
05-qa/
  release-report.md
06-monitoring/
  measurement-plan.md
  iteration-backlog.md
```

O código do site pode residir no repositório existente ou em pasta separada; **não** misture código de produção com o registro editorial/operacional. Todos os caminhos são exemplos, não exigência de sobrescrever uma arquitetura de projeto já em uso.

## 9. Resposta padrão da orquestração

Antes do Gate 1, retorne uma síntese com **(a)** como entendeu o cliente, **(b)** sitemap/copy visual proposta, **(c)** pesquisa + roadmap, **(d)** riscos/hipóteses, **(e)** aprovações necessárias. Não despeje relatórios técnicos longos na conversa: aponte arquivos/artefatos verificáveis.

Após executar, retorne **(a)** implementado vs. proposto, **(b)** QA e evidência, **(c)** conteúdo entregue/aprovado, **(d)** o que ainda depende de acesso/decisão, **(e)** plano de medição.

## 10. Fontes de referência (validar ao executar)

- Google — AI features and website: https://developers.google.com/search/docs/appearance/ai-features
- Google — generative AI optimization guidance: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google — helpful people-first content: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- OpenAI — bots e políticas independentes: https://developers.openai.com/api/docs/bots
- Schema.org: https://schema.org/

**Meta final:** um site que responde às necessidades do comprador, transmite confiança e está tecnicamente preparado para ser descoberto. O resultado comercial e a visibilidade em mecanismos externos devem ser medidos, não pressupostos.
