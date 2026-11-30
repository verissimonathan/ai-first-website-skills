# Manutenção e validação do pack

## Atualizar

1. Identificar qual skill é proprietária do comportamento; evitar acrescentar a mesma regra em todas.
2. Registrar problema demonstrado, cenário de uso e fontes relevantes.
3. Alterar o menor conjunto necessário; manter nomes publicados para não quebrar invocações.
4. Manter SKILL.md enxuto; usar referências carregadas só quando pertinentes.
5. Validar metadados, links locais e comportamento em cenário realista.
6. Atualizar README, versão do pack e changelog quando o contrato mudar.

## Rodar checks

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/validate_pack.py
.venv/bin/python -m unittest discover -s tests -v
```

O validador é offline e verifica formato, nomes, metadados de interface e recursos locais autocontidos. Não verifica se fontes remotas estão atuais, se instruções são corretas ou se um site está indexado.

## Avaliar comportamento

Usar os cenários em [behavioral-evaluation.md](behavioral-evaluation.md). Em revisões relevantes, executar uma amostra com agente independente sem fornecer a solução esperada. Ler a saída integral, registrar falhas/restrições e corrigir apenas problemas demonstrados. Simulações não autorizam mutações em produção.

A CI protege a estrutura; avaliação humana/agente protege decisões. Não apresentar aprovação de YAML como prova de qualidade editorial ou resultado de SEO.

## Fontes dinâmicas

Revalidar recursos de busca, crawlers, IPs, schemas elegíveis, relatórios, APIs e controles ao executar trabalho dependente deles. Registrar URL e data. No conflito entre uma referência antiga do pack e a documentação oficial atual, explicitar o conflito e usar a orientação atual confirmada.

Não transportar tokens, JSONs OAuth, dados privados de clientes ou resultados reais de consultas para este repositório público.

## Atualizar o Claude SEO

O código de terceiros fica em skills/claude-seo/.bundle, com o commit de origem fixado no frontmatter da skill. Para atualizar, confira a nova release, extraia o commit aprovado em uma pasta limpa e troque somente o bundle. Preserve a licença e os créditos. Atualize o número da versão, o commit, as instruções do launcher que mudarem e o changelog.

O validador local verifica a entrada do Codex e seus links. Os arquivos Markdown da distribuição upstream seguem a estrutura do projeto de origem. Compare a árvore incorporada com a release e execute doctor, setup e uma análise de HTML local pela entrada do pack. Para testar a instalação, copie a pasta claude-seo inteira para um diretório temporário e rode o launcher fora do checkout.

Conectores e credenciais são configurados por ambiente. As configurações, o Chromium, o runtime instalado e os resultados de auditoria ficam fora da distribuição.
