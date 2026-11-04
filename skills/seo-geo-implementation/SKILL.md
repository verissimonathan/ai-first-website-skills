---
name: seo-geo-implementation
description: >-
  Audita, implementa e valida SEO técnico, rastreabilidade, indexabilidade,
  dados estruturados Schema.org e boas práticas de descoberta por mecanismos
  de busca e assistentes de IA (GEO/AEO) em websites. Use ao construir,
  refatorar ou auditar sites, landing pages, blogs e páginas de serviços;
  configurar robots.txt, sitemap.xml, metadados, canonicals, JSON-LD,
  renderização e observabilidade de tráfego orgânico/IA.
---

# Skill — SEO técnico + GEO/AEO para websites

**Versão:** 1.0
**Idioma de execução e relatórios:** português do Brasil, a menos que o projeto determine outro.
**Objetivo:** aumentar a **elegibilidade técnica para rastreamento e indexação**, a compreensão do conteúdo e a capacidade de sistemas de busca e assistentes de IA encontrarem fontes relevantes e confiáveis.

> **Regra fundamental:** NÃO prometa indexação, ranqueamento, exibição em AI Overviews, menção ou citação por modelos de IA. Implementação correta melhora a elegibilidade e a qualidade da informação disponível; a seleção final pertence aos buscadores e sistemas de IA.

## 1. Quando acionar

Use esta skill quando o pedido envolver ao menos um destes objetivos:

- Criar ou refatorar um site para melhorar sua descoberta em Google, Bing, ChatGPT Search ou outros mecanismos.
- Implementar ou auditar SEO on-page e técnico, sitemap, robots, canonicals, metatags e Schema.org.
- Transformar landing pages genéricas em páginas que respondem a necessidades comerciais específicas, com evidências verificáveis.
- Avaliar renderização de conteúdo para crawlers em Next.js, React, Astro, WordPress ou outra stack.
- Configurar um plano de validação ou monitoramento de indexabilidade, tráfego de buscas e referências oriundas de assistentes de IA.

**Não use para:** gerar backlinks falsos, avaliações inventadas, páginas doorway em massa, cloaking, manipular robôs com instruções embutidas em conteúdo ou inventar métricas/cases.

## 2. Contrato de execução

1. **Inspecione antes de editar.** Descubra a stack, as rotas públicas, as regras existentes, o deploy e as necessidades do negócio.
2. **Preserve comportamentos existentes.** Não sobrescreva configurações SEO válidas, políticas de bots, redirecionamentos, integrações de analytics, LGPD ou canonicalização sem analisar os efeitos.
3. **Diferencie:**
   - **Implementado:** existe no código.
   - **Validado localmente:** passou nos testes ou foi inspecionado no build/HTML.
   - **Validado em produção:** URL pública e resposta HTTP foram examinadas.
   - **Indexado:** confirmação efetiva em ferramenta de webmaster/plataforma autorizada.
   - **Citado:** evidência observada em uma resposta real ou relatório de provedor compatível.
4. **Não invente dados.** Informações de empresa, pessoa, localização, preço, avaliações, datas e resultados precisam de fonte real no projeto ou fornecida pelo responsável.
5. **Não altere preferências de treinamento de IA silenciosamente.** A política de `GPTBot` é independente da política de `OAI-SearchBot`; mantenha a decisão atual ou solicite autorização para mudá-la.
6. **Proteja páginas privadas.** Jamais torne público um ambiente de staging, um painel administrativo, informações pessoais ou rotas autenticadas somente para melhorar descoberta.
7. **Prefira solução nativa à stack.** Use metadados, rotas e integração de sitemap oferecidos pelo framework/CMS antes de adicionar dependências.
8. **Atualize a implementação existente, não duplique.** Metadados, scripts JSON-LD, canonicals e sitemaps duplicados criam inconsistência.
9. **Peça apenas a informação indispensável.** Se o repositório permitir prosseguir, use o que está documentado e registre lacunas no relatório final.

## 3. Entrada e descoberta

Colete ou deduza do código:

| Informação | Como identificar |
| --- | --- |
| Domínio canônico e ambiente | Configuração do projeto, domínio real de produção, variáveis de ambiente |
| Stack e versão | `package.json`, arquivos de configuração, tema/plugins ou estrutura de pastas |
| Tipo de negócio | Conteúdo existente e briefing validado |
| Entidade principal | Organização, pessoa, negócio local, serviço, software, produto etc. |
| Público, nicho e região | Conteúdo existente e informações confirmadas |
| Rotas indexáveis | Sitemap, router, CMS, geradores de conteúdo |
| Rotas restritas | Área autenticada, checkout, painéis internos, staging, buscas internas |
| Política de robôs | `robots.txt`, firewall/CDN/WAF, bloqueios e cabeçalhos |
| Ferramentas conectadas | Search Console, Bing Webmaster Tools, analytics e gerenciador de tags |

Se o pedido for **auditoria**, priorize diagnóstico e plano de correção. Se for **implementação**, aplique alterações seguras, teste e descreva exatamente o que foi realizado.

## 4. Auditoria obrigatória — ordem de prioridade

### P0 — bloqueadores de rastreamento, segurança e indexação

Verifique:

- URL pública retorna status HTTP apropriado (`200`, redirecionamento permanente relevante, `404`, `410` etc.); evite páginas inexistentes com `200` (*soft 404*).
- Não há bloqueio acidental por autenticação, CAPTCHA, WAF/CDN, regras de bot ou ambiente temporário.
- `robots.txt` está acessível na raiz do host e suas regras correspondem à intenção da empresa.
- Páginas públicas relevantes não carregam `noindex` em `<meta name="robots">` nem em `X-Robots-Tag`.
- **Atenção:** `Disallow` em `robots.txt` **não equivale** a `noindex`. Uma página bloqueada por robots pode não permitir a leitura da diretiva `noindex`.
- O conteúdo central e os links para páginas importantes aparecem no HTML inicial quando viável (SSR/SSG/pré-renderização) ou estão efetivamente acessíveis aos crawlers.
- Não há redirecionamentos em loop, canonical para ambiente incorreto ou URLs de staging no sitemap.
- Rotas privadas não são expostas apenas para satisfazer bots.

**Critério P0:** nenhum bloqueador crítico não intencional para as páginas que deveriam ser públicas, e nenhuma exposição de dados privados.

### P1 — estrutura técnica

- `title` único, específico e coerente com a intenção de cada página.
- `meta description` útil e exclusiva nas páginas relevantes (não é garantia de snippet exibido).
- Uma hierarquia clara de headings; `h1` principal descritivo, `h2`/`h3` organizando o tema sem usar headings apenas por estética.
- URL estável, legível, preferencialmente curta, com HTTPS.
- Canonical absoluto, consistente e correspondente à URL preferida; trate paginação, filtros, parâmetros, subdomínios e versões www/não-www conforme arquitetura real.
- Links internos rastreáveis por âncoras HTML, textos descritivos e ausência de páginas essenciais órfãs.
- `sitemap.xml` composto por URLs canônicas, públicas e elegíveis à indexação. Exclua redirects, `noindex`, URLs privadas e páginas `404`.
- `lastmod` apenas quando refletir mudança real e relevante na página; não atualizar artificialmente em cada build.
- Se multilíngue, implementar `hreflang`/alternates recíprocos, apontando para versões equivalentes e canônicas.
- Identidade consistente: nome, URL, contatos comerciais válidos e páginas institucionais quando pertinentes.
- Imagens significativas com `alt` contextual, dimensões adequadas e boa performance; não encher `alt` de palavras-chave.
- Open Graph/Twitter Cards quando pertinente ao compartilhamento — úteis, mas não substituem SEO/indexação.
- Responsividade e Core Web Vitals: analisar LCP, INP, CLS e experiência real, com métricas observadas quando disponíveis.

### P2 — conteúdo, estrutura semântica e descoberta por IA

- O início da página deve esclarecer **o que é, para quem é, qual problema resolve e evidências**.
- Páginas de solução organizadas por necessidade real, setor, região ou caso de uso **somente quando houver conteúdo distinto e útil**.
- Respostas diretas a perguntas genuínas dos compradores, usando linguagem natural; manter contexto e profundidade quando necessários.
- Cases com método, período, escopo, limites e resultados **somente se comprovados**.
- Informações identificáveis sobre autor/responsável, referências, política editorial e datas reais quando aplicáveis.
- Comparações claras e honestas; evitar alegações sem fundamento, inclusive "o melhor" sem base.
- Links de navegação para páginas de serviço, contato, metodologia e evidências.
- Dados estruturados com correspondência com o conteúdo **visível**, sem marcação enganosa.
- Não gerar dezenas/centenas de URLs quase idênticas apenas para capturar prompts.

## 5. Configuração de crawlers e políticas de IA

**Bots OpenAI:**

- `OAI-SearchBot`: rastreador de pesquisa usado em recursos de busca do ChatGPT. Permitir seu acesso às páginas públicas relevantes e verificar se o WAF não bloqueia os IPs publicados pode ajudar na elegibilidade para aparecer nos resultados.
- `GPTBot`: controle separado sobre conteúdo que pode ser usado para treinamento. **Não é necessário liberá-lo para permitir `OAI-SearchBot`.** Respeite a preferência do responsável.
- `ChatGPT-User`: acesso associado a certas ações iniciadas por usuários; não é o crawler de inclusão na pesquisa do ChatGPT.

Exemplo **opcional** de `robots.txt`, se a política aprovada permitir busca por IA e **optar por não permitir treinamento**:

```txt
User-agent: *
Allow: /
Disallow: /area-interna/

User-agent: OAI-SearchBot
Allow: /
Disallow: /area-interna/

User-agent: GPTBot
Disallow: /

Sitemap: https://www.exemplo.com.br/sitemap.xml
```

**Antes de copiar:** substitua domínio e rotas; confira regras específicas dos bots já existentes e as proteções reais das páginas privadas. **`robots.txt` não protege informações sensíveis**: use controle de acesso de verdade. Verifique `https://developers.openai.com/api/docs/bots` e os IPs oficiais antes de criar exceções no WAF.

Não adicione `llms.txt`, `ai.txt` ou qualquer outro arquivo experimental como se fosse requisito oficial de indexação ou citação. Só implemente formatos adicionais quando houver objetivo explícito, adoção/benefício verificável e aprovação.

## 6. Dados estruturados Schema.org

Use **JSON-LD** como preferência prática e escolha tipos adequados à entidade e ao conteúdo da página:

| Contexto | Tipos candidatos | Cuidados |
| --- | --- | --- |
| Institucional | `Organization` | Identidade e perfis oficiais reais |
| Perfil profissional | `Person` | Cargo, afiliações e URLs verificáveis |
| Empresa elegível com atendimento/local | `LocalBusiness` ou subtipo | Endereço, horário e cobertura verdadeiros |
| Página de serviço | `Service` | Descrever oferta real; não prometer rich result |
| Conteúdo editorial | `Article` / `BlogPosting` | Autor, publicação, atualização real |
| Produto | `Product` | Só dados de produto/preço/estoque confiáveis |
| Navegação | `BreadcrumbList` | Refletir trilha de navegação real |
| FAQ | `FAQPage` quando apropriado | **Não prometer rich results**; elegibilidade do Google é restrita para FAQ |

**Regras de implementação:**

1. Use `https://schema.org` e `@type` semanticamente correto.
2. Prefira um identificador estável `@id` para a entidade central (por exemplo, `https://exemplo.com/#organization`).
3. `sameAs` referencia apenas perfis controlados/oficiais relevantes.
4. Use `url`, `logo`, telefone, endereço e horário somente quando reais e adequados ao tipo.
5. Não crie reviews, estrelas, notas, preços, prêmios, credenciais ou selos inexistentes.
6. JSON-LD precisa refletir o texto acessível na própria página.
7. Evite injeção de código em JSON-LD gerado dinamicamente: escape caracteres como `<` ao serializar strings não confiáveis.
8. Valide sintaxe e vocabulário com Schema.org Validator; valide elegibilidade aos *recursos suportados* com Google Rich Results Test. Um resultado sem rich results não implica JSON-LD inválido.

Exemplo básico, **preencher com dados verdadeiros**:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": "https://www.exemplo.com.br/#organization",
  "name": "Empresa Exemplo",
  "url": "https://www.exemplo.com.br/",
  "description": "Descrição factual e específica do negócio.",
  "logo": "https://www.exemplo.com.br/logo.png",
  "sameAs": ["https://www.linkedin.com/company/exemplo/"]
}
</script>
```

## 7. Estratégia GEO/AEO baseada em conteúdo útil

**Trate GEO/AEO como complemento de SEO e qualidade editorial, não como técnica garantida de classificação.**

Para páginas de intenção comercial, confira se existe:

1. **Pergunta/intenção principal** compatível com a necessidade do usuário.
2. **Resposta inicial direta**, seguida de explicação e ressalvas importantes.
3. **Contexto específico**: setor, perfil do cliente, problemas, limites e escopo.
4. **Detalhes verificáveis**: processo, integrações, entregáveis, preços públicos quando existirem, exemplos e evidências.
5. **Estrutura navegável**: headings descritivos, listas/tabelas somente quando facilitarem a compreensão, links internos relevantes.
6. **Atualização responsável**: corrigir conteúdo desatualizado, sem forjar datas de atualização.
7. **Identidade editorial**: quem publicou, por que é confiável e como contatar/validar a informação.

Exemplo de transformação:

- **Fraco:** "Líderes em transformação digital com IA".
- **Melhor:** "Automação de confirmação de consultas para clínicas odontológicas: integração com agenda, redução de faltas e transferência para recepcionistas" — **desde que a empresa realmente ofereça essa solução**.

Nunca gere depoimentos falsos, estatísticas inventadas, conteúdo repetitivo ou afirmações sobre citações que não foram observadas. Não há obrigação de fragmentar cada texto em blocos artificiais para supostamente facilitar processamento por LLM.

## 8. Receitas por tecnologia

### 8.1 Next.js (App Router)

Antes de usar este exemplo, confirme versão, arquitetura, política de bots e estrutura existente. **Adapte arquivos já presentes em vez de criar duplicatas.**

**`app/layout.tsx`** — metadados de base:

```tsx
import type { Metadata } from 'next';

const siteUrl = 'https://www.exemplo.com.br';

export const metadata: Metadata = {
  metadataBase: new URL(siteUrl),
  title: {
    default: 'Empresa Exemplo — Especialidade real',
    template: '%s | Empresa Exemplo',
  },
  description: 'Descrição factual da proposta de valor da empresa.',
  // Configure o canonical individualmente em cada rota indexável.
  openGraph: {
    type: 'website',
    locale: 'pt_BR',
    siteName: 'Empresa Exemplo',
    url: siteUrl,
    title: 'Empresa Exemplo — Especialidade real',
    description: 'Descrição factual da proposta de valor da empresa.',
  },
};
```

**Canonical por rota:** defina `alternates: { canonical: '/' }` na home (`app/page.tsx`) e, em rotas internas, a URL correspondente (por exemplo, `alternates: { canonical: '/servicos/agendamento' }`). **Não fixe canonical da home no layout raiz**, pois isso pode causar canonicals errados em outras páginas. Revise herança e sobrescrita de metadados em layouts aninhados.

**`app/robots.ts`** — exemplo de política definida pelo responsável:

```ts
import type { MetadataRoute } from 'next';

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: '*',
        allow: '/',
        disallow: ['/area-interna/'],
      },
      {
        userAgent: 'OAI-SearchBot',
        allow: '/',
        disallow: ['/area-interna/'],
      },
      // Adicione regra para GPTBot apenas conforme política aprovada.
    ],
    sitemap: 'https://www.exemplo.com.br/sitemap.xml',
  };
}
```

**`app/sitemap.ts`** — liste somente URLs públicas e indexáveis:

```ts
import type { MetadataRoute } from 'next';

const base = 'https://www.exemplo.com.br';

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    { url: `${base}/` },
    { url: `${base}/servicos` },
    { url: `${base}/sobre` },
  ];
}
```

Para URLs vindas de CMS/DB, gere dinamicamente apenas páginas publicadas, canônicas, válidas e autorizadas para indexação. Preencha `lastModified` **somente** a partir de datas de alterações reais.

**JSON-LD no componente renderizado no servidor**:

```tsx
const entity = {
  '@context': 'https://schema.org',
  '@type': 'Organization',
  '@id': 'https://www.exemplo.com.br/#organization',
  name: 'Empresa Exemplo',
  url: 'https://www.exemplo.com.br/',
};

export function OrganizationJsonLd() {
  const safeJson = JSON.stringify(entity).replace(/</g, '\\u003c');
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: safeJson }}
    />
  );
}
```

Se conteúdo ou metadados mudarem por rota, implemente `generateMetadata` e JSON-LD específicos, sem criar IDs conflitantes para a mesma entidade. Certifique-se de que o conteúdo indexável está acessível no HTML entregue em produção.

### 8.2 Astro / sites estáticos

- Defina `title`, `description`, canonical absoluto e OG no layout ou componente SEO central.
- Gere um sitemap com integração nativa ou compatível e domínio de produção configurado.
- Renderize headings, links e conteúdo no HTML gerado; evite esconder texto crítico em scripts de cliente.
- Adicione JSON-LD com serialização segura e dados específicos da página.
- Faça deploy de `robots.txt` na raiz e teste as URLs reais.

### 8.3 React SPA / Vite puro

- Verifique **o HTML de resposta sem executar JS**. Se ele contém somente um shell vazio, trate como risco de descoberta para diferentes crawlers.
- Priorize SSG, SSR, pré-renderização das rotas públicas ou migração arquitetural justificada.
- Não trate metadados adicionados apenas após hidratação como equivalentes em todos os robôs.
- Revalide o HTML produzido pelo build final.

### 8.4 WordPress / CMS

- Revise definições nativas e plugins SEO já instalados antes de acrescentar outro.
- Garanta que o CMS permite indexação pública no ambiente de produção.
- Configure títulos, canonicals, sitemap, redirecionamentos e dados estruturados sem duplicar os de plugins.
- Confira temas que ocultam conteúdo/links, filtros que criam URLs inúteis e versões duplicadas de páginas.
- Não edite arquivos de core que serão sobrescritos em atualizações.

## 9. Regras específicas por cenário

**Negócio local:** informações verdadeiras e consistentes de nome/contato/localização, serviços, área atendida, páginas locais úteis e perfil empresarial elegível. Não inventar endereço físico para negócios 100% online nem criar landing pages duplicadas por cidade.

**Profissionais:** perfis de autor/serviço com biografia factual, credenciais verificadas, especialidade, publicações e contato profissional quando público. Não expor dados privados.

**E-commerce:** URLs de produtos canônicas, informações reais de disponibilidade/preço, variações e políticas de entrega, além de dados estruturados de produto quando elegíveis. Respeitar documentação específica do mecanismo e atualizações de estoque.

**Saúde, finanças, jurídico e outras áreas sensíveis:** elevar o padrão de evidência, qualificação do autor/revisor, atualização e fontes; não gerar alegações ou orientações profissionais sem base.

**Migrações/redesigns:** preservar ou mapear URLs antigas, definir 301/308 quando necessário, atualizar links/sitemaps/canonicals e acompanhar erros e tráfego após o lançamento. Não trocar slugs apenas por estética.

## 10. Validação — obrigatória após implementação

### 10.1 Verificações locais

- Executar os scripts de lint, typecheck, teste e build **existentes** no repositório. Não afirmar êxito se não rodaram.
- Verificar metadados únicos por rota importante (home, serviços, páginas dinâmicas, artigos).
- Conferir URLs canônicas absolutas e consistentes, sem staging.
- Validar estrutura, conteúdo e ausência de duplicação em JSON-LD.
- Conferir que as URLs do sitemap existem, são canônicas e não têm `noindex`.
- Verificar que assets e HTML principais são acessíveis e que o conteúdo crítico não depende exclusivamente de interação do usuário.

### 10.2 Verificações HTTP em staging autorizado ou produção

Exemplos de comandos; substitua pelo domínio aprovado:

```bash
curl -sS -D - -o /dev/null https://www.exemplo.com.br/
curl -sS https://www.exemplo.com.br/robots.txt
curl -sS https://www.exemplo.com.br/sitemap.xml
curl -sSL https://www.exemplo.com.br/servicos
```

Inspecione status, redirects, tipo de conteúdo, HTML inicial, `canonical`, tags `robots`/`X-Robots-Tag`, headings, JSON-LD, links internos e resolução da URL final. Para sites com CDN/WAF, compare respostas quando houver suspeita de bloqueio de bots.

### 10.3 Verificações em ferramentas externas (quando acesso estiver disponível)

- **Google Search Console:** inspeção de URL, indexação, sitemap, eventuais erros e desempenho.
- **Bing Webmaster Tools:** inspeção/submissão quando aplicável e métricas disponíveis.
- **Schema Markup Validator:** https://validator.schema.org/
- **Rich Results Test:** https://search.google.com/test/rich-results
- **PageSpeed Insights:** https://pagespeed.web.dev/
- **IndexNow (opcional):** usar quando compatível e houver capacidade para implementar/verificar chave; submissão recebida **não** significa indexação.

Não alegar que o site foi enviado ao Search Console, indexado ou aprovado por ferramentas sem executar essas operações com acesso autorizado e registrar a evidência.

## 11. Medição e monitoramento

Defina linha de base e acompanhe, se os dados existirem:

| Indicador | Medida recomendada | Limite de interpretação |
| --- | --- | --- |
| Cobertura de indexação | URLs elegíveis vs. efetivamente indexadas | Requer dados do mecanismo |
| Descoberta/rastreamento | Logs de bots verificados e estatísticas disponíveis | Visita do bot não implica indexação |
| Busca orgânica | Impressões, CTR, cliques e consultas | Varia por algoritmo, período e demanda |
| Tráfego atribuído a IA | Sessões e conversões com fontes identificáveis | Nem todo acesso de IA transmite referrer |
| Menções/citações em respostas | Painel de consultas-teste, resultados observados, fontes citadas | Modelos variam; testes não medem cobertura universal |
| Qualidade de negócio | Leads qualificados, contatos e receita atribuível | Depende de tracking e atribuição |

Monte um conjunto de perguntas reais por intenção (problema, fornecedor, comparação e solução), registre data/plataforma/localização quando relevantes, e diferencie **menção de marca** de **citação com link**. Evite vender a taxa de citação dos testes como posição garantida.

## 12. Critérios de aceite (Definition of Done)

Marque uma tarefa como concluída apenas quando:

- [ ] Stack, domínio canônico, páginas indexáveis e restritas foram identificados.
- [ ] Ausência de bloqueadores P0 **não intencionais** foi validada ou limitações foram reportadas.
- [ ] Metadados e canonicals corretos nas rotas alteradas.
- [ ] `robots.txt` e `sitemap.xml` consistentes com rotas, ambiente e política de bots.
- [ ] Conteúdo principal e links relevantes acessíveis de forma rastreável.
- [ ] JSON-LD adequado, verdadeiro, sem duplicações e validado quando implementado.
- [ ] Oportunidades de conteúdo foram tratadas sem afirmações inventadas nem páginas em massa de baixo valor.
- [ ] Testes disponíveis executados e resultados registrados, incluindo o que **não pôde** ser validado.
- [ ] Nenhuma exposição de informação confidencial ou alteração não autorizada de política de bots.
- [ ] Relatório final contém arquivos modificados, melhorias, evidências, riscos e próximos passos.

## 13. Formato obrigatório da resposta do agente

Ao concluir a auditoria ou implementação, forneça um relatório enxuto nestas seções:

```md
## Resumo
- Site/stack:
- Objetivo:
- Status: implementado / validado localmente / validado em produção

## Diagnóstico
| Severidade | Rota/componente | Problema | Evidência | Ação |
| --- | --- | --- | --- | --- |

## Alterações realizadas
| Arquivo/rota | Alteração | Motivo |
| --- | --- | --- |

## Testes e resultados
- [PASSOU / FALHOU / NÃO EXECUTADO] ...

## Pendências e riscos
- Bloqueadores externos, credenciais ausentes, políticas dependentes do responsável etc.

## Próximas ações
- Publicação, validação de produção, Search Console e monitoramento.
```

**Use "não verificado" em vez de "funciona" quando não houver evidência.** Diferencie sugestões de alterações de fato aplicadas.

## 14. Referências oficiais e hierarquia de confiança

Antes de tomar decisões incompatíveis com esta skill, consulte a versão mais recente da documentação do fornecedor e as configurações do projeto. Fontes prioritárias:

1. OpenAI — Crawlers e bots: https://developers.openai.com/api/docs/bots
2. Google — SEO Starter Guide: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
3. Google — AI features and your website: https://developers.google.com/search/docs/appearance/ai-features
4. Google — Guide to optimizing for generative AI features: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
5. Google — JavaScript SEO: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
6. Google — Robots.txt: https://developers.google.com/search/docs/crawling-indexing/robots/intro
7. Google — Noindex: https://developers.google.com/search/docs/crawling-indexing/block-indexing
8. Google — Sitemaps: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
9. Google — Structured data: https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
10. Google — Structured data guidelines: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
11. Schema.org: https://schema.org/
12. Next.js — Metadata: https://nextjs.org/docs/app/api-reference/functions/generate-metadata
13. Next.js — Robots: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/robots
14. Next.js — Sitemap: https://nextjs.org/docs/app/api-reference/file-conventions/metadata/sitemap
15. Bing — URL Submission: https://www.bing.com/webmasters/help/URL-Submission-62f2860b
16. IndexNow — Documentation: https://www.indexnow.org/documentation

**Princípio final:** implementar fundamentos técnicos corretos, publicar conteúdo verdadeiro e útil, validar no ambiente real, medir com cautela e iterar. Não prometer resultados controlados por terceiros.
