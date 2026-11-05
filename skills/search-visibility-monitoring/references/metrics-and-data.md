# Métricas e qualidade dos dados

## Inventário

Por fonte registrar propriedade, período disponível, fuso, granularidade, dimensões, filtros, acesso API/painel/exportação, atualização e limites conhecidos. Reutilizar dados já coletados quando pertinentes; não recriar conexão sem necessidade.

Antes de comparar, verificar mesma propriedade/mercado, datas completas, duração compatível, filtros, dispositivos, canais, modelo de atribuição e definição de conversão. Anotar sazonalidade, campanhas, mudanças no site e na coleta. Não usar o dia parcial como se completo fosse.

## Dicionário

| Indicador | O que mede | Limite |
| --- | --- | --- |
| Indexação | Estado observado de URLs num mecanismo e data | Rastreamento não comprova indexação; amostra não é cobertura completa. |
| Impressões/cliques/CTR de busca | Métricas do relatório nativo no recorte consultado | CTR = cliques/impressões; não tirar média simples de CTRs agregados. |
| Posição média | Métrica do mecanismo segundo sua metodologia | Não representa posição fixa nem posição em respostas de IA. |
| Impressões em IA do Google | Exibição de links nas superfícies cobertas pelo relatório generativo | Não equivale a citações em todas as IAs; disponibilidade pode depender dos dados da propriedade. |
| Citações no Bing AI Performance | Citações observadas nas experiências cobertas | Não representa todo o ecossistema nem mede leads. |
| Visitas identificáveis de IA | Sessões/eventos com origem identificável conforme analytics | Sem referrer e respostas sem clique ficam fora; não inferir citações. |
| Menção na amostra | Respostas válidas com marca no texto / respostas válidas avaliadas | Informar quantidade, contexto e denominador. |
| Citação na amostra | Respostas válidas que citam URL-alvo / respostas válidas avaliadas | Domínio e página são escopos diferentes; definir antes de contar. |
| Recomendação na amostra | Respostas válidas que indicam a marca como opção / respostas válidas | Mera menção ou presença em uma lista de fontes não basta. |
| Conversões/leads | Evento ou registro conforme definição do negócio | Clique WhatsApp, formulário enviado, lead qualificado e venda são etapas distintas. |

Zero é uma observação válida em um conjunto conhecido. Dado indisponível, erro de coleta, limiar de privacidade ou relatório ausente não vira zero. Denominador zero torna taxa indisponível. Exportações podem substituir valores ausentes por zero: conferir semântica na fonte antes de usar.

## Cálculos comparáveis

- Variação absoluta = atual − anterior.
- Variação percentual = (atual − anterior) / anterior, somente com base válida não zero; mostrar valores de origem.
- Taxas agregadas usam somas de numeradores/denominadores compatíveis, não média simples de percentuais.
- Comparações de prompts precisam da mesma população/condições ou declarar a mudança de método.
- Um conjunto de 10 prompts não equivale a 10 respostas válidas. Ver protocolo de observação.

## Decisão por evidência

| Situação | Conclusão/ação adequada |
| --- | --- |
| Sem histórico | Descrever período atual e fixar baseline. Não dizer melhorou ou piorou. |
| Referrers disponíveis, sem conversão | Reportar tráfego identificável; solicitar definição/evento de lead para responder sobre negócio. |
| Falha de rastreamento observada | Handoff técnico com URL, resposta, data e teste de correção. |
| Impressões sobem, conversões não | Investigar intenção, página e tracking; não concluir automaticamente que GEO falhou. |
| Conteúdo não aparece em uma resposta | Observação pontual; repetir conforme protocolo e inspecionar fontes/contexto. |
| Relatório nativo de IA indisponível | Registrar limite e usar outros recortes disponíveis, sem estimar métrica nativa com prompts. |

## Fontes oficiais e capacidades

Referências revisadas em 2026-11-05; verificar estado atual antes de afirmar capacidades específicas:

- [Search Console: relatório generativo](https://support.google.com/webmasters/answer/16984139): impressões nas experiências documentadas e suas dimensões; não presumir disponibilidade pela API.
- [Search Console: desempenho](https://support.google.com/webmasters/answer/7576553): definições e agregação.
- [Search Console: API](https://developers.google.com/webmaster-tools/v1/api_reference_index): confirmar operações expostas.
- [Bing AI Performance](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/): citações, contextos e limitações dos relatórios.

Não adicionar os totais desses relatórios para produzir "visibilidade total em IA". Eles medem eventos e universos diferentes.
