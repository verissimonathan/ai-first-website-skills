# Relatório de prontidão

## Identificação

Projeto/domínio, objetivo, modo, URLs/templates incluídos, exclusões, ambiente, versão/commit e data. Registrar capacidades disponíveis e limites de acesso.

## Veredito

Estado + escopo + ambiente + critério que o sustenta. Para critério não satisfeito, evidência e próxima ação. Não usar porcentagem global que esconda um bloqueador.

Exemplo: “PENDENTE_DE_CORREÇÃO para home e /servicos em produção: canonical de /servicos aponta para home. Auditoria concluída; correção ainda não executada. Bing não configurado e dados de campo indisponíveis são pendências separadas.”

## Checklist/backlog

| Campo | Conteúdo |
| --- | --- |
| id | ID estável da verificação/achado |
| URL/recurso | Alvo concreto |
| requisito e aplicabilidade | O que verificar e por quê |
| prioridade | P0/P1/P2 com justificativa quando ajustada |
| status | PASSOU/FALHOU/NÃO_VERIFICADO/NÃO_SE_APLICA |
| ambiente/versão/data | Onde/quando o resultado vale |
| evidência e origem | Saída/arquivo/observação; fornecida ou coletada |
| ação/responsável | Correção, exceção ou coleta pendente |

Para escala, CSV/JSON pode usar esses mesmos campos. Não criar um banco ou ferramenta nova apenas para emitir o relatório.

## O que foi executado

Alterações, checks e operações externas realmente feitas. Informar ausência de ferramentas e falhas relevantes. Testar a versão alterada; um build anterior não valida o diff novo.

## Estados externos separados

- Propriedade verificada: plataforma e data.
- Sitemap: enviado/recebido/processado conforme evidência disponível.
- Indexação: URL e estado observado no mecanismo, com data.
- Citação: resposta/plataforma/consulta/contexto e URL da fonte.
- Medição: eventos testados, baseline existente ou coleta a iniciar.

## Handoff de operação

Domínio/propriedade, versão/data de publicação, URLs alteradas, objetivo comercial, definição de conversão, dados disponíveis, limitações, pendências e responsável. Nunca incluir segredos no relatório.

## Concluir sem bloquear tudo

Se falta acesso DNS mas não há mudança de DNS necessária, registrar que esse acesso não é dependência da ação. Se falta Bing, concluir validação disponível e registrar a integração pendente; não tratar como prova de que o site falha em todas as IAs. Se falta produção, entregar validação local e solicitar somente o acesso/decisão necessário à verificação pública.
