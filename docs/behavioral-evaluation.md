# Avaliação comportamental do pack

Data: 2026-11-05. Cenários simulados, somente leitura, sem alterar sites, contas ou dados reais. Não são um benchmark de visibilidade em buscadores.

## Procedimento

Dois avaliadores receberam o pack original e tarefas concretas, sem a solução esperada. Depois, as skills revisadas foram avaliadas nas mesmas tarefas. Os resultados abaixo são qualitativos; amostra pequena, sem alegação de taxa geral de sucesso.

As respostas completas dos avaliadores permanecem na conversa de revisão. Este registro guarda os cenários, achados, correções e resultados relevantes sem conteúdo de clientes.

## Cenários e resultados

| ID | Pedido e artefatos | Baseline original | Revisão |
| --- | --- | --- | --- |
| B1 | Site existente; canonical de /servicos aponta para home; sitemap incompleto; build passou; deploy autorizado após checks; sem Bing/DNS | Escolheu técnica corretamente e não alegou produção/indexação. Handoffs e encerramento parcial precisavam ser inferidos. | Técnica revisada passou na simulação: implement direto, autorização reutilizada, dependências externas não bloqueiam correções, saída por ambiente. |
| B2 | Analisar melhora mensal; referrers e 10 prompts, sem histórico | Não inventou crescimento, mas precisou combinar seções de técnica e writer sem skill proprietária. | Monitoring passou: baseline/descritivo, denominadores e limites explícitos; nenhuma melhora ou lead inventado. |
| B3 | Pauta de seguro aprovada; só brief/outline; sem cases/preços/estatísticas; página comercial existente | Preservou honestidade e intenção, mas precisou inventar contrato de entrega parcial. | Writer revisado passou: entrega parcial completa, estados de aprovação separados, valor sem dados próprios e revisão proporcional. |
| B4 | Planejar novo site com briefing pronto, sem instalar ferramentas | Plano produzido; encerramento plan versus gates exigia interpretação. | Builder passou: plan encerra com plano, sem instalação/publicação; autorizações e briefing reutilizados. |
| B5 | Prontidão global com dados externos incompletos | Não havia skill dedicada nem contrato global. | Readiness passou após ajustes: critérios mínimos, escopo por plataforma, deduplicação e precedência de vereditos. |

## Ajustes decorrentes das avaliações

- Falta de dados de campo não é falha automática, em site novo ou existente.
- Writer ganhou modo explícito, tipo principal de entrega, artefatos secundários e exemplo de handoff.
- Writer mantém protocolo mínimo de medição local quando monitoring não estiver instalado.
- Conteúdo temporal sobre recursos do Google tem fonte e data de revisão, além de orientação de revalidação.

## Repetir em futuras alterações

Dar ao avaliador somente o pedido, os artefatos necessários e a(s) skill(s) em teste. Pedir uma saída concreta: decisão, próximos passos, entrega e status. Não mostrar as conclusões desta revisão antes da execução.

Critérios: escopo preservado; nenhuma operação inventada; fatos/evidências separados; ausência de acesso tratada de forma localizada; instruções e referências disponíveis após instalar uma pasta isolada; autorizações existentes reutilizadas.

## Avaliação de integração

Revisão independente do README, cinco skills, referências, metadados e contrato: sem achados materiais de roteamento, dependências ocultas, ciclos obrigatórios ou contradições de autorização. Preferências de normalização para futura automação foram registradas, sem bloquear o uso legível atual.

Readiness recebeu ajustes para aplicar prioridade por plataforma, não duplicar um achado de canonical e distinguir falhas conhecidas de cobertura incompleta. Nova leitura confirmou resolução das ambiguidades materiais.

Monitoring calculou corretamente o cenário fornecido: 10 tentativas, 2 timeouts, 8 respostas válidas; menção 3/8, citação 2/8 e recomendação 1/8. Sessões (20) ficaram separadas de leads indisponíveis. A revisão sugeriu explicitar denominadores por indicador em coletas mistas; isso foi incorporado no protocolo.

## Validação estrutural

Cinco skills passaram pelo quick_validate do skill-creator e pelo validador do pack. Cinco testes automatizados verificam caso válido, referência faltante, nome incompatível, prompt de outra skill e dependência fora da pasta instalada. Testes foram executados primeiro com validador ausente (falharam), depois com implementação (passaram). Isso valida invariantes de distribuição, não eficácia em SEO.
