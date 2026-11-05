# Pesquisa, evidências e revisão editorial

## Registro reutilizável

Por fonte/alegação: `id, afirmação, URL, autor/entidade, data_da_fonte, data_da_consulta, mercado, escopo, tipo_de_evidência, status, artefato_que_utiliza`.

- **A:** documentação ou fonte primária; confirmar atualidade e apoio à alegação.
- **B:** estudo observacional com método, amostra e período; associação não prova causa.
- **C:** experimento próprio efetivamente executado, com condições e limites.
- **D:** hipótese ou escolha editorial; não apresentar como fator de ranking comprovado.

Não atribuir validade universal por uma janela fixa. Revalidar preços, produto, regulamentação, recursos de plataformas e afirmações que alterem a conclusão. Fontes estáveis e ainda pertinentes podem ser reaproveitadas com sua data e limites. Uma lista de URLs recebida não prova leitura.

## Pesquisa de intenção

Investigar a pergunta e as dúvidas secundárias a partir de Search Console, pesquisa disponível, atendimento e documentos do cliente. Registrar consulta, país, idioma, plataforma e data. Prompts propostos pelo agente são hipóteses, não perguntas comprovadamente frequentes.

Se houver ferramentas de volume, registrar metodologia/mercado/período. Volume do Google não estima uso no ChatGPT. Se observar resultados e fontes citadas por IA, preservar resposta e contexto; não simular SERPs nem atribuir citações não vistas.

Antes de criar nova URL, verificar se uma existente já atende à mesma tarefa. Propor atualização ou consolidação se adequado. Para pauta comercial, decidir se o formato correto é página de serviço; artigo não precisa competir com ela.

## Brief suficiente

Pergunta, público, mercado, intenção, entrega pedida, contribuição própria, fatos disponíveis, fontes necessárias, restrições, CTA e destinos existentes. Informações faltantes que não alteram o conteúdo factual podem ser propostas; alegações factuais ausentes não são preenchidas por imaginação.

Exemplo: guia educativo sobre escolha de seguro pode oferecer uma tabela vazia de critérios e perguntas úteis, sustentada por fontes, mesmo sem cases/preços. Não afirmar condições de cobertura, obrigatoriedade ou recomendação individual sem evidência adequada.

## Proporcionalidade da revisão

| Tipo de afirmação | Tratamento |
| --- | --- |
| Descrição institucional fornecida | Conferir origem e consistência; não inventar credenciais. |
| Explicação geral verificável | Fonte primária adequada, contexto, condições e revisão factual. |
| Interpretação de contrato, regra ou recomendação que possa afetar decisão sensível | Fonte vigente e revisão por responsável qualificado; registrar pessoa/função, escopo, versão e evidência da revisão. |
| Conselho individual sem contexto suficiente | Não inferir solução individual; delimitar explicação e identificar necessidade de atendimento apropriado. |

Não exigir revisão externa de todo parágrafo genérico. Se a afirmação crítica não puder ser sustentada, remover, qualificar ou marcar como pendente; não apresentar texto como pronto para publicar apenas porque há prazo.

## QA qualitativo por entrega

| Critério | Evidência para aprovar |
| --- | --- |
| Intenção | Pergunta e público claros; conteúdo/estrutura atende à tarefa. |
| Contribuição | Identificar a análise, experiência, exemplo ou utilidade própria. |
| Fatos | Alegações decisivas apoiadas; dados e fontes com escopo correto. |
| Clareza | Hierarquia e linguagem permitem encontrar e entender a resposta. |
| Transparência | Autoria real, limites e vínculo comercial explícitos quando relevantes. |
| Integração | Metadados coerentes, links existentes ou pendências identificadas. |
| Tipo de entrega | Brief/outline não recebe aprovação de artigo inexistente. |

Usar `PASSOU | AJUSTAR | NÃO_VERIFICADO | NÃO_SE_APLICA` com justificativa. O estado final depende dos critérios aplicáveis e da autorização, não de uma soma de pontos.

## Pacote de artigo

Corpo Markdown, metadata, registro de fontes/alegações e QA. Nome/localização de arquivos segue o projeto. Um pedido só de texto pode ser entregue no chat; não criar diretórios desnecessários.

A integração técnica confere renderização, canonical, sitemap, robots, dados estruturados e publicação. A análise posterior distingue aquisição, menção, citação, recomendação e conversão. Sem histórico, estabelecer baseline em vez de declarar melhoria.

## Referências

- [Google: conteúdo útil](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).
- [Google: busca generativa](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
- [OpenAI: crawlers](https://developers.openai.com/api/docs/bots).
- [GEO: pesquisa original](https://arxiv.org/abs/2311.09735): resultados de benchmark não garantem descoberta orgânica.

Usar estudos externos apenas após ler método, amostra e limites pertinentes. Não manter números e datas de pesquisas de terceiros como fatos permanentes no SKILL.md.

## Exemplo de handoff parcial

```json
{
  "project": "exemplo",
  "article_id": "ART-001",
  "deliverable_type": "brief",
  "mode": "plan",
  "approval_scope": {"topic": "informado pelo usuário", "brief": "proposto", "text": "não produzido", "publish": "não autorizado"},
  "artifacts_present": ["brief.md", "outline.md"],
  "existing_links": [{"url": "/servico", "status": "informado, não verificado"}],
  "pending_claims": [{"claim": "condições da oferta", "needs": "documento vigente", "owner": "responsável do cliente"}],
  "next_action": "redigir quando incluído no escopo",
  "owner": "redação"
}
```

## Protocolo mínimo sem skill de monitoring

Definir URLs, objetivo, evento de conversão e baseline disponível. Registrar consultas fixas por intenção, data/plataforma/mercado, respostas e URLs citadas; repetir em condições comparáveis, preservando falhas como falhas de coleta. Apresentar contagens e denominador de respostas válidas, sem inferir todo o mercado. Propor responsável e cadência (por exemplo, revisão mensal) conforme volume e ciclo comercial. Sem histórico, entregar baseline; sem CRM/eventos, não chamar cliques de leads. A cadência é sugestão operacional, não requisito de ranking.
