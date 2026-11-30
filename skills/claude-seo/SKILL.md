---
name: claude-seo
description: Use when Claude SEO is requested or a website needs evidence from a page, technical, GEO, sitemap, schema, local, international, commerce or search visibility audit within the AI First Website Skills workflow.
license: MIT
metadata:
  version: "2.6.2"
  upstream: "AgriciDaniel/claude-seo"
  upstream_commit: "468ed5b0d9e3249394783710e54abb02837e326b"
  language: "pt-BR"
---

# Claude SEO no AI First Website Skills

No Codex, use $claude-seo com o comando e o alvo. A sintaxe /seo dos guias originais corresponde a essa entrada. Responda em português do Brasil por padrão.

1. Identifique objetivo, modo, alvo e escopo autorizados. Consulte o [índice upstream](.bundle/skills/seo/SKILL.md) para selecionar o comando. Para um comando focado, leia o guia em .bundle/skills/ e as respectivas referências. Para audit, consulte os especialistas em .bundle/agents/ conforme o escopo. Adapte as ferramentas ao Codex e faça as verificações no contexto atual quando não houver delegação.
2. Resolva o caminho absoluto do [launcher do pack](scripts/claude-seo). Use doctor --json para verificar o runtime e run <script.py> para executar os scripts. Preserve o diretório do projeto auditado se o script produzir artefatos. Se a instalação estiver no escopo, use setup, com --skip-browser para instalar apenas o runtime Python.
3. Para extensões, consulte .bundle/extensions/ e use os conectores ou credenciais disponíveis e permitidos para o alvo. Os instaladores para Claude Code pertencem àquele host. Para o Codex, selecione o conector equivalente ou os scripts compatíveis. Registre capacidades indisponíveis nos checks correspondentes.
4. Confirme os achados e registre URL, ambiente, prioridade, evidência, fonte e data. Separe observações de hipóteses e revalide informações voláteis em fontes oficiais.

## Encaminhar os achados

Entregue projeto/domínio, objetivo, modo, escopo, artefatos, evidências, autorizações, pendências e próxima ação com responsável. Use a skill de destino quando o pedido incluir essa etapa.

| Achado ou etapa | Skill de destino |
| --- | --- |
| Acesso, renderização, metadados, sitemap ou schema | $seo-geo-implementation |
| Lacunas de conteúdo, evidência ou respostas | $aeo-geo-content-writer |
| Decisão de lançamento ou conferência pós-deploy | $website-launch-readiness |
| Baseline, comparação, tráfego ou observações de citações | $search-visibility-monitoring |
| Mudança de arquitetura ou de jornada comercial | $ai-first-website-builder |

Exemplo de auditoria. “Use $claude-seo technical https://example.com e entregue os achados confirmados para $seo-geo-implementation em modo audit”. Publicação, ativações de extensões e operações externas seguem o escopo e a autorização do pedido.

Código e documentação originais sob a [licença MIT](.bundle/LICENSE), com [créditos upstream](.bundle/CONTRIBUTORS.md).
