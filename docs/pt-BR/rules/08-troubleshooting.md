# Solução de problemas

O erro da regra deve ser verificado na fase de implementação, em vez de ser repetidamente re-escolhido quando “falha de carregar” é observado. Uma cadeia de dados é geralmente:

```text
地址评估 → HTTP/WebView 请求 → 响应解码 → 列表选择 → 字段取值 → 分页/下一阶段
```

## Cinco testes primeiro.

1. `host` é puro URL, não a ligação Markdown.
2. A solicitação de endereço chega eventualmente à página esperada e é redirecionada para login, autenticação ou 404 páginas.
3. `*List` Se encontrar ou não nós.
4. Num único nó, `*Name` e `*Result` não estão vazios. Os motores irão descartar nomes ou itens de URL que estão vazios.
5. Se um relativo URL deve ser relativo à página atual, em vez de uma simples string soletrada `host` .

## Classificação encontrada exibindo código fonte JS ou `${theme.name}`

A razão é geralmente `discoverUrl` para não entrar primeiro no JS aplicação, ou as regras não realmente começar com `@js:` .

Inspecção:

- Se existe apenas uma lacuna antes de `@js:` ;
- Se está escrito incorretamente como `@js` / `@JS ` / impressão em ângulo completo;
- JS finalmente retorna `频道::分类::URL` string or list;
- Se `theme` está sendo usado erroneamente em uma string.

A ordem atual de classificação é: `@@DiscoverRule:` → no início `@js:` → legado `::` .

## `FormatException: Unexpected character ... (async() => {`

Isso significa que o código fonte JavaScript é enviado para o solucionador JSON em vez do tempo de execução do JS.

Causas comuns:

- Os campos não suportam JS, mas simplesmente liberam o código fonte JS;
- Deve ser escrito em `@js:` sem um prefixo.
- O chamador novamente stringes/resolve o objeto para o qual o JS retornou.

## `Converting object to an encodable object failed: Instance of 'Element'`

Significa que HTML , `Element` objetos são enviados diretamente para o limite JSON. Cruzando o limite JS deve passar strings, arrays ou JSON objetos sem o Dart/ HTML DOM objetos.

Utilização prioritária:

```javascript
const html = (await css(result, "article@outerHtml"))[0];
```

ou antes de JS `@text` / `@html` / `@outerHtml` / `@href` Transforma um nó em uma string.

## `ReferenceError: 'xxx' is not defined`

Verifique primeiro o domínio JS:

```javascript
if (condition) {
  let content = "...";
}
return content; // content 在这里不存在
```

Move a declaração variável para fora de `if` . Se uma função não existe, verifique se `loadJs` é inicializado com sucesso e que o nome da função é consistente.

## `TypeError: not a function`

Causas comuns:

- Esqueça `await css(...)` , chame Promessa `.join()` / `.map()` ;
- Chamar a função não definida de `loadJs`;
- Considere os arrays retornados por `httpByte` como objetos de `{bytes}` ;
- `result` da cadeia JS é uma única string, para a qual apenas funções de negócio baseadas em array são chamadas.

## `SyntaxError: unexpected token '<'`

Frequentemente:

```javascript
JSON.parse(result)
```

No entanto, `result` é realmente a página / entrada errado no início de `<!DOCTYPE html>` . Verificando pedidos URL , HTTP , Cookie, Referer, User-Agent e `fetchMode` .

## HTTP 404, está na morada. `%40js%3A...`.

Isto significa que um parágrafo inteiro `@js:` é usado como uma corda URL e é codificado URL .

Inspecção:

- JS é escrito no campo endereço (por exemplo) `contentNextUrl` ) em vez do campo atributo normal;
- Se realmente começa com `@js:` ;
- Usar ou não a nova versão do motor de regras que já suporta o endereço JS.

## A lista não corresponde, mas a versão antiga corresponde.

Por exemplo:

```text
.newbook_list&&.articlegeneral
```

Suporte atual para `&&` combinado. Se não houver resultado:

1. Verifica se a resposta atual realmente contém ambos os nós.
2. Verifica se você obtém uma página de desktop e as regras são um seletor de versão móvel, ou vice-versa.
3. Verifique Usuário-Agente, Cookie e final URL .
4. Testado separadamente `.newbook_list` e `.articlegeneral` .

## Existem nós de lista, mas a página ainda diz sem conteúdo

A lista de obras requer `name` e `result` para ser eficaz ao mesmo tempo; o capítulo requer `chapterName` , e `chapterResult` ou `chapterPayload` tem pelo menos uma validade.

Ensaio único:

```text
searchList -> 应有 N 个节点
对第一个节点执行 searchName -> 非空
对第一个节点执行 searchResult -> 非空
```

A lista é a mesma.

## `chapterUrl` Não resta nenhum capítulo.

`chapterUrl` Se você deixar um espaço, normalmente você herdará os detalhes de seu trabalho.

- `searchResult` / `discoverResult` não aponta para a página de índice;
- `chapterList` é a estrutura da página errada;
- O Capítulo API ou outro URL, em que é exigido `chapterUrl`;
- Página requer WebView renderização ou sessões de login.

## A página de pastas está sempre carregada

O diretório continuará enquanto `chapterNextUrl` retornar o novo URL sem visitas. Se um modelo `$page` puro é usado, o servidor retorna uma página duplicada para números super-grandes, URL tem sido diferente e o motor não pode ser julgado para ser mais de URL.

Sugere um link real da página para a próxima página:

```json
"chapterNextUrl": ".next@href"
```

A última página não pára naturalmente em `.next` .

## `paginationCycle`

O método + URL + corpo é exatamente o mesmo que a página solicitada. Verifica se `$page` está realmente envolvido em URL / cálculo do corpo, ou se o seletor de página seguinte está errado sobre o link da página atual.

## Pedido de tempo limite, retorno detalhes página mais bem sucedido

O timeout é uma requisição falhada, não um erro gramatical baseado em regras. Clicar em páginas e detalhes deve usar a mesma sessão de regras e o provedor de conteúdo de capítulo retrátil.

O autor da regra deve ainda examinar:

- b) Se o local é limitado em velocidade;
- Se o Referer/Cookie/User-Agent é retido na solicitação do cross-chapter;
- JS não tem ciclo de espera ou ilimitado por mais de cinco segundos.

## Espectro Chinês

As discrepâncias ocorreram durante a fase de decodificação da resposta, não relacionadas a CSS / XPath .

Ordem de tratamento:

1. Verifica HTTP `Content-Type` charset.
2. Verificar HTML `<meta charset="gbk">` ou XML Codificação.
3. Escreva explicitamente `responseEncoding: "gbk"` na solicitação estruturada.
4. Se a palavra de busca também é GBK , escreva `requestEncoding: "gbk"` .

Não basta escrever o legado `encoding: "gbk"`, mas assumir que a resposta deve ser decodificada por GBK; é um código de solicitação aliases.

## A Imagem Mostrar o Carregamento Falhou

Três níveis de inspecção:

1. URL Extrato: `contentItems` Retornar corretamente URL ou `{url,...}` .
2. Pedido de foto: Se Referer, Usuário-Agente, Cookie, HTTP é necessário ou não.
3. Processamento/ Descodificação: Se os bytes normais são realmente imagens; Se AES chave/ iv/ Modo/ preenchimento está correto; Se o nome JS retorna bytes válidos e MIME .

### `Bad GBK encoding 0x...`

Este não é um erro gramatical de AES , mas o texto secreto entra no texto decodificado antes da descriptografia. Depois de usar estruturado `{url, transform}` , o solucionador de imagem solicita uma resposta binária. Veja verificação completa. [Pedido e alteração da imagem](06-images-and-transforms.md)。

### AES não pode ser mostrado após

- Chave UTF -8 texto ou hex/base64?
- Chave decodificada 16/24/32 bytes?
- CBC IV é 16 bytes?
- Estação PKCS7 ou nada?
- O texto secreto contém um head/prefix personalizado que precisa ser excluído? Se ele precisa ser tratado antes da definição ser definida, ele deve ser chamado de JS.

## WebView Não suportado POST / corpo

Esta é uma restrição clara, não um problema de rede. `fetchMode: webview` só suporta GET navegação. Se uma pesquisa deve ser POST , ele precisa:

- Substituir toda a regra por `fetchMode: http` e atender o site através de HTTP Cookie / solicitar cabeçalho; ou
- Use o site GET para procurar acesso.

Não use `@webview:` para tentar mudar um único endereço, o prefixo não é suportado.

## Como julgar se é uma regra ou uma estação?

- O mesmo URL não pode ser acessado sob o atual Usuário-Agente/Cookie: enderece primeiro o site/rede/certificação.
- A solicitação foi bem-sucedida e a resposta foi direcionada, mas `*List` estava vazia: a seleção é uma questão.
- `*List` possui elementos, mas todos os itens foram descartados: `*Name` ou `*Result` .
- Toda a seção do endereço é o JS ou `%40js` : a fase de avaliação do endereço é problemática.
- JS stock track points to `analyzer.js` : Ver JS linha número, campo, Promessa e tipo de retorno.
- A imagem URL é acessível, mas a imagem decodificada falhou: verifique se ela está criptografada, HTML falha-safe chain response ou MIME erro.
