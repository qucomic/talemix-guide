# Imagens e transformações

`discoverCover` , `searchCover` , `chapterCover` e quadrinhos `contentItems` usam o mesmo conjunto de protocolos de recursos fotográficos. Eles podem retornar às imagens normais URL ou aos recursos de imagens estruturadas. Os recursos estruturados serão mostrados separadamente por "endereço fotográfico", "cabeçalho independente da imagem" e "Bytes após o download".

## Número de campos e resultados aplicados

| Campos | Utilização dos Resultados |
| --- | --- |
| `discoverCover` | O primeiro recurso de foto eficaz para descobrir um trabalho neste momento |
| `searchCover` | O primeiro recurso de foto válido da pesquisa atual por obras |
| `chapterCover` | Primeiro recurso de imagem válido para o capítulo atual |
| Quadrinhos `contentItems` | Todos os recursos foto, retorno na ordem de acordo com a regra |

Todos os quatro campos suportaram os seguintes cinco formulários:

1. Corrente URL normal;
2. `{url, headers}`；
3. `{url, headers, transform: {type: "base64", ...}}`；
4. `{url, headers, transform: {type: "aes", ...}}`；
5. `{url, headers, transform: {type: "js", handler, args}}`。

Regras de cadeia (por exemplo, `img@src@js:...` ) serão executadas separadamente para cada resultado selecionado JavaScript # Então, um deles `result` É único. URL . O campo de capa, em última análise, leva o primeiro objeto válido, e o texto em quadrinhos mantém todos os objetos.

## Capa Esquerda/ Direita

Adicionando suporte adicional ao cliente permitirá que um retorne com `discoverCover` , `searchCover` , `chapterCover`
`{"compose": [左图, 右图]}` objetos. O array é fixado a duas posições, cada uma recebendo uma imagem URL ,
Incluindo independência `headers` / `transform` . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . `null` relativo. URL separado
Processando com o endereço de resposta atual. O array normal ainda usa a semântica de capa original do valor, e a lista de quadrinhos é inalterada.

```json
{
  "discoverCover": "@js:(async () => { const [left, right] = await Promise.all([css(result, '.left-team img@data-src'), css(result, '.right-team img@data-src')]); return {compose: [left[0] || null, right[0] || null]}; })()"
}
```

A síntese local do cliente é transparente PNG , com iguais da esquerda para a direita e iguais mostrados em pleno e espaço. Centrado quando o carregamento em um único lado falhou
Mostrar outro, ambos falhando com o gráfico original. A coleção e o histórico salvam a descrição completa dos recursos de ambos.
As imagens são usadas separadamente para caches existentes; os processos de download que suportam capas offline são salvos para sintetizar PNG .
Um novo cliente alcançado pela capa do grupo não é suportado pela versão antiga.

## Processos

1. Os campos de imagem extraem imagens do nó de trabalho atual, do nó de capítulo ou da resposta de texto URL .
2. Alinha a correspondente página de resposta URL ao campo atual.
3. Aplicar `headers` para baixar bytes originais usando um objeto de imagem.
4. Os downloads são processados explicitamente por **binário** e não são codificados para UTF -8/ GBK texto.
5. Aplicação `transform` : Não tratado, Base Nativa64, Nativo AES ou chamado JS.
6. Decodificar e mostrar os bytes do manipulador como uma imagem.

Esta ordem é importante. Bytes criptografados são binários aleatórios. Se você decodificado por GBK ou UTF -8 antes de AES, haverá `Bad GBK encoding 0x...` ou dano de dados.

## Cache de Resultado do Processo

A resposta original precisa ser baixada e o processamento do Base64, AES ou chamado JS é executado quando uma imagem com `transform` é mostrada pela primeira vez. O byte final de uma imagem bem- sucedida vai para o cache de memória compartilhada e o cache de disco de fotos, de modo que páginas, páginas de pesquisa, páginas detalhadas, capa de capítulo e páginas de leitura de quadrinhos podem ser usadas novamente, sem baixar o código novamente como resultado da mudança de páginas.

As teclas de cache contêm ID de regras, tempo de mudança de regras, conteúdo de `loadJs` e recursos fotográficos completos ( URL , cabeçalhos, transformadas e args). As alterações nas regras ou processos usarão automaticamente as novas chaves de cache. O resultado do processamento falhado não será armazenado em cache, e o clique no retry será reexpedido. O "Clean Picture Cache" e "Limpar Todos os caches" no aplicativo limpará este cache final da imagem simultaneamente.

## Normal

```json
"contentItems": ".content-img@src"
```

CSS O resultado final de `contentItems` é uma lista de imagens quando você retornar mais de `src` .

A capa é da mesma forma:

```json
"discoverCover": ".cover@src",
"searchCover": ".cover@src",
"chapterCover": ".chapter-cover@src"
```

## Cabeçalho de Pedido de Independência de Fotos

** Recomendado: Objeto estruturado**

```javascript
.manga-img@src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  }
})
```

A cadeia JS foi executada separadamente para cada `src` , altura em que `result` foi uma única URL .

Formato do objeto:

```javascript
{
  url: "https://img.example.com/1.webp",
  headers: {
    Referer: "https://www.example.com/"
  }
}
```

** Compatibilidade com versões antigas: sufixo de cordas `@headers`**

```javascript
img@src@js:
result + "@headers" + JSON.stringify({
  "Referer": host,
  "User-Agent": "Mozilla/5.0 ..."
})
```

A nova regra não recomenda o acordo de string novamente, uma vez que o objeto é mais fácil de validar e expandir.

O mesmo objeto pode ser usado diretamente na capa. Por exemplo, pesquisar na capa requer um Referer independente:

```javascript
.cover@data-src@js:
({
  url: result,
  headers: { Referer: host }
})
```

## Decodificação da base nativa64 (recomendada)

Se o respondedor retornado do endereço da foto não era o binário da foto, mas não
`data:image/...;base64,` prefixo Base64 texto, use original `base64`
Converter. Ele decodifica diretamente no nível Dardo, não começa QJS e não passa toda a imagem através da ponte JS:

```javascript
$.id@js:
({
  url: `https://c2.2thewash.com/comic/${result}/cover.jpg`,
  headers: {
    "Referer": host
  },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

O texto do desenho é escrito da mesma forma:

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: { "Referer": host },
  transform: {
    type: "base64",
    outputMime: "image/jpeg"
  }
})
```

`base64` ignorará os caracteres em branco no texto de resposta e aceitará os dados Base64 completos
URL . `outputMime` pode ser omitido, em que ponto a aplicação dará prioridade a MIME dos dados URL , seguido por um formato decodificado foto byte reconhecimento .

Não escreva `decodeBase64Image` nomes para este recurso novamente. O nome JS é adequado para um algoritmo de byte personalizado, que simplesmente Base64 decodifica com ele irá produzir serialização óbvia e custos de memória.

<a name="aes-images"></a>
## Original AES Descriptografar (recomendado)

Padrão AES - CBC / ECB não requer CryptoJS e `httpByte` .

```javascript
.content-img@data-r-src@js:
({
  url: result,
  headers: {
    "Referer": host,
    "User-Agent": "Mozilla/5.0 ..."
  },
  transform: {
    type: "aes",
    mode: "cbc",
    key: "mysecret789",
    iv: "mysecret789",
    keyEncoding: "utf8",
    ivEncoding: "utf8",
    padding: "pkcs7",
    outputMime: "image/webp"
  }
})
```

### AES Parâmetros

| Parâmetros | Permitir valores | Anotações |
| --- | --- | --- |
| `type` | `aes` | Preencher |
| `mode` | `cbc` / `ecb` | Padrão `cbc` |
| `key` | String | Para ser preenchido, decodificado deve ser 16, 24 ou 32 bytes |
| `iv` | String | CBC deve ser preenchido e decodificado para 16 bytes; ECB pode ser omitido |
| `keyEncoding` | `utf8` / `hex` / `base64` | Padrão `utf8` |
| `ivEncoding` | `utf8` / `hex` / `base64` | Seguir por Omissão `keyEncoding` |
| `padding` | `pkcs7` / `none` | Padrão `pkcs7` |
| `outputMime` | String MIME | Recomendado para escrita explícita `image/webp` , `image/jpeg` ou `image/png` |

Nota:

- O comprimento do texto deve ser um múltiplo de AES tamanho do bloco (16 bytes).
- `pkcs7` valida e apaga o fim do pedding; erros keep/iv são frequentemente mostrados como pedding é inválido ou desclassificado e não é uma imagem.
- Não torne a string secreta primeiro, e não deixe o JS voltar ao texto.

### Toda a lista de geração JS de objetos de imagens

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-r-src");
  return urls.map(url => ({
    url,
    headers: { Referer: host },
    transform: {
      type: "aes",
      mode: "cbc",
      key: "mysecret789",
      iv: "mysecret789",
      padding: "pkcs7",
      outputMime: "image/webp"
    }
  }));
})()
```

<a name="named-javascript-image-transforms"></a>
## Nome JavaScript Transformação de Imagem

Use somente quando AES nativos não podem ser usados para expressar algoritmos de site, como bytes, fatias de versão, XOR ou múltiplos estágios.

### 1. Defina uma função de nome em `loadJs`

```javascript
function decodeMangaImage(context) {
  const bytes = new Uint8Array(context.bytes);
  const key = context.args.xorKey;

  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = bytes[i] ^ key;
  }

  return {
    bytes: Array.from(bytes),
    mimeType: "image/webp"
  };
}
```

### 2. Nome da função de referência do campo da imagem

```javascript
.content-img@data-src@js:
({
  url: result,
  headers: { Referer: host },
  transform: {
    type: "js",
    handler: "decodeMangaImage",
    args: { xorKey: 23 }
  }
})
```

`handler` deve ser um identificador JavaScript válido e uma função deve ser encontrada em `globalThis` . Um código fonte JS inteiro não pode ser escrito em `handler` .

O mesmo objeto `transform` pode ser devolvido por `discoverCover` , `searchCover` ou `chapterCover` , sem a necessidade de outra sintaxe de cobertura.

### `context` Parâmetros

| Campos | Sumário |
| --- | --- |
| `context.url` | A imagem atual é absoluta URL |
| `context.bytes` | Aplicar os bytes originais baixados |
| `context.response.status` | HTTP Código do Estado |
| `context.response.url` | Resposta final URL |
| `context.response.headers` | Responder objeto de cabeçalho |
| `context.response.mimeType` | Resposta MIME , provavelmente `null` ou não precisa |
| `context.args` | JSON Argumentos em `transform.args` |

a função retorna:

- `Array<number>` , cada número deve ser 0,255;
- `Uint8Array`；
- Dados URL , p. ex. `data:image/webp;base64,...` ;
- `{bytes, mimeType}` ou `{data, mimeType}` .

** Recomenda volta `{bytes: Array.from(bytes), mimeType: "image/webp"}` .

O processador de imagem de nome não precisa chamar `httpByte` . Solicitações de rede, cabeçalhos de solicitação, transferências binárias, falha na tentativa e caches são processados pela aplicação.

### Sessões e acordos de durabilidade

- `handler` deve ser definido na regra `loadJs` , não só em uma busca ou descoberta temporária do JS.
- A configuração dinâmica necessária para o processamento deve ser escrita em `transform.args` , ao invés de depender de variáveis globais que são escritas temporariamente na fase de busca/descoberta.
- O nome da imagem JS usa uma sessão exclusiva de fotos, que não repete a sessão de descoberta, pesquisa, detalhes ou resolução de texto; o interruptor de página não libera uma sessão de fotos funcionando com antecedência.
- A coleção salva URL completos, cabeças e transforma; a coleção antiga ainda é legível apenas quando URL.
- Recria a sessão para garantir que apenas o manipulador de `loadJs` e o durável `transform.args` estão disponíveis, e que o estado global temporário do processo anterior não é garantido.

## Erro nas palavras cruzadas

### Ortografia da corda "Second JS" em `contentItems`

```javascript
// 不推荐/不是结构化图片协议
return `${url}@js:(async () => { ... })()`;
```

deve ler `{url, transform}` objetos.

### Incompreensão incorreta `httpByte` Valor de retorno

```javascript
// 错误：httpByte 直接返回字节数组，不是 {bytes: ...}
const res = await httpByte(result);
const bytes = new Uint8Array(res.bytes);
```

```javascript
// API 本身的正确类型，但图片变换仍建议用 transform
const bytes = new Uint8Array(await httpByte(result));
```

### `Bad GBK encoding 0x...`

Isso significa que o binário criptografado está decodificado erroneamente como texto. Imagens estruturadas `transform` A resposta binária é obrigatória, então confirme:

- `contentType` é `0` / `manga` ;
- `contentItems` realmente retorna `{url, transform}` em vez do resultado do stringing do objeto;
- Aplicar re-compilado/reiniciado, usando novos códigos contendo pedidos binários.

## Depurar a ordem de recomendações para AES

1. Salva um arquivo secreto original retornado pelo servidor primeiro.
2. Descriptografar com a mesma chave/ iv/mode/padding na ferramenta de desktop para confirmar que ela pode ser válida PNG / JPEG /WebP.
3. `utf8` , `hex` ou `base64` de acordo com a chave/iv expressão real.
4. Verifique se as solicitações de fotos requerem Referência/Agente-Usuário/Cookie.
5. Finalmente verifique `outputMime` . MIME erros não costumam alterar bytes de descriptografia, mas afetam decodificação e caches.

<a name="manga-image-lines"></a>
## Linhas e desenhos de imagens em quadrinhos

Cada um dos quadrinhos `contentItems` ainda corresponde a uma página. A mesma página pode gravar a imagem padrão no topo da página.
`line` e fornecer outras linhas em `lines` . Não são usadas imagens padrão declaradas para `line`
`default` . Imagens normais URL e objetos de um único recurso continuam a ser válidos.

```json
{
  "url": "https://cdn1.example.org/photos/123/01.jpg",
  "line": "cdn1",
  "headers": {"Referer": "https://example.org/"},
  "lines": [
    {"line": "cdn2", "url": "https://cdn2.example.org/photos/123/01.jpg"},
    {"line": "cdn3", "url": "https://cdn3.example.org/photos/123/01.jpg"},
    {"line": "cdn4", "url": "https://cdn4.example.org/photos/123/01.jpg"}
  ]
}
```

Os recursos de backup são analisados separadamente por URL . O padrão `headers` ou `transform` seguirá a configuração correspondente do mapa padrão.
`"headers": {}` Limpar a cabeça do pedido de sucessão, `"transform": null` Limpar a imagem da herança.
A mesma página usa um ID de linha única. O lado móvel fornece "mais" no canto superior direito da página de leitura.

Se a linha corresponde a desenhos diferentes, então você pode configurar `mangaQualityLines` no topo das regras:

```json
{
  "mangaQualityLines": {
    "smooth": ["low-primary", "low-backup"],
    "clear": ["high-primary", "high-backup"]
  }
}
```

O array usa o valor `line` do recurso, por ordem de prioridade por página de pedidos. Falta o recurso para o slot selecionado ou
Quando tudo falha, a página retorna à imagem padrão. Somente a configuração `lines` é necessária para fornecer espelhos para a mesma imagem.
Os downloads offline usam o recurso padrão por página.
