# Recomendações de minidramas

Recomendações de curta duração se aplicam às regras de vídeo móvel. Defina `contentType: "video"` e retenha `enableDiscover: true` (valor padrão). Se apenas recomendações de curta duração são fornecidas pela fonte, `discoverUrl` pode ser omitido e `enableSearch` fechado.

## Entrada e interpretação

- `recommendUrl` é a primeira recomendação. Suporta normal URL , modelos de quebra de página , objeto de pedido e regra de endereço `@js:` . O objeto pode ser designado `method` , `headers` e `body` .
- Apenas `recommendUrl` continua a usar `discover*` para extrair obras, `discoverNextUrl` para carregar o próximo lote, e `chapter*` , `content*` para adquirir diretórios e fontes de reprodução. O portal de catalogação padrão não está configurado `recommendUrl` .
- Ao mesmo tempo, `recommendFeed` , o pequeno jogo recomenda o uso de um mapa independente.

| `recommendFeed` Campos | Papel |
| --- | --- |
| `list` | É necessário preencher a lista de extratos em relação a toda a resposta recomendada. |
| `title` | O nome do campo de interface é determinado pelo seletor. |
| `id` | Estabiliza o trabalho. `url` . Os dois são configurados pelo menos um. |
| `url` | Detalhes do trabalho ou catálogo API . A coleção completa pode ser acessada conforme necessário em conjunto com `chapter*` . |
| `poster` | Selecione a capa para suportar o endereço, array de endereço ou objeto de recurso de imagem. |
| `media` | Vídeo curto ou pré- visualização que pode ser reproduzido diretamente. Vários valores são candidatos para o mesmo vídeo [Recursos de Vídeo](01-fields.md#video-resources)。 |
| `episodes` | Um catálogo completo de peças seleccionadas contendo `list` , `title` , `id` , `url` , `media` mapas. |
| `mediaRole` | A camada externa `media` pode ser definida como `full` quando já é um único vídeo completo. Mesmo que o endereço detalhado e as regras de diretório são fornecidos, os recursos da camada externa são reproduzidos diretamente. |
| `nextRequest` | Regras de extensão opcionais para receber a resposta atual e gerar a próxima solicitação. |

Os três endereços correspondem a diferentes etapas. O trabalho `url` está disponível para Catálogo `chapter*` , uma única coleção `url` para informações de reprodução `content*` , e `media` está disponível diretamente do jogador. O endereço relativo é baseado no endereço atual que responde à solicitação correspondente.

## Um único vídeo e cursor

O seguinte é a regra ilustrativa completa. O endereço da interface e o selecionador precisam ser substituídos pela fonte real.

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

Apenas vídeos curtos que estabilizam IDs e endereços de reprodução podem ser omitidos `url` . Você pode adicionar o vídeo completo para a página de detalhes. `url` Mapa e conjunto `"mediaRole": "full"` , a página continua a reproduzir apenas o vídeo completo.

## Conjunto inteiro de interfaces

`episodes.list` A lista completa de jogos é tomada em relação ao trabalho atual. Outros `episodes` campos são extraídos em relação a um único conjunto. Pelo menos `media` ou `url` por conjunto é jogado diretamente em `media` . Só em um único conjunto `url` , andar superior `contentItems` é configurado e configurado `contentUrl` é necessário para converter o pedido. Recomenda-se que o monoset estável `id` ser mapeado para permitir que o mesmo conjunto a ser restaurado após as mudanças de endereço de jogo.

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

## Detalhes Corpo de devolução da página ou conjunto completo

Se a resposta recomendada contiver apenas pré-visualizações ou parte da peça, obter-se-ão catálogos completos com os campos de trabalho `url` mais os campos de `chapter*` existentes. O seguinte pressuposto é que os detalhes API devolvem a entrada ativa com `videos` , cada um dos quais aponta para um único conjunto de mensagens API .

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

`chapterUrl` Quando você deixa um espaço para solicitar o trabalho `url` . O diretório API precisa ser convertido usando `chapterUrl` . Quando você não tem uma pré- visualização, o cliente pega o diretório e toca o primeiro conjunto. Quando você configura a pré- visualização, o diretório pode ser carregado e testado de forma independente, a pré- visualização e o progresso real da peça gravado separadamente. O diretório somente mostra a "revisão completa" quando você tem uma peça ativa, e o "reproduzir completo" é mostrado em dois ou mais episódios. Apenas uma fonte direta completa é fornecida sem os dois pontos de entrada.

<a name="recommendation-pagination"></a>
## Reconsideração e validação

- `recommendFeed.nextRequest` Somente o primeiro lote é solicitado quando você sai do espaço. Ele pode extrair o próximo conjunto completo de endereços e também pode ser usado `@js:` Read Current Response `result` _ Novo Organizador URLor solicitado por `null` . A mesma fonte renova o primeiro pedido e a configuração da extensão pode ser coberta. HTTP O método e o corpo do pedido são especificados pela regra de renovação.
- Quando um lote vazio ou um lote inteiro for duplicado, você poderá continuar ao longo do cursor, desde que tenha novas solicitações. Um máximo de três lotes serão carregados de cada vez e as requisições repetidas serão renovadas. Cada vez que a interface retornar conteúdo aleatório, será também necessário distinguir entre as requisições, por exemplo, dos parâmetros de quebra de cursor ou página suportados pela interface.
- Verifique a estabilidade do ID do trabalho, do ID do playbook e dos links na resposta real. Verifique o primeiro lote vazio, repita o cursor, a peça completa da entrada e o diretório sob demanda. A verificação off-line só valida a estrutura de regras.
