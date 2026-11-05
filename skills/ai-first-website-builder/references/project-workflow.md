# Brief e entregáveis de projeto

Use a parte necessária ao estágio atual. Organização e formatos são sugestões; respeitar o repositório/CMS e artefatos existentes.

## Brief mínimo

| Bloco | Informação útil | Como tratar ausência |
| --- | --- | --- |
| Identidade/oferta | Nome, domínio, serviços/produtos, público, mercado | Confirmar fatos antes de publicar; domínio pendente não bloqueia wireframe. |
| Conversão | Contato, orçamento, compra, agendamento; CTA e integração | Propor fluxo; não afirmar integração funcionando sem teste. |
| Evidência | Cases, equipe, credenciais, depoimentos, parceiros | Usar apenas confirmados; omitir seção sem prova em vez de fabricar. |
| Marca/experiência | Logo, tom, acessibilidade, referências | Adotar hipótese reversível se não houver preferência. |
| Operação | Stack, CMS, deploy, DNS, analytics, propriedade webmaster | Inspecionar recursos existentes; pedir acesso só quando necessário. |
| Histórico | URLs, tráfego, conteúdo aprovado e decisões | Preservar ativos; planejar redirects antes de mudar URL. |

## Entregáveis do plano

- Brief compartilhado com fatos e hipóteses.
- Mapa de rotas: URL, intenção, público, conteúdo/prova, CTA, template, links e decisão de indexação.
- Blueprint técnico: rendering, metadados, canonicals, robots/sitemap, schema pertinente, performance e integrações.
- Direção de UX/copy: jornada, hierarquia por página, acessibilidade, estados de formulário e confiança.
- Backlog editorial: pergunta, tipo de página, contribuição própria, fonte de demanda, prova necessária, CTA e prioridade.
- Plano de execução: dependências, responsáveis, verificações e decisões pendentes.

Entregar somente o necessário ao pedido. Blog vazio ou poucas páginas úteis podem ser adequados; não criar artigos fictícios para completar design.

## Pesquisa e integração

Arquitetura usa perguntas dos compradores e objetivos comerciais. Writer aproveita essa pesquisa sem aceitar alegações cegamente. Técnica confirma viabilidade/renderização. UX torna informação e ações acessíveis. Todas as frentes compartilham identidade, URLs e fontes.

Por fonte: URL, data, mercado, alegação sustentada e verificação. Por autorização: quem instruiu, alvo, operação e condições. Não preencher aprovação inexistente nem pedir novamente o que está autorizado.

## Handoff editorial exemplificado

```yaml
project: cliente-exemplo
article_id: ART-001
mode: plan
deliverable_type: brief
objective: Explicar critérios de comparação antes do contato comercial
approval_scope:
  topic: Aprovada pelo usuário nesta tarefa
  brief: Proposto
  text: Não produzido
  publish: Não solicitado
artifacts_present:
  - briefing.md
existing_links:
  - url: /servico
    status: Informado, ainda não validado por HTTP
verified_facts:
  - A empresa oferece o serviço conforme briefing
sources: []
pending_claims:
  - claim: Condições técnicas da oferta
    needs: Fonte vigente antes da redação
    owner: Responsável do cliente
next_action: Entregar brief e outline
owner: Redação
```

Valores são exemplo, não fato reutilizável de cliente. O writer pode devolver ajuste quando a pauta exigir afirmação não sustentada.

## Encerramento por modo

- `plan`: plano entregue, decisões pendentes explícitas. Nenhuma ação de implementação presumida.
- `build` local: código/conteúdo integrado e checks executados; ambiente de produção ainda separado.
- `build` com deploy: publicação autorizada executada e URLs reais validadas; operações externas e resultados observados listados.

Checklist de QA completo é da skill de readiness quando disponível. Sem ela, verificar no mínimo rotas/HTML/metadados/links, privacidade, fluxo de conversão, dados estruturados pertinentes, scripts existentes e ambiente publicado se fizer parte do escopo.

## Fontes

- [Google: fundamentos de SEO](https://developers.google.com/search/docs/fundamentals/seo-starter-guide).
- [Google: busca generativa](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
- [Google: conteúdo útil](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).

Revalidar documentação para recursos específicos e registrar evidência. O plano é proposta operacional, não previsão de ranking.
