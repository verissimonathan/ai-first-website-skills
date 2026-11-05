# Protocolo de observação em assistentes

Usar quando o pedido inclui observar respostas/citações em IA. Sem acesso às plataformas, entregar o protocolo e marcar observações como não executadas. Não simular respostas nem fontes citadas.

## Definir antes de coletar

- Objetivo, domínio/marca e o que conta como URL-alvo; distinguir página e domínio.
- Perguntas por intenção: conhecer, resolver, comparar e contratar, adequadas ao mercado.
- Consultas com marca e sem marca separadas; evitar induzir artificialmente uma recomendação.
- Plataforma, modo, modelo/versão quando visíveis, idioma, país/contexto disponível e data.
- Número de execuções e cadência conforme custo, variabilidade e objetivo. Exemplo inicial: 10–20 perguntas e 2–3 execuções por condição; é convenção exploratória, não amostra estatística universal.
- Condições consistentes de sessão/personalização e busca web; registrar diferenças que não possam ser controladas.

## Registro por tentativa

`run_id, prompt_id, prompt_version, prompt_text, timestamp, platform, model_if_visible, mode, market, session_context, web_search_observed, collection_status, response_artifact, brand_mentioned, cited_urls, brand_recommended, notes`

Guardar texto/captura ou link permanente da resposta quando disponível e permitido. Se só há um resumo fornecido, indicar origem e limite da evidência.

## Resposta válida e erros

- **Válida:** resposta completa observada para a consulta/condição prevista, com evidência suficiente para classificar os indicadores escolhidos.
- Resposta válida sem marca/citação = zero para aquele indicador.
- Timeout, bloqueio de conta, resposta truncada ou resultado não registrado = falha/insuficiência de coleta; não zero.
- Recusa observada é registrada separadamente. Definir previamente se faz parte da população da pergunta de negócio; não removê-la depois para aumentar uma taxa.
- Se o modo não permite inspecionar fontes, citação fica indisponível; não presumir ausência de citação a partir de ausência de acesso às fontes.
- Não contar várias ocorrências da mesma marca na mesma resposta como múltiplas respostas com menção.

## Denominador por indicador

Em coleta mista, registrar elegibilidade/classificação separada para menção, citação e recomendação. Uma resposta pode permitir avaliar menção e não permitir inspecionar fontes. Para cada indicador, usar somente respostas avaliáveis naquele indicador e mostrar quantas ficaram indisponíveis; não excluir essas respostas das outras métricas. Exemplo: 8 respostas completas, fontes observáveis em 6, 2 com citação → citação 2/6, com 2 indisponíveis; isso não é comparável automaticamente a uma coleta com fontes observáveis em todas as respostas.

## Exemplo de cálculo

Exemplo ilustrativo: 10 tentativas, 2 timeouts, 8 respostas válidas, 3 com menção, 2 com URL do domínio e 1 recomendação. Reportar 10 tentativas, 8 válidas, 2 falhas; menção 3/8, citação 2/8, recomendação 1/8. Esses percentuais descrevem somente a amostra. Referrers e leads são medidos separadamente.

Se houver apenas 10 prompts escritos e nenhuma resposta preservada, não existe ainda taxa observada. Entregar baseline de coleta pendente, sem 0% fictício.

## Comparar e agir

Congelar perguntas/versões e preservar execuções anteriores. Se mudar a seleção de prompts, publicar novo protocolo e não comparar como série homogênea. Registrar mudanças de modelo, país, disponibilidade de busca ou personalização.

Reportar contagens por plataforma e intenção antes de taxas consolidadas. Mudança observada sugere investigação; não atribui causalidade a uma alteração editorial isolada. Para testar efeito, definir hipótese, URLs, período e controles possíveis, preservando limitações.

Handoff de melhoria: evidência observada, pergunta/intenção, URLs relevantes, lacuna ou hipótese, ação sugerida, proprietário e critério de avaliação. Publicação/alteração depende do escopo autorizado; esta coleta não concede novas permissões.
