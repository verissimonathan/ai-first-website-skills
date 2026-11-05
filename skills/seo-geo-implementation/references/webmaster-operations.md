# Operações de webmaster

Ler quando o pedido incluir conexão, inspeção, submissão ou configuração de Google Search Console, Bing Webmaster Tools ou IndexNow. Esta referência não exige instalar um MCP nem criar um projeto Cloud em todo site.

## Acesso e escopo

1. Preferir conexão/CLI/API já disponível. Listar propriedades e confirmar a propriedade-alvo; acesso a múltiplos domínios não amplia o escopo.
2. Descobrir capacidades reais do conector. A API do Search Console cobre Search Analytics, Sites, Sitemaps e URL Inspection; não presumir endpoints para todo relatório/controle disponível no painel.
3. Para uma conexão nova, preferir OAuth com consentimento pelo navegador e armazenamento local protegido. API key isolada não autoriza leitura de dados privados. Cliente desktop serve para callback local; credencial web exige redirect URI configurada. Respeitar infraestrutura já existente, inclusive service accounts autorizadas.
4. Leitura usa escopo readonly quando suficiente; submissão de sitemap requer escrita e permissão apropriada. Nunca pedir senha do Google nem registrar tokens/client secrets em logs, git, documentação ou exemplos. Artefatos de diagnóstico contêm apenas metadados não secretos.
5. Reautenticação só quando necessária; tratar token revogado, API desativada e falta de permissão separadamente. Não repetir uma mutação com erro indefinidamente: uma correção dirigida e nova tentativa; persistindo, relatar a causa e seguir trabalho independente.

## Operações

| Objetivo | Procedimento | Evidência de êxito |
| --- | --- | --- |
| Inspecionar indexação | Consultar URL na propriedade correta; registrar canonical escolhido, estado e data disponíveis. | Resposta da plataforma; HTML público não comprova indexação. |
| Enviar sitemap | Conferir HTTP/XML, domínio, URLs canônicas e elegibilidade antes de submeter. | Submissão aceita; processamento/indexação são verificações posteriores. |
| Verificar propriedade | Reaproveitar verificação existente; solicitar DNS apenas se o método escolhido precisar dele. | Estado verificado confirmado no serviço. |
| Incluir nas experiências generativas | Conferir configuração e herança no painel/documentação atual; usar acesso disponível. | Estado efetivo observado. Não alegar alteração pela API se ela não a expõe. |
| Configurar Bing | Verificar propriedade e submeter sitemap pelos recursos disponíveis. | Propriedade/recebimento observados, com indexação separada. |
| Usar IndexNow | Se compatível, validar chave e notificar URLs realmente criadas, alteradas ou removidas. | Aceite do protocolo não significa indexação nem envio a todos os buscadores. |

A solicitação manual de indexação não é oferecida pela API de URL Inspection. Não usar a Indexing API geral como atalho para páginas fora de sua elegibilidade documentada.

## Autorização e conclusão

Reutilizar autorização dada para o alvo e a operação. Configuração de conta, publicação, DNS e política de treinamento só dentro do escopo autorizado. Se uma aprovação adicional for necessária, terminar o diagnóstico e preparar domínio, alteração exata, efeito esperado e verificação para uma decisão concreta.

Relatar: propriedade, operação, horário, resultado, limites de acesso e próxima ação. Nunca confundir "conector configurado", "sitemap recebido", "URL indexada" e "site citado".

## Fontes para revalidar capacidades

- [API Search Console](https://developers.google.com/webmaster-tools/v1/api_reference_index).
- [OAuth e escopos](https://developers.google.com/webmaster-tools/v1/how-tos/authorizing).
- [Verificação de propriedade](https://support.google.com/webmasters/answer/9008080).
- [Controle generativo](https://support.google.com/webmasters/answer/16908024).
- [IndexNow](https://www.indexnow.org/documentation).
