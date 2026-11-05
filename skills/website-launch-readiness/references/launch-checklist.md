# Checklist de lançamento — 40 verificações

Revisado em 2026-11-05. Prioridades são defaults operacionais, ajustados ao escopo e ao negócio; não são pesos de ranking.

- P0: bloqueador de acesso/indexabilidade ou exposição indevida.
- P1: base recomendada de lançamento; concluir ou registrar exceção com efeito e responsável.
- P2: melhoria contínua ou integração opcional.

Estados: PASSOU, FALHOU, NÃO_VERIFICADO e NÃO_SE_APLICA. Primeiro selecionar plataformas/objetivos; controles e integrações fora desse escopo não são requisitos universais. Indisponibilidade de um controle em determinada conta não prova configuração incorreta: verificar documentação/capacidade e registrar o limite. Agrupar um mesmo defeito em um achado ligado a vários IDs (por exemplo, canonical em 09/18), usando uma prioridade justificada pelo impacto, sem contar duas correções. Para cada linha, registrar evidência, URL/arquivo, versão, ambiente, data, origem da evidência, ação e responsável. Cada projeto começa com itens não verificados. Não reutilizar resultados de um cliente em outro.

A autorização para acesso por busca não altera automaticamente política de treinamento. Referências voláteis devem ser revalidadas durante a execução. Fontes citadas fundamentam os itens; os critérios/agrupamento são um método operacional do pack.

## 1. Definir negócio, páginas e intenção

| ID | Prioridade | Ação | Critério de verificação |
| --- | --- | --- | --- |
| 01 | P1 | Definir nome público, domínio preferido, oferta, público, idioma e área atendida. | Ficha factual aprovada; informações consistentes nas páginas e perfis. |
| 02 | P1 | Inventariar URLs existentes e planejadas, separando públicas, privadas e ambientes de teste. | Mapa de rotas com decisão de indexação por tipo de página. |
| 03 | P1 | Mapear buscas e perguntas reais de descoberta, comparação e contratação. | Cada intenção tem fonte: Search Console, pesquisa, atendimento ou hipótese explicitamente identificada. |
| 04 | P1 | Associar cada página a uma intenção principal e a uma ação útil. | Arquitetura sem URLs quase idênticas criadas apenas para variantes de palavras ou cidades. |
| 05 | P1 | Reunir fatos e provas da empresa antes de escrever. | Serviços, credenciais, equipe, diferenciais, preços públicos e depoimentos têm comprovação; lacunas são registradas. |

Base: [Google SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) e [conteúdo útil](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

## 2. Garantir acesso e indexabilidade

| ID | Prioridade | Ação | Critério de verificação |
| --- | --- | --- | --- |
| 06 | P0 | Publicar no domínio correto, com HTTPS e respostas HTTP adequadas. | URLs públicas respondem corretamente; inexistentes retornam 404/410; não há loops ou soft 404. |
| 07 | P0 | Conferir robots.txt, meta robots, X-Robots-Tag e controles de trechos. | Páginas prioritárias sem bloqueio ou noindex acidental; restrições como nosnippet são avaliadas conforme objetivo e documentação. |
| 08 | P0 | Conferir conteúdo principal e links no HTML entregue e no resultado renderizado. | Texto e destinos importantes são recuperáveis; se só existem após JS, registrar quais crawlers foram efetivamente validados. Preferir SSR/SSG quando fizer sentido. |
| 09 | P0 | Controlar duplicatas e preservar URLs antigas. | HTTPS, host preferido, parâmetros e canonicals consistentes; migrações têm redirects relevantes, sem enviar toda URL antiga à home. |
| 10 | P0 | Proteger áreas privadas e testar acesso sem obstáculos às páginas públicas. | Autenticação real em áreas restritas; staging protegido; nenhuma exigência acidental de login, CAPTCHA ou clique para ler conteúdo público essencial. |

Base: [JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) e [requisitos nas experiências com IA](https://developers.google.com/search/docs/appearance/ai-features). Robots.txt não é controle de acesso e Disallow não equivale a noindex.

## 3. Conferir políticas de busca com IA

| ID | Prioridade | Ação | Critério de verificação |
| --- | --- | --- | --- |
| 11 | P0 condicional | Garantir acesso intencional a Googlebot e Bingbot nas páginas públicas. | Robots, respostas do servidor e regras da infraestrutura compatíveis; identidade de bots verificada com métodos oficiais quando houver logs. |
| 12 | P0 | Permitir OAI-SearchBot se o objetivo for descoberta pelo ChatGPT Search. | Robots não bloqueia URLs pretendidas; CDN/WAF não impede os acessos legítimos. |
| 13 | P1 | Permitir PerplexityBot se essa plataforma fizer parte da estratégia. | Regras e IPs publicados pelo provedor conferidos; não liberar o firewall apenas por um User-Agent falsificável. |
| 14 | P1 | Separar acesso para busca, treinamento e ações iniciadas por usuários. | Decisão documentada por provedor. GPTBot não precisa ser liberado para liberar OAI-SearchBot; preservar preferências de treinamento existentes. |
| 15 | P0 condicional | Conferir a inclusão nas experiências generativas do Google no Search Console. | Em Configurações → Search generative AI, conferir inclusão e herança da propriedade. Não presumir estado a partir de robots.txt. |

Base: [OpenAI Crawlers](https://developers.openai.com/api/docs/bots), [Perplexity Crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) e [controle do Google](https://support.google.com/webmasters/answer/16908024).

Simular User-Agent com curl testa uma resposta específica; não comprova que o crawler real acessou o site nem que o site foi incluído em respostas. A verificação de WAF considera regras e logs, sem desativar proteção global.

## 4. Organizar e tornar utilizável cada página

| ID | Prioridade | Ação | Critério de verificação |
| --- | --- | --- | --- |
| 16 | P1 | Definir title e meta description específicos e fiéis ao conteúdo. | Rotas prioritárias sem título genérico ou duplicação indevida; não tratar contagem rígida de caracteres como requisito de indexação. |
| 17 | P1 | Usar título principal claro, seções descritivas e conteúdo textual legível. | Hierarquia ajuda a leitura; informação essencial não existe apenas em imagens, vídeos ou canvas. |
| 18 | P1 | Configurar canonical por rota e versões de idioma quando houver. | Canonical absoluto e coerente; hreflang apenas para versões equivalentes existentes, com reciprocidade. |
| 19 | P1 | Criar links internos, navegação e controles acessíveis. | Páginas importantes sem orfandade; links com href; botões e campos com nomes/rótulos; fluxo principal funciona por teclado e em celular. |
| 20 | P1 | Otimizar experiência móvel, imagens e desempenho. | Conferir LCP, INP e CLS quando houver dados reais, além de teste de laboratório; otimizar imagens, fontes, scripts e estabilidade visual. |

Base: [guia SEO](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [Core Web Vitals](https://support.google.com/webmasters/answer/9205520) e [sites utilizáveis por agentes](https://web.dev/articles/ai-agent-site-ux).

Metas de boa experiência: LCP ≤ 2,5 s; INP ≤ 200 ms; CLS ≤ 0,1, no percentil 75 dos dados de campo. Falta de dados em site novo não significa reprovação. Nota de Lighthouse não substitui experiência real nem mede posição nas buscas.

## 5. Explicitar identidade, confiança e dados estruturados

| ID | Prioridade | Ação | Critério de verificação |
| --- | --- | --- | --- |
| 21 | P1 | Publicar identidade e contatos verificáveis. | Sobre, contato e informações institucionais pertinentes; dados públicos consistentes e sem exposição de informações privadas. |
| 22 | P1 | Identificar autores, responsáveis e revisores quando relevante. | Perfil e qualificação comprováveis; atenção adicional em conteúdo que possa afetar decisões financeiras, saúde e outros temas sensíveis. |
| 23 | P1 | Marcar entidades e páginas com Schema.org apropriado quando houver benefício. | Organization, subtipo de LocalBusiness, Service, Article, BreadcrumbList, Product etc. conforme conteúdo real; IDs estáveis e sameAs legítimos. Não é obrigação instalar todos. |
| 24 | P1 | Validar dados estruturados e correspondência com a página. | JSON-LD válido e sem conflito; Schema Validator para vocabulário e Rich Results Test para recursos suportados pelo Google. Sem reviews, preços ou credenciais inventados. |
| 25 | P1 | Dar rastreabilidade a alegações e atualizações. | Fontes próximas, datas reais e condições explícitas; informações desatualizadas corrigidas; não atualizar datas para simular novidade. |

Base: [políticas de dados estruturados](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [Schema Validator](https://validator.schema.org/), [Rich Results Test](https://search.google.com/test/rich-results) e [conteúdo confiável](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

Schema válido não comprova rich result, ranking ou citação. Não existe marcação Schema.org universal exigida para GEO.

## 6. Responder bem às perguntas dos compradores

| ID | Prioridade | Ação | Critério de verificação |
| --- | --- | --- | --- |
| 26 | P1 | Responder à intenção principal de forma clara e direta. | Leitor entende a resposta sem atravessar introdução vazia; explicação suficiente vem em seguida. Esta é uma recomendação editorial, não um formato exigido por IA. |
| 27 | P1 | Explicar critérios de escolha, processo, limites e condições. | Página ajuda a decidir: o que inclui/exclui, requisitos, para quem serve e diferenças reais; tabelas e passos só quando úteis. |
| 28 | P1 | Cobrir dúvidas genuínas ao longo da página ou em FAQ útil. | Perguntas provenientes de atendimento/pesquisa ou marcadas como hipóteses; respostas específicas, sem obrigação de criar seção FAQ em toda URL. |
| 29 | P1 | Acrescentar experiência e informação original demonstrável. | Exemplos, metodologia, casos autorizados, análises ou ferramentas que acrescentem valor; nenhuma estatística ou experiência simulada. |
| 30 | P2 | Expandir cobertura temática e links internos conforme lacunas reais. | Cada novo artigo ou página tem contribuição própria e destino comercial coerente; não gerar centenas de variações por cidade ou prompt. |

Base: [conteúdo útil](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) e [orientação para IA generativa](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

Referência revisada em 2026-11-05: o Google descontinuou a exibição do FAQ rich result a partir de 2026-05-07. FAQ como conteúdo continua podendo ser útil; FAQPage não deve ser vendido como atalho para destaque. Fonte: [changelog oficial](https://developers.google.com/search/updates).

## 7. Conectar descoberta e medição

| ID | Prioridade | Ação | Critério de verificação |
| --- | --- | --- | --- |
| 31 | P1 | Gerar e manter sitemap.xml correto. | Apenas URLs canônicas, públicas e elegíveis, sem noindex/redirect/404; lastmod baseado em alteração real. |
| 32 | P1 | Verificar propriedade no Search Console, enviar sitemap e inspecionar URLs prioritárias. | Evidência da submissão, leitura do sitemap e resultados de inspeção; separar URL elegível, solicitação recebida e indexação confirmada. |
| 33 | P1 condicional | Configurar Bing Webmaster Tools e conferir sitemap/indexação. | Propriedade correta, acesso validado e inspeções disponíveis; Bing não é cadastro universal em todas as IAs. |
| 34 | P2 | Adotar IndexNow onde houver compatibilidade e benefício. | Chave validada, notificação de URLs criadas/alteradas/removidas; resposta 200 confirma recebimento, não indexação. |
| 35 | P1 | Medir aquisição e conversão com analytics e eventos apropriados. | Origem/landing page preservadas quando disponíveis; distinguir clique no WhatsApp, formulário enviado e lead qualificado; testar eventos e fluxo real. |

Base: [sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [IndexNow](https://www.indexnow.org/documentation). Analytics e eventos de negócio são recomendação operacional; não requisito de ranking. A configuração de consentimento/privacidade deve seguir a política aplicável ao projeto.

## 8. Construir presença e revisar resultados

| ID | Prioridade | Ação | Critério de verificação |
| --- | --- | --- | --- |
| 36 | P1 condicional | Atualizar perfis oficiais e Google Business Profile, quando elegível. | Nome, categoria, telefone, horários, localização/área de atendimento corretos; não criar endereço ou presença física fictícia. Para ecommerce, avaliar Merchant Center separadamente. |
| 37 | P2 | Buscar reputação e referências externas legítimas. | Parcerias, avaliações autênticas, associações e conteúdos referenciados; sem compra de spam, reviews falsos ou promessa de citação por IA. |
| 38 | P1 | Acompanhar relatórios próprios de busca e IA disponíveis. | Search Console: indexação, consultas, cliques e relatório generativo quando disponível; Bing: AI Performance nas superfícies cobertas. Ausência de dados não vira zero universal. |
| 39 | P2 | Manter amostra fixa de perguntas para observação em assistentes. | Ex.: 20 perguntas por mercado, registrando prompt, data, plataforma, modo de busca, região, URL citada e menção de marca; repetir e reconhecer variação. Número 20 é sugestão operacional. |
| 40 | P1 | Instituir rotina de manutenção baseada em evidência. | Comparar visibilidade, tráfego e leads; corrigir páginas, revisar informações e verificar regressões após deploy. Sugestão: semanal no lançamento, mensal depois. |

Base: [negócio local no Google](https://support.google.com/business/answer/7091?hl=pt-BR), [relatório generativo do Google](https://support.google.com/webmasters/answer/16984139) e [AI Performance no Bing](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/).

O relatório generativo documentado pelo Google mede impressões em superfícies especificadas; o Bing oferece métricas de citações em experiências cobertas. Não misturar essas métricas, não presumir que os relatórios estão disponíveis pela API conectada e não extrapolar para todos os assistentes. Referrers identificáveis medem parte do tráfego: acessos sem referrer e respostas sem clique ficam de fora.

