# Revisão de responsabilidades — v2.0.0

Data: 2026-11-05. Base original: commit af31818 (três skills, 1.215 linhas nos arquivos principais).

## O que já funcionava

O baseline simulado preservou escopo, recusou alegações de indexação/citação sem evidência, aproveitou textos aprovados, separou intenção comercial de educativa e não inventou dados. Esses comportamentos devem ser preservados. Não houve falha factual observada nos cenários simulados; as mudanças respondem a lacunas de operação e instruções documentais desatualizadas.

## Achados e decisão

| Área original | Achado | Decisão |
| --- | --- | --- |
| Builder | README manda começar pela construção mesmo em manutenção; plano não tem estado terminal próprio. | Entradas por objetivo, modos plan/build e retomada do estágio real. |
| Técnica | Boa auditoria/implementação, porém referência de FAQ desatualizada e pouca orientação sobre integrações. | Atualizar controles/fontes; referência de operações webmaster; manter o núcleo técnico. |
| Editorial | Pauta, brief e texto aprovados pouco diferenciados; entrega de outline cai no fluxo de artigo completo. | Entregas parciais explícitas e handoff com tipo/artefatos presentes. |
| Editorial | Rubrica numérica sem âncoras dá falsa precisão. | Checklist qualitativo, evidência e decisão por entrega. |
| Todas | Pesquisa e mensuração repetidas sem proprietário claro. | Reutilização de evidências; nova skill de acompanhamento. |
| Pack | "Site pronto" não possui contrato global para exceções/pendências. | Nova skill de prontidão com checklist, escopo e estados próprios. |
| Distribuição | Apenas cópia de três SKILL.md, sem metadados UI, validação automática ou teste de recursos. | Pastas completas e autocontidas, metadados UI e CI. |

## Duas novas skills

- `website-launch-readiness`: coordena auditoria de prontidão, correções e validação do site existente ou prestes a ser publicado. Não reconstrói o briefing nem substitui a implementação técnica.
- `search-visibility-monitoring`: opera baseline, qualidade/comparabilidade dos dados, métricas e backlog de evolução. Não escreve conteúdo nem altera produção automaticamente.

Não criar uma skill por arquivo SEO, por bot ou por plataforma. Conexão/inspeção/submissão de webmaster fica na referência da skill técnica; isso evita fragmentação e dependências desnecessárias.

## Atualizações verificadas na documentação oficial

- FAQ rich results retirados pelo Google em 2026: [changelog](https://developers.google.com/search/updates).
- Inclusão e herança de propriedades em recursos generativos: [Search generative AI control](https://support.google.com/webmasters/answer/16908024).
- Relatório de impressões em recursos generativos: [Search Console](https://support.google.com/webmasters/answer/16984139).
- Métricas de citações e seu escopo: [Bing AI Performance](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/).
- Busca e treinamento são políticas independentes na OpenAI: [crawlers](https://developers.openai.com/api/docs/bots).
- Formato de distribuição: [Agent Skills](https://agentskills.io/specification).

Essas referências são fotografias datadas, não promessa de suporte permanente. O agente deve revalidar capacidades de plataforma ao executar operações que dependam delas.

## Evidência dos baselines

Cenário de manutenção: selecionou técnica diretamente e não pediu novo briefing. Apontou que mensuração precisava consultar partes do writer sem entrar em seu workflow obrigatório.

Trechos do avaliador: "nenhuma assume claramente pedidos exclusivamente analíticos" e "o pack não define um resultado global padronizado para escopo local concluído; integrações externas pendentes".

Cenário editorial: produziu brief/outline sem inventar dados e deixou revisão técnica pendente. Precisou criar contratos para entrega parcial por conta própria.

Trechos do avaliador: "o handoff não cobre bem entregas parciais" e "pauta aprovada e brief aprovado não têm reconciliação clara".

As simulações são inspeções comportamentais, não testes de SEO em produção nem prova estatística de robustez.
