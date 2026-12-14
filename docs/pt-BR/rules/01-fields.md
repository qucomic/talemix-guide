# Referência de campos

Esta página lista os campos do atual modelo `Rule` por fase de implementação. Uma string vazia geralmente indica que a capacidade não está habilitada ou que o valor padrão não é usado.

## Campos de base

| Campos | Tipo | Papel |
| --- | --- | --- |
| `id` | String | O único identificador de regras deve ser preenchido. A regra existente pode ser substituída pela mesma importação de ID. |
| `name` | String | As regras mostram o nome, que deve ser preenchido. |
| `author` | String | Autor de regras. |
| `host` | String | O endereço raiz do site é também uma das bases para o URL relativo. Recomenda-se ser completado em `https://...` . |
| `backupHosts` | Os mesmos arrays de fonte espelho, com um máximo de 8. Suporte co-detecção, cache, falha recheck e fixação manual; sem compartilhamento automático do modo de login. [Nome do Domínio de Cópia de Segurança](10-backup-hosts.md)。 |
| `icon` | String | regra ícone URL , que pode ser um endereço relativo. |
| `group` | String | Agrupamento de regras. |
| `contentType` | Int/string | O tipo de conteúdo é mostrado na tabela abaixo. |
| `enabled` | Bool | Se a regra está ativada, padrão `true` . |
| `createTime` | Int | Cria metadados de tempo. |
| `modifiedTime` | Int | Modifica os metadados de tempo. |
| `sort` | Int | A ordem padrão para a primeira importação segue a semântica antiga: quanto maior o valor, maior é. A ordem posterior é ajustada pelo usuário no topo da página de gerenciamento de regras ou arrastando. Repetindo a atualização de importação e assinatura não sobrescreva a ordem local. |
| `viewStyle` | Int | O estilo de exibição padrão para a primeira importação. Após o usuário ajustar a aplicação, as atualizações de importação e assinatura repetidas não sobrescreverão a seleção local. |
| `postScript` | String | Observações/metadados compatíveis; não executado atualmente como um back-script para o processo de resolução mestre. |
| `subscriptionId` | String | O valor de correlação interna da subscrição a que a regra pertence. |
| `editProtection` | Assunto | A regra edita informações protegidas, que é gerada pela aplicação e não é recomendada para escrita manuscrita. |
| `itemOpenMode` | String | `detail` (padrão) entra em detalhes; `directContent` abre o leitor ou jogador diretamente da pesquisa ou descoberta e salta o diretório. |

### `contentType`

| Números | String | Sumário |
| --- | --- | --- |
| `0` | `manga` / `漫画` / `图片` | Imagens em Quadrinhos |
| `1` | `novel` / `文字` | Romance. |
| `2` | `video` / `视频` | Vídeo |
| `3` | `audio` / `音频` | Áudio |
| `4` | `rss` | RSS |
| `5` | `mixed` / `图文` | Teor misto |

## Pedido global versus JavaScript

| Campos | Papel |
| --- | --- |
| `userAgent` | Esta regra HTTP solicita User-Agent. Você pode preencher a string normal UA; você também pode preencher a string objeto JSON quando você é compatível com a antiga regra como o cabeçalho de solicitação global para todos os pedidos para a regra, que é coberto pelo mesmo nome do objeto solicitado `headers` . |
| `cookies` | Somente compatível com regras antigas; Cookie atual salva no gerenciamento de login do cliente e páginas de edição normais e regras de compartilhamento não são mais usadas. |
| `auth` | Configuração de autenticação harmonizada; endereços de login web estão configurados no portal `webview` em `entries` . Veja mais detalhes. [Configuração da autenticação](09-authentication.md)。 |
| `loginUrl` | Campo antigo, somente importação compatível; automaticamente atribuído a `auth.entries` e a nova regra não é mais gerada. |
| `fetchMode` | `http` ou `webview` . `webview` usa uma sessão de navegador para obter a renderização de HTML , que mantém autenticação / Cookie. |
| `useCryptoJS` | Sim. `true` Tempo pré-carregamento conteúdo CryptoJS. Campo executável comum aparece `CryptoJS` É sempre automático, mas as novas regras dependem dele. CryptoJS Deve ser claramente definido como `true`. |
| `loadJs` | Um JS que é executado uma vez quando uma sessão de regras é iniciada para definir uma função pública e constante. |

`fetchMode: webview` Atualmente, apenas GET navegação é suportado, e POST / PUT com corpo não é suportado. [Modo WebView](02-address-and-request.md#webview-mode)。

## Campos de Pesquisa

| Campos | Papel |
| --- | --- |
| `enableSearch` | Se habilitar a pesquisa, padrão `true` . |
| `searchUrl` | Buscando regras de endereço na primeira página, comum `keyword` e `page` . |
| `searchNextUrl` | Procura na página seguinte. Pode ser um seletor de links na página ou um modelo de endereço. |
| `searchList` | Pegue uma lista dos nós de trabalho da resposta de busca. |
| `searchName` | Nome do trabalho, necessário. |
| `searchResult` | O endereço da página do trabalho, que também pode ser um endereço de capítulo ou um link de mídia em modo direto, é necessário. |
| `searchTags` | lista de tabulações. |
| `searchCover` | Procura por cobertura. Você pode retornar objetos normais URL , `URL + headers` , original AES , ou um recurso de imagem JS. |
| `searchAuthor` | Autor. |
| `searchStatus` | Estado de serialização/terminação, etc. |
| `searchChapter` | O nome mais recente do capítulo. |
| `searchDescription` | Introdução. |

## Campos Encontrados

As regras para a tomada de valores para `discover*` são consistentes com o mesmo nome `search*` campos.

| Campos | Papel |
| --- | --- |
| `enableDiscover` | Se habilitar encontrado, padrão `true` . |
| `discoverUrl` | As regras de classificação e endereço foram encontradas para apoiar a seleção do grupo de legado `::` , `@js:` , `@@DiscoverRule:` e a seleção do grupo de `@@DiscoverRule:` + `groups` . |
| `recommendUrl` | Selecione o jogo curto para recomendar o primeiro pedido e aceitar URL , o objeto do pedido ou o JS. Prioridade é dada à entrada de classe padrão. |
| `recommendFeed` | Opcionalmente, você pode recomendar de forma independente resolução, trabalhos de mapa, visualização, conjunto completo e cursor. Somente entradas de configuração serão usadas para `discover*` . Veja mais. [A recomendação de jogo curto.](11-short-drama-recommendations.md)。 |
| `discoverNextUrl` | Encontra a próxima página do Link Selector ou modelo de endereço. |
| `discoverList` | Lista de nós de trabalho. |
| `discoverName` | Nome do trabalho, necessário. |
| `discoverResult` | O endereço da página do trabalho, que também pode ser um endereço de capítulo ou um link de mídia em modo direto, é necessário. |
| `discoverTags` | lista de tabulações. |
| `discoverCover` | Encontrei a capa. Use o mesmo protocolo de recurso de fotos que `searchCover` . |
| `discoverAuthor` | Autor. |
| `discoverStatus` | Situação. |
| `discoverChapter` | O nome mais recente do capítulo. |
| `discoverDescription` | Introdução. |

### Formato legado para `discoverUrl`

```text
频道::分类::URL
```

```text
分类::全部::/list/$page
分类::玄幻::/sort/1_$page/
排行::总榜::/top/allvisit_$page/
```

O formato de dois parágrafos `频道::URL` também está disponível, em que ponto o nome da classe é defaulted para ser " Todos " . Múltiplas linhas são quebradas ou separadas pelo legado `&&` .

## Campos de Pastas

| Campos | Papel |
| --- | --- |
| `enableMultiRoads` | Se habilitar ou não uma pasta multilinha. |
| `chapterUrl` | O endereço da página do directório. |
| `chapterNextUrl` | A próxima página do seletor de diretórios ou modelo de endereço. |
| `chapterList` | lista de nós de capítulos. |
| `chapterSourceOrder` | A ordem original do diretório completo do site: `asc` (padrão, antigo a novo) ou `desc` (novo a antigo). Aplicar para converter para a sintaxe correta de leitura quando o diretório é carregado. |
| `chapterName` | Nome do capítulo, necessário. |
| `chapterResult` | resultados do capítulo. Você pode retornar o endereço, ID ou string estruturada para `contentUrl`; pelo menos um com `chapterPayload` . |
| `chapterPayload` | Capítulo dados incorporados. Use a resposta de diretório para uma situação que já contém o corpo, lista de fotos ou informações de reprodução; e `chapterResult` Pelo menos um. |
| `chapterLock` | o capítulo bloqueia a string de status. |
| `chapterRoads` | Lista de nó de várias linhas. |
| `chapterRoadName` | Nome da linha atual. |
| `chapterCover` | Capa do capítulo. O mesmo protocolo de recursos fotográficos é usado para procurar/descobrir a capa, e para encontrar o corpo da banda desenhada. |
| `chapterTime` | Mantém/compatível campos; o mapa de pastas mestre atual não consome esse valor. |

Quando você abre várias linhas, você começa cada linha primeiro com `chapterRoads` , e então você implementa `chapterRoadName` e regras de capítulo dentro da linha atual.

`chapterSourceOrder` Descreve a ordem de origem de todo o directório (incluindo todas as páginas).
`@css:...@[-1:0]` Substitui-o: Esta operação só reverte os nós obtidos pelo primeiro escolhidor atual e no diretório breakout torna-se " por página no inverso e entre páginas na mesma ordem " .

## Segmento de Texto Positivo

| Campos | Papel |
| --- | --- |
| `contentUrl` | O texto solicita o endereço. Só se `chapterPayload` não tiver um resultado válido; o em branco é usado diretamente por `chapterResult` . Retorna `null` ou `{skip:true}` pode pular o pedido. |
| `contentNextUrl` | O próximo endereço no corpo é para o caso em que o mesmo capítulo é dividido em várias páginas. |
| `contentItems` | Novel retorna a lista de texto, quadrinhos retorna fotos pela página URL /objetos de foto, veja[Linhas e desenhos de imagens em quadrinhos](06-images-and-transforms.md#manga-image-lines), o vídeo retorna o endereço de reprodução, o objeto de recurso de vídeo ou o array de recursos, veja[Recursos de vídeo e clareza](#video-resources);Audiências[Recurso de reprodução de áudio](#audio-playback)。 |
| `mangaQualityLines` | Os quadrinhos opcionais podem ser mapeados.A primeira prioridade é dada usando `smooth` e `clear` , respectivamente, para citar figuras ordenadas `line` ID. |

A entrada de texto é determinada na seguinte ordem:

1. `chapterPayload` Resultado efetivo: Skip the text request as `result` of `contentItems` ;
2. Caso contrário, `contentUrl` não vazios: execução do pedido de texto;
3. Caso contrário, `chapterResult` , manter as regras antigas compatíveis.

<a name="audio-playback"></a>
## Recurso de reprodução de áudio

No lado móvel, você pode reproduzir músicas, podcasts e livros de som com `contentType: "audio"` . Conjuntos de áudio único `itemOpenMode: "directContent"` . Quando `contentUrl` e `contentItems` são deixados vazios, o endereço de resultado da lista ou `chapterResult` é usado diretamente como o endereço de mídia. Multisets usar o modo padrão `detail` e gerar a lista com os campos de capítulo existentes.

O `contentItems` devolve o texto URL ou o objecto `{url, headers}`, por exemplo, `{"url":"/media/episode.m4a","headers":{"Referer":"https://example.com/"}}` , se precisar de decifrar o áudio de uma página ou interface. O endereço relativo é baseado no endereço solicitado para decifrar o recurso, e o primeiro endereço válido HTTP (S) por conjunto é mostrado por omissão. Quando devolver vários endereços, poderá preencher `line` , por exemplo `[{"url":"/track.mp3","line":"标准音质"},{"url":"/track.m4a","line":"极高音质"}]` , o fim do telemóvel fornece um interruptor de som. O objecto do recurso pode também devolver `cover` (cobrir URL ) e `lyrics` ( LRC ou texto simples). Estes atributos retornam com recursos de áudio.

- `line` é o nome de som, preenchido pelo áudio realmente retornado do site. O vídeo `qualityHeight` é usado para resolução de pixels e não participa na seleção de som de áudio.
- `headers` é o chefe do pedido de mídia. `cover` pode ser usado para abordar o texto da letra `lyrics` .
- Reproduz caches e downloads offline são gerenciados por um fim móvel, e a regra não requer a declaração do campo correspondente. O fim da área de trabalho atualmente fornece apenas dicas de entrada de áudio.

## Campos abandonados

Das antigas regras `enableUpload` , `searchItems` , `discoverItems` e
`chapterItems` será silenciosamente ignorado quando importado, e essas chaves não serão incluídas quando as novas regras forem exportadas.
Por favor, use a lista de nós descritivos para `searchList` , `discoverList` e `chapterList` , respectivamente.

Exemplos de texto em linha:

```json
{
  "chapterList": "$.chapters.*",
  "chapterName": "$.title",
  "chapterResult": "$.id",
  "chapterPayload": "$.payload",
  "contentItems": "$.content"
}
```

A variável para a fase de texto é acordada: `result` é o resultado de `chapterPayload` , `lastResult` é
`chapterResult` , `baseUrl` é o endereço do índice que deu origem ao capítulo. `chapterPayload` fornece apenas a entrada de descriptografia.
Nenhuma regra `contentItems` será coberta ou reescrita.

Quando `chapterResult` estiver vazio e `chapterPayload` tiver um valor, aplique a cadeia de estabilidade Payload como
Compatibilidade dos resultados do capítulo, daí a fase texto `lastResult` Você também pode ler a string. Sugere-se que a carga útil ainda é adicional quando é grande
Fornece um curto, estável e apenas `chapterResult` para facilitar a leitura de registros e índice de cache.

<a name="video-resources"></a>
### Recursos de vídeo e clareza

`contentItems` de regras de vídeo ( `contentType: 2` ) pode retornar URL , `URL@headers{...}` , objetos de recurso de vídeo com `url` , ou matrizes destes valores. O endereço relativo é analisado pelo motor de acordo com a fonte atual do corpo. As regras para retornar apenas um endereço pode ser seguido.

Quando existem vários endereços de reprodução no mesmo conjunto na mesma linha, deixe `contentItems` . Exemplo: JavaScript Expressão, regras completas JSON Médio `contentItems` O valor é uma string.

```json
{
  "contentItems": "@js:[{url: 'https://video.example/ep1-720.mp4', qualityHeight: 720}, {url: 'https://video.example/ep1-1080.mp4', qualityHeight: 1080}]"
}
```

- `qualityHeight` é o inteiro positivo de cada recurso de vídeo em pixels. O cliente exibe `720` , `1080` como `720P` , `1080P` . Use a resolução realmente fornecida pelo site.
- O primeiro dos arrays é o endereço de reprodução padrão. O cliente mais antigo que já suporta o array de recursos de vídeo irá ler o primeiro, de acordo com o qual você pode organizar um endereço padrão melhor compatível.
- Cada endereço carrega o seu próprio. `headers` ( `format` ) `variant` ou `transform` . Se disponível `variant` , a mesma versão de mídia do mesmo conjunto deve ser assinado com um sinal estável URL A marcação também continuará a ser usado quando atualizado.
- Multi-linhas podem ser usadas para mudar para um diretório de playbook autônomo. Resoluções diferentes do mesmo conjunto são retornadas a partir de `contentItems` , e seções, linhas e campos de regra de nível superior podem seguir a configuração.
- Um único endereço de HLS Master pode ser devolvido e a faixa interna pode ser lida pelo jogador. Se vários slots tiverem endereços separados, use o array de recursos. Você pode selecionar o slot de endereços primeiro, e o endereço selecionado é HLS Master antes de escolher a faixa interna.

### Recursos fotográficos

`searchCover` , `discoverCover` , `chapterCover` e quadrinhos `contentItems` compartilharam formatos básicos de objetos de imagem, todos suportando:

- Geral URL ;
- `{url, headers}` Chefe do pedido independente;
- `{url, headers, transform: {type: "aes", ...}}` Nativo AES ;
- `{url, headers, transform: {type: "js", handler, args}}` Nomeado JS.

O campo de capa só toma o primeiro recurso de imagem válido no resultado da regra; os quadrinhos `contentItems` preservam todos os recursos e sequências de imagens. Veja o formato completo [Pedido de fotografia, AES Descriptografar e chamar JS](06-images-and-transforms.md)。

## Pontos de sucessão do campo

- `chapterUrl == ""` não é um erro: o diretório defaults os detalhes do trabalho.
- `contentUrl == ""` não é um erro: o texto herda implicitamente o endereço do capítulo.
- `result` das regras de endereço refere-se ao endereço a montante do processo atual; `result` das regras de descolagem refere-se à resposta atual ou ao valor atualmente selecionado.
