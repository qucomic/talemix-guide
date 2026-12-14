# Endereços e requisições

As regras de endereço são usadas em `searchUrl` , `searchNextUrl` , `recommendUrl` , `discoverNextUrl` , `chapterUrl` , `contentUrl` e parte da quebra de página. Sua tarefa não é apenas retornar a um URL , mas também descrever método, cabeçalhos, corpo e código.

## Modelos URL normais

O endereço mais simples é uma string:

```text
/search?q=$keyword&page=$page
```

Variáveis de modelo suportadas:

| Recomendado | Compatibilidade | Significado |
| --- | --- | --- |
| `$keyword` | `${keyword}`、`{{key}}`、`searchKey` | Procurar Palavras |
| `$page` | `${page}`、`{{page}}`、`searchPage` | Número da página atual, começando com 1 |
| `$pageSize` | `${pageSize}` | Contexto do tamanho da página, o fluxo de regras atual geralmente é 20 |
| `$result` | `${result}` | Resultados a montante, por exemplo, pormenores ou endereços de capítulos |
| `$lastResult` | `${lastResult}` | Modelo de endereço corresponde aos resultados a montante |
| `$host` | `${host}`、`{{host}}` | Artigo `host`o |
| `$baseUrl` | `${baseUrl}` | Endereço da página atual |

O modelo é substituído apenas uma vez. Se `keyword` for uma string `$page` , não será substituído como uma variável de número de página.

### Relativo URL

```text
../page/2.html
/book/123
//cdn.example.com/cover.jpg
```

- `/book/123` a analisar o nome de domínio actual.
- `../page/2.html` Analisado em relação ao diretório da página atual.
- `//cdn...` é o endereço relativo do protocolo, e os recursos fotográficos serão unificados de acordo com HTTPS; o endereço da página sugere um texto completo de `https://` .

## Objeto Solicitado Estruturado

** Recomendado ** Recomendado para retornar ao objeto quando POST , cabeçalho ou código é necessário:

```javascript
@js:
(() => {
  return {
    url: "/api/search",
    method: "post",
    headers: {
      "Referer": host,
      "X-Requested-With": "XMLHttpRequest"
    },
    body: {
      keyword: keyword,
      page: page
    },
    requestEncoding: "utf-8",
    responseEncoding: "utf-8"
  };
})()
```

| Propriedades | Tipo | Anotações |
| --- | --- | --- |
| `url` | String | Será preenchido. Pode ser relativo URL . |
| `method` | String | Padrão `GET` , que é convertido para maiúsculas. |
| `headers` | Assunto | O valor da chave será convertido para uma string, e o nome do cabeçalho será tratado caso a caso. |
| `body` | Primavera/ Objecto/ Lista/ JSON | Corpo de solicitação. Strings são enviados por texto, outros valores são usados como JSON Conservação de dados. |
| `requestEncoding` | String | URL / Solicitar Codificação, Suporte UTFAnd ... GBK Série. |
| `encoding` | String | ** Versão antiga compatível **: `requestEncoding` pseudônimos, que não correspondem a um decodificador de resposta. |
| `responseEncoding` | String | Resposta forçada ao texto decodificado, por exemplo `gbk` . |
| `skip` | Bool | `true` indica que a solicitação atual foi significativamente ignorada. |

O texto JavaScript retornado URL ou objeto não deve mais ser substituído pelo modelo `$page` / `${keyword}`. O texto do modelo deve ser usado diretamente no JS para calcular:

```javascript
@js:`/search?q=${encodeURIComponent(keyword)}&page=${page}`
```

## Estático JSON Objeto solicitado

Não precisa de JavaScript ou escreva uma string de JSON no campo de endereço:

```json
{
  "url": "/api/search?q=${keyword}",
  "method": "post",
  "headers": {"Content-Type": "application/json"},
  "body": {"keyword": "${keyword}", "page": "${page}"}
}
```

A string no Static JSON será devolvida ao modelo de substituição do legado executivo; JS retorna o objeto.

## Ignorar o Pedido

Os seguintes valores de retorno criam uma "requisição de salto":

```javascript
@js:null
```

```javascript
@js:({ skip: true })
```

```javascript
@js:({ url: null })
```

Regra vazia `""` não significa exatamente o mesmo que retornar `null` : um campo em branco geralmente significa um endereço padrão usando o processo; uma regra visível `null` significa que um pedido não é enviado.

## GBK Pedidos e respostas

```javascript
@js:
({
  url: `/search.php?key=${keyword}`,
  method: "post",
  body: { searchkey: keyword },
  requestEncoding: "gbk",
  responseEncoding: "gbk"
})
```

- `requestEncoding: "gbk"` Para o parâmetro chinês URL e solicitar codificação.
- O corpo objeto abaixo de GBK será enviado por `application/x-www-form-urlencoded; charset=gbk` .
- `responseEncoding: "gbk"` é utilizado para responder à decodificação. Aplicações que não são preenchidas referem-se a HTTP charset, HTML / XML charset declaração, UTF - 8 validade, última tentativa GBK .
- ** A versão antiga `encoding: "gbk"` apenas mapeia o código de solicitação**. Se a resposta também deve ser GBK , escreva `responseEncoding` claramente.

<a name="webview-mode"></a>
## Modo WebView

Nível superior da regra:

```json
"fetchMode": "webview"
```

Este modo usa uma sessão de navegador visual para carregar a página e retornar à renderização HTMLThat 's o que eu preciso. JavaScript Rendering, Login Cookie ou Site Validation GET página.

Encadernação:

- Apenas GET navegação é suportada.
- Incapaz de criar a pasta %s: %s
- Não voltar sorrateiramente para HTTP quando WebView não pode expressar POST porque ele vai perder a sessão do navegador validado.
- Não escrever `@webview:`. O avaliador de endereço actual rejeita expressamente prefixos de `@webview:`, `@web:`, `@http:` e `@hetu:`.

## Cookie & sessão de login

- HTTP respondendo `Set-Cookie` entrará na sessão de regras.
- O Cookie é separado por regras, nomes de domínio, caminhos e Secure e não envia nomes de domínio não relacionados.
- WebView Sessões mantêm o navegador Cookie e o status de autenticação.
- O `http.*` no JS também passa pelo mesmo nível de solicitação controlado e não é uma rede inativa independente.

<a name="javascript-requests"></a>
## Pedido Central JS

```javascript
const text = await http.get("/api/list");
const posted = await http.post("/api/search", { q: keyword }, {
  "X-Requested-With": "XMLHttpRequest"
});
const response = await http.request({
  url: "/api/detail",
  method: "GET",
  headers: { "Referer": host },
  encoding: "gbk"
});
```

- `http(url)` / `http.get(...)` / `http.post(...)` / `http.put(...)` / `http.delete(...)` retorna o texto de resposta.
- `http.request(options)` retorna `{status, url, headers, body, bytes}` .
- O `httpByte(url, headers)` devolve arrays de byte. As regras padrão não o usam para processar imagens. A descriptografia da imagem deve ser usada [Transformação de Imagem Estruturada](06-images-and-transforms.md)。

## Erros comuns

- `url` Sem citação: `var url = https://...` não é legal JS e deve ser escrito `var url = "https://..."` .
- Faça com que o link Markdown seja URL : `[https://a.com](https://a.com)` não válido `host` ; apenas `https://a.com` deve ser mantido.
- Em JS `$keyword` : variável JS `keyword` , `$keyword` é apenas um modelo de endereço normal.
- O código de endereço. `@js:` Fonte URL : Isto geralmente indica que o campo não entra no processo de avaliação de endereço ou que o seletor de página está erroneamente escrito no campo de endereço.
