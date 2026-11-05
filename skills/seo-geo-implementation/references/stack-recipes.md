# Receitas por stack

Leia somente a seção da stack identificada. Exemplos são pontos de partida; confira versão e configuração existente.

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

