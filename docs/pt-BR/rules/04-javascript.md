# JavaScript

O JavaScript é usado para cálculos, endereços dinâmicos, assinaturas, números inteiros de dados e bytes personalizados que não podem ser expressos pelo seletor. A extremidade móvel atual usa o script de regras em execução do QuickJS.

## Básico

```javascript
@js:
(() => {
  return result.trim();
})()
```

Código do passo:

```javascript
@js:
(async () => {
  const values = await css(result, ".item@text");
  return values;
})()
```

As regras do JS podem ser devolvidas:

- `string` / `number` / `boolean`
- `null`
- JSON Objecto
- Array (inclui os valores acima)
- Promessa, incluindo resultados de `async` IIFE

Campos de endereços (incluindo endereços de `recommendUrl` e `recommendFeed.nextRequest` JS) só aceitam URL strings, objetos solicitados, ou `null` . Verificou-se que `discoverUrl` JS pode retornar strings, listas ou objetos solicitados. Comic `contentItems` retorna imagens URL ou objetos estruturados por página. O quadro de desenho alternativo na mesma página está na matriz `lines` de objetos na mesma página e é apresentado na íntegra.[Linhas e desenhos de imagens em quadrinhos](06-images-and-transforms.md#manga-image-lines). Vídeo `contentItems` pode retornar URL ou[Objetos de recursos de vídeo e seus arrays](01-fields.md#video-resources)。

## Manter Variáveis Globais

As seguintes variáveis são atualizadas antes de cada implementação:

| Variáveis | Significado |
| --- | --- |
| `result` | Entrada atual. A regra do endereço geralmente é um resultado a montante; a regra de aceitação é a resposta atual ou o valor atual da cadeia. |
| `lastResult` | Resultados da fase a montante. Por exemplo, o texto do corpo pode ser analisado para preservar a entrada do capítulo. |
| `baseUrl` | Página atual endereço completo. |
| `host` | Artigo `host` . |
| `page` | Número da página atual, começando com 1. |
| `pageSize` | Tamanho atual da página no contexto. |
| `cookie` | Regra Contexto de cookies. |
| `keyword` | Procurar palavras; o estágio não- pesquisa é geralmente uma string vazia. |

Nota:

- JS `keyword` , `page` , `result` , no `$keyword` , `$page` , `$result` .
- Não se auto-cobrir essas reservas como um estado global permanente, e eles serão atualizados antes da próxima implementação.
- O tipo `result` depende da localização da execução, que pode ser uma string, JSON , array ou bytes array. Se você precisar usar `Array.isArray(result)` ou `typeof result` primeiro.

## Cadeia JS e independência JS

### JS acorrentado: Execução Valor a Valor

```javascript
img@data-src@js:({ url: result, headers: { Referer: host } })
```

CSS Primeiro obter uma foto URL lista, JS executa cada URL uma vez, cada vez `result` é uma única string.

### JS independente: Lista de auto-aquisição

```javascript
@js:
(async () => {
  const urls = await css(result, "img@data-src");
  return urls.map(url => ({ url }));
})()
```

Neste ponto, JS executa apenas uma vez, `result` é toda a resposta da página atual.

### JS continua a analisar após

A versão antiga das regras permite a adição de JSONPath , CSS ou XPath após JS. A nova versão também mantém esta implementação multi-estágio:

```javascript
@js:
const jsonText = decodePayload(result);
jsonText
@json:$..url
```

Este não é um `@json:` como JavaScript. O motor vai começar com o JS na frente, em seguida, o valor de retorno.
Próxima etapa `result` . JS deve, portanto, retornar a string, objeto ou lista que o sucessor pode ler.

## Selector API

```javascript
const titles = await css(result, ".title@text");
const links = await xpath(result, "//a/@href");
const names = await jsonpath(result, "$.data.items[*].name");
```

| API | Recuar |
| --- | --- |
| `css(input, rule)` | `Promise<Array<string>>` |
| `xpath(input, rule)` | `Promise<Array<string>>` |
| `jsonpath(input, rule)` | `Promise<Array<string>>` |

Estes APIs são walky e devem ser `await` . Erro:

```javascript
const title = css(result, ".title@text").join("");
```

Correctamente:

```javascript
const title = (await css(result, ".title@text")).join("");
```

## HTTP API

```javascript
const text = await http.get("/api/data");
const text2 = await http.post("/api/search", {q: keyword}, {Referer: host});
const response = await http.request({
  url: "/api/data",
  method: "GET",
  headers: {Referer: host},
  encoding: "gbk"
});
const bytes = await httpByte("/binary/file", {Referer: host});
```

API para valores de retorno detalhados [Endereços e Pedidos](02-address-and-request.md#javascript-requests)。

## `loadJs`

`loadJs` é realizada uma vez na inicialização de uma sessão de aplicação de regras, adequada para funções públicas:

```json
"loadJs": "function normalizeTitle(value) {\n  return String(value).replace(/\\s+/g, ' ').trim();\n}\nfunction buildSign(value) {\n  return CryptoJS.MD5(value).toString();\n}"
```

Outros campos são chamados diretamente:

```javascript
@js:normalizeTitle(result)
```

Concordaram em:

- `loadJs` define apenas funções e constantes necessárias e não envia solicitações relacionadas à página atual na fase de inicialização.
- Variáveis globais compartilhadas só são visíveis no mesmo fluxo/sessão de regras visíveis, e regras diferentes não compartilham objetos globais JS.
- Pesquisas, descobertas e detalhes do trabalho cada um tem uma sessão gerenciada; o catálogo do trabalho e o corpo do trabalho compartilham o mesmo fluxo de trabalho.
- A sessão é liberada após o afastamento do processo correspondente e não pode ser considerada uma base de dados permanente.

## CryptoJS

Estão disponíveis duas opções:

```json
"useCryptoJS": true
```

ou use `CryptoJS` diretamente nas regras. Uso comum:

```javascript
const md5 = CryptoJS.MD5(result).toString();
const sha256 = CryptoJS.SHA256(result).toString();
const base64 = CryptoJS.enc.Base64.stringify(CryptoJS.enc.Utf8.parse(result));
```

Padrão AES - CBC / ECB para decodificação de imagens em quadrinhos, não recomenda a transmissão manual de um grande número de bytes através da ponte em JS, por favor use [Transformação original da imagem AES](06-images-and-transforms.md#aes-images)。

## Processador de imagem JS

Este é um acordo especial de troca de bytes para imagens, não um selecionador comum JS. Define uma função nomeada em `loadJs` :

```javascript
function decodeImage(context) {
  const bytes = new Uint8Array(context.bytes);
  // 按站点算法修改 bytes
  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

`contentItems` devolve apenas nomes de funções e parâmetros:

```javascript
img@data-src@js:({
  url: result,
  transform: {
    type: "js",
    handler: "decodeImage",
    args: {version: 1}
  }
})
```

Vemo-nos no fim do acordo. [Nome JavaScript Transformação de Imagem](06-images-and-transforms.md#named-javascript-image-transforms)。

## Restrições de segurança e de recursos

- O JS padrão executa cerca de 5 segundos de horas extras. A execução será terminada após o tempo decorrido e não continuará em execução em segundo plano.
- Há um limite superior no número de chamadas de memória, pilhas, pontes e promessas incompletas.
- Não é fornecida nenhuma capacidade de leitura do sistema.
- Importações de relativos, absolutos, `file:` , HTTP / HTTPS e módulos externos dinâmicos são proibidos.
- Não confie em um timer ou sair da tarefa atual Promise backstage.

## Erros comuns do JS

### `ReferenceError: content is not defined`

As variáveis são válidas apenas em blocos onde são declaradas:

```javascript
// 错误
if (title) {
  let content = await css(result, "a@href");
}
return content;
```

```javascript
// 正确
let content;
if (title) {
  content = await css(result, "a@href");
} else {
  content = await css(result, "html");
}
return content;
```

### `TypeError: not a function`

Normalmente:

- `await css(...)` ;
- Funções de chamadas não definidas em `loadJs` ;
- Considere os bytes retornados por `httpByte` como objetos de `{bytes: ...}` .

### `Unexpected token '<'`

O código fonte JS não é geralmente `<` , mas a resposta HTML é transmitida para `JSON.parse` . Verifique primeiro se HTTP está em um estado, qual é a resposta e se a página validada/logged-in é redirecionada.
