# Contrato de trabalho entre skills

O agente é responsável por selecionar e ler a skill apropriada. Uma menção a outra skill não executa ferramentas nem instala dependências. Na ausência dela, registrar a limitação e produzir a parte independente possível.

Este documento descreve o protocolo do pack. Os SKILL.md contêm seus campos essenciais e podem ser instalados isoladamente, sem depender deste arquivo.

## Contexto compartilhado

Reutilizar artefatos do projeto, em sua localização existente:

- projeto, domínio, ambiente e versão;
- objetivo e modo solicitado;
- fatos confirmados, hipóteses e dados faltantes;
- rotas e artefatos existentes, sem inventar destinos publicados;
- evidências com fonte/data/escopo e origem (fornecida ou observada);
- autorização vigente por alvo/operação/condição;
- decisões e entregas já aprovadas;
- pendências, responsável e próxima ação.

Para múltiplos clientes, manter contexto, credenciais e resultados isolados por projeto. Não reaproveitar prova comercial de um cliente em outro.

## Handoffs por transição

| Origem → destino | Entregar | Retorno esperado |
| --- | --- | --- |
| Builder → técnica | Mapa de rotas, stack, domínio, intenção, limitações e modo plan/implement | Blueprint ou alterações com evidências |
| Builder/readiness → writer | Pauta, estágio de aprovação, tipo de entrega, público, fatos, fontes e destinos existentes | Brief/outline/artigo/revisão conforme pedido; pacote editorial |
| Writer → técnica | Conteúdo aprovado ou rascunho explicitamente marcado, URL proposta, metadados, links e marcação candidata | Integração no site e verificação técnica, se autorizada |
| Builder/técnica → readiness | Versão, rotas, checks, autorização de deploy e pendências | Veredito limitado ao escopo/ambiente e backlog |
| Readiness → monitoring | Data de publicação, URLs alteradas, baseline disponível e definição de conversão | Plano de coleta ou análise sustentada pelos dados |
| Claude SEO → técnica/writer/readiness/monitoring | Comando, alvo, escopo, dados observados, URL, ambiente, fonte e data, prioridade, lacunas e próxima ação autorizada | Confirmação do achado e decisão no modo do especialista |
| Monitoring → técnica/writer | Achado, dados, incerteza, URLs, hipótese e critério de avaliação | Correção ou brief de conteúdo dentro do escopo autorizado |

Para incorporar um relatório do Claude SEO, leve a evidência de cada achado relevante. Preserve a versão do site avaliada, a cobertura do crawl e os checks que dependeram de ferramentas indisponíveis. O veredito de prontidão usa os critérios e o ambiente de readiness.

## Estados independentes

- **Execução:** proposto, implementado, validado localmente, validado em produção.
- **Resultado externo:** indexação/citação observada por URL, plataforma e data.
- **Editorial:** pauta, brief e texto têm aprovações próprias; não inferir aprovação do texto pela aprovação da pauta.
- **Autorização:** uma instrução explícita do usuário pode autorizar várias etapas com condições. Reutilizá-la, sem pedir confirmação repetida. Um pedido só de plano termina com o plano.

Uma correção autorizada não dá autorização implícita para publicar artigos novos, alterar DNS ou mudar treinamento de bots. Também não deve criar um bloqueio genérico para trabalho independente.
