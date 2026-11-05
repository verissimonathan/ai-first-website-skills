# Checklist técnico

Aplicar ao escopo e às rotas selecionadas; registrar NÃO SE APLICA quando justificado. Dados de campo ausentes são NÃO VERIFICADOS, não falha automática.

## Auditoria — ordem de prioridade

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
| FAQ | `FAQPage` quando apropriado | FAQ editorial é independente de rich result; o Google descontinuou FAQ rich results em maio de 2026. Revalidar suporte atual antes de recomendar marcação |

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


## Controles e documentação vigente

Além de robots e WAF, conferir a inclusão/herança em Search Console → Configurações → Search generative AI quando o objetivo envolver recursos generativos do Google. Não inferir o estado da configuração por HTTP 200, token OAuth ou acesso ao Googlebot.

PerplexityBot atende busca; considerar quando a plataforma fizer parte do objetivo. Verificar os IPs oficiais e a identidade dos crawlers antes de exceções no WAF. Simular User-Agent não comprova visita do robô real.

Para navegação por agentes, testar nomes acessíveis de links/botões, labels de campos e o fluxo principal. Isso é usabilidade; não implica citação em buscadores.

Fontes oficiais verificadas em 2026-11-05 (revalidar suporte e políticas quando executar):

- [Google: guia para busca generativa](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
- [Google: controle generativo](https://support.google.com/webmasters/answer/16908024).
- [Google: atualizações, incluindo retirada do FAQ rich result](https://developers.google.com/search/updates).
- [OpenAI: crawlers](https://developers.openai.com/api/docs/bots).
- [Perplexity: crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers).
- [Sites utilizáveis por agentes](https://web.dev/articles/ai-agent-site-ux).
- [Core Web Vitals](https://support.google.com/webmasters/answer/9205520).
