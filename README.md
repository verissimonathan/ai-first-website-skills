# InfoAgent — AI-First Website Skills

Pack de skills em português do Brasil para criar, preparar e melhorar sites comerciais com SEO, AEO e GEO. **Versão 2.0.0.**

Cinco especialistas com responsabilidades distintas, utilizáveis em conjunto ou separadamente. O pack contém instruções e referências para agentes; não é um site pronto, plugin de CMS ou serviço de indexação. A configuração correta melhora a elegibilidade e a qualidade do site; ranking e citações precisam ser observados nas plataformas.

## Escolha por onde começar

| Seu pedido | Skill de entrada | Resultado |
| --- | --- | --- |
| “Vou criar ou reformular um site.” | [ai-first-website-builder](skills/ai-first-website-builder/SKILL.md) | Estratégia, arquitetura, UX/copy e coordenação da construção. |
| “Meu site está pronto/publicado; falta o quê?” | [website-launch-readiness](skills/website-launch-readiness/SKILL.md) | Auditoria de prontidão, prioridades, correções e validação por ambiente. |
| “Preciso corrigir canonical, robots, sitemap ou SEO técnico.” | [seo-geo-implementation](skills/seo-geo-implementation/SKILL.md) | Diagnóstico ou implementação técnica com evidências. |
| “Preciso de pauta, brief, artigo ou revisão.” | [aeo-geo-content-writer](skills/aeo-geo-content-writer/SKILL.md) | A entrega editorial pedida, com fontes e handoff. |
| “O que melhorou em busca, citações e leads?” | [search-visibility-monitoring](skills/search-visibility-monitoring/SKILL.md) | Baseline/análise, limites dos dados e backlog de evolução. |

Não é preciso começar pela construção quando o site já existe. Um pedido pontual usa a skill correspondente; o fluxo completo só é acionado quando o escopo exigir.

## Fluxo completo

```mermaid
flowchart TD
    A[Briefing e objetivo] --> B[ai-first-website-builder]
    B --> C[Arquitetura e plano]
    C --> D[seo-geo-implementation]
    C --> E[aeo-geo-content-writer]
    E --> D
    D --> F[website-launch-readiness]
    F --> G[Publicação autorizada e validação em produção]
    G --> H[search-visibility-monitoring]
    H --> I[Backlog priorizado]
    I --> D
    I --> E
    J[Site já existente] --> F
```

As setas são handoffs de responsabilidade, não chamadas automáticas de código. O agente lê e aplica a skill seguinte quando ela está instalada e a próxima ação faz parte do pedido. Não precisa carregar as cinco skills em toda tarefa.

### 1. Planejar ou construir

`ai-first-website-builder` aproveita briefing, provas, decisões e infraestrutura existentes. Define oferta, público, rotas, intenção, jornada de conversão e backlog editorial. Consulta a técnica para viabilidade e o writer para conteúdos realmente necessários.

Modo **plan** termina com plano e decisões pendentes; não instala nem publica. Modo **build** continua a partir das decisões e autorizações disponíveis. Um projeto iniciado pode entrar no estágio real, sem repetir intake.

### 2. Implementar técnica e conteúdo

`seo-geo-implementation` é proprietária de renderização, indexabilidade, metadados, canonicals, sitemap, robots, dados estruturados e operações de webmaster. Inclui referência para conexão/inspeção/submissão sem exigir um MCP específico.

`aeo-geo-content-writer` é proprietária de pesquisa editorial, briefs, outlines, artigos, revisões e evidências. Pauta aprovada, texto aprovado e publicação autorizada são estados distintos. Brief solicitado não exige artigo completo.

### 3. Verificar prontidão

`website-launch-readiness` reúne um checklist de 40 verificações com aplicabilidade, prioridade e evidência. Encaminha correções técnicas e editoriais, verifica o que foi realmente executado e apresenta o estado do site no escopo auditado.

- **P0:** bloqueador de acesso, indexabilidade ou exposição indevida.
- **P1:** base recomendada de lançamento; concluir ou registrar exceção justificada.
- **P2:** evolução/integração opcional; não bloqueia por padrão.

Antes do deploy, o resultado é local. Depois, é preciso verificar as URLs públicas. Falta de Bing, DNS ou dados de campo não deve bloquear trabalho independente nem ser escondida no relatório.

### 4. Medir e evoluir

`search-visibility-monitoring` verifica fontes e comparabilidade antes de calcular indicadores. Se não houver histórico, entrega um baseline e protocolo de acompanhamento; não inventa melhora.

Distingue indexação, impressões, cliques, visitas atribuíveis, menções, citações, recomendações e leads. Relatórios nativos, referrers e amostras de prompts têm coberturas diferentes. O backlog gerado volta à técnica ou ao writer apenas no escopo autorizado.

## Como uma skill passa trabalho à outra

O handoff mínimo leva **projeto/domínio, objetivo, modo, artefatos existentes, fatos e fontes, autorizações vigentes, evidências, pendências e próxima ação com responsável**. Detalhes e exemplos estão em [contrato de handoff](docs/handoff-contract.md).

Uma skill indisponível não pode ser considerada executada. O agente conclui o trabalho independente e informa a capacidade faltante. A pasta de cada skill é autocontida; links de referência não dependem de arquivos da raiz deste repositório.

| Capacidade | Responsável principal | Complemento quando necessário |
| --- | --- | --- |
| Novo site / redesign | Builder | Técnica, writer, readiness |
| SEO técnico e integrações | Técnica | Writer para lacunas de conteúdo |
| Conteúdo e evidência editorial | Writer | Técnica para integrar/publicar |
| Veredito de prontidão | Readiness | Técnica, writer, monitoring |
| Baseline e evolução | Monitoring | Técnica/writer para backlog |

## Instalação no Codex

Clone o repositório:

```bash
git clone https://github.com/verissimonathan/ai-first-website-skills.git
cd ai-first-website-skills
```

Copie as pastas completas de `skills/` para o diretório de skills configurado no seu runtime, normalmente `~/.codex/skills/`. Inclua `references/` e `agents/`; copiar apenas SKILL.md deixa instruções incompletas.

Exemplo para instalar apenas pastas que ainda não existem:

```bash
skill_target="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_target"
for skill_source in skills/*; do
  skill_name="$(basename "$skill_source")"
  if [ -e "$skill_target/$skill_name" ]; then
    echo "Já existe; comparar antes de atualizar: $skill_name"
  else
    cp -R "$skill_source" "$skill_target/$skill_name"
  fi
done
```

Para atualizar uma instalação existente, compare mudanças locais, faça backup **fora do diretório de descoberta de skills** e substitua a pasta escolhida pela versão completa. Não sobreponha personalizações sem revisão. Reabra a sessão/recarregue o catálogo conforme o runtime e confira se os cinco nomes aparecem. As instruções são compatíveis com o formato Agent Skills; a instalação e os metadados de interface podem variar em outros agentes.

Não há necessidade de instalar dependências Python para **usar** as skills. Python/PyYAML servem somente aos validadores do repositório.

## Exemplos de uso

```text
Use $ai-first-website-builder em modo plan com este briefing. Entregue arquitetura, prioridades e o plano de execução.
```

```text
Use $website-launch-readiness para auditar o site publicado. Traga P0/P1/P2, evidências e o que falta para ficar pronto.
```

```text
Use $seo-geo-implementation em modo implement para corrigir canonical e sitemap neste projeto. O deploy está autorizado depois dos checks locais pertinentes.
```

```text
Use $aeo-geo-content-writer para produzir somente o brief e o outline desta pauta aprovada, aproveitando nossa pesquisa existente.
```

```text
Use $search-visibility-monitoring para analisar os últimos 28 dias com estes dados de Search Console, Bing e analytics. Se faltar histórico, estabeleça o baseline.
```

## Acessos e autorizações

O agente usa as ferramentas disponíveis: repositório, navegador, conectores, APIs e CLI. Conectar Search Console ou Bing não é pré-requisito para planejar conteúdo ou corrigir código local; é necessário para comprovar operações e resultados nessas plataformas.

- Reutilizar autorizações já concedidas para alvo, operação e condições.
- Não converter um pedido de plano/auditoria em deploy ou ativação externa.
- Configurações de treinamento de IA são independentes do acesso para busca.
- Credenciais ficam no ambiente do projeto, com proteção apropriada, fora deste pack público.
- Pesquisa indisponível e checks não executados aparecem como não verificados.

## O que “pronto” significa

Nenhum bloqueador P0 acidental no escopo; P1 aplicáveis verificados ou com exceção registrada; fluxo principal utilizável; evidência do ambiente real e plano de acompanhamento.

**Implementado ≠ validado localmente ≠ validado em produção ≠ indexado ≠ citado.** Nenhuma nota de ferramenta ou aprovação estrutural do pack substitui essas evidências.

## Estrutura e manutenção

```text
skills/
  ai-first-website-builder/
  seo-geo-implementation/
  aeo-geo-content-writer/
  website-launch-readiness/
  search-visibility-monitoring/
```

Cada pasta contém `SKILL.md`, metadados em `agents/openai.yaml` e referências carregadas conforme a tarefa. Consulte:

- [Revisão: o que já existia e o que mudou](docs/review-findings.md).
- [Contrato entre skills](docs/handoff-contract.md).
- [Cenários e resultados da avaliação](docs/behavioral-evaluation.md).
- [Validação e manutenção](docs/maintenance.md).
- [Changelog](CHANGELOG.md).

As regras dependentes de plataforma devem ser revalidadas em fontes oficiais durante o uso. A documentação da v2 foi revisada em **5 de novembro de 2026**.
