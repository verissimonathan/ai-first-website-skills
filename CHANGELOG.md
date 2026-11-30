# Changelog

## 2.1.0 — 2026-11-30

- Incluído o pacote oficial Claude SEO 2.6.2 com licença MIT e histórico da distribuição.
- Adicionada a entrada $claude-seo no Codex com launcher e runtime isolados.
- Documentado o handoff dos achados para técnica, editorial, prontidão, arquitetura e monitoramento.
- Adicionada validação de instalação e independência do diretório do projeto auditado.

## 2.0.0 — 2026-11-05

### Adicionado

- `website-launch-readiness`: checklist de 40 verificações, aplicabilidade, prioridades e relatório de prontidão.
- `search-visibility-monitoring`: baseline, métricas, comparabilidade, observações em IA e backlog de melhoria.
- Metadados de interface para as cinco skills.
- Referência de operações de Search Console, Bing e IndexNow.
- Contratos de handoff, avaliação comportamental e manutenção.
- Validador offline, testes de regressão e GitHub Actions.

### Alterado

- Mantidos os três nomes originais para preservar invocações existentes.
- Entradas mais curtas em SKILL.md, com detalhes em referências carregadas conforme a tarefa.
- Modos e encerramento específicos para plano, auditoria, implementação e entrega editorial parcial.
- Reuso explícito de briefing, fontes, decisões e autorização já concedida.
- Writer usa QA qualitativo em vez de pontuação editorial sem âncoras.
- Atualizadas referências sobre FAQ rich results, controles generativos, crawlers e relatórios de visibilidade.
- README descreve entrada por objetivo, fluxo completo, dependências, instalação e manutenção.

### Migração

Copiar a pasta completa de cada skill, incluindo `references/` e `agents/`. As três skills originais mantêm seus nomes; novas capacidades são opcionais em uso isolado e recomendadas para o fluxo completo. Comparar personalizações locais antes de substituir versões instaladas.

## 1.x — versão original

Pack inicial com builder, implementação técnica e conteúdo editorial, distribuídos como três SKILL.md e README.
