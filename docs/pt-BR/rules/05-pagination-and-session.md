# Paginação e sessões

As regras têm quatro páginas diferentes: uma quebra de pesquisa, uma quebra de descoberta, uma tabela de capítulo da página de conteúdo e uma quebra de página para a parte principal do mesmo capítulo. Eles não são exatamente o mesmo tipo de entrada, gatilho e condições de parada.

## Procurar Páginas

### Modo I: `searchUrl` Pegue o seu próprio `$page`

```json
"searchUrl": "/search?q=$keyword&page=$page"
```

`searchNextUrl` Se `searchUrl` contém `$page` ou `searchPage` , o motor irá reavaliar `searchUrl` quando o usuário solicita a próxima página.

### Modo 2: Pegue a próxima página da resposta atual

```json
"searchNextUrl": "a.next@href"
```

`searchNextUrl` Responde à página atual quando parece com a regra CSS / XPath / JSONPath / JS. O link relativo é `baseUrl` como a página de pesquisa atual:

```html
<a class="next" href="page-2.html">下一页</a>
```

A página atual é `https://example.com/search/index.html` e a próxima página é `https://example.com/search/page-2.html` .

Se o Selector devolver múltiplos valores, o motor só irá utilizar o primeiro URL não vazio. O Selector deverá atingir precisamente a página seguinte e não atingir ligações como a página anterior ao mesmo tempo.

O `@js:` de `searchNextUrl` pertence à regra de extração da página. O texto seguinte da página URL deve ser devolvido e o objeto solicitado não deve ser devolvido.

### Modo três: `searchNextUrl` é o modelo

```json
"searchNextUrl": "/search?q=$keyword&page=$page"
```

Quando não se parecer com um seletor, faça-o por um modelo de endereço.

## Quebra de página Discovery

A quebra de página foi encontrada para ser semelhante à página de pesquisa:

```text
分类::全部::/list/$page
```

```json
"discoverNextUrl": ".next@href"
```

- `discoverNextUrl` Vazio e atual Categoria URL Ham `$page` / `searchPage` / `{{page}}` , reavaliar a classificação na próxima página URL .
- `discoverNextUrl` é extraído da resposta encontrada atualmente quando a seleção é feita.
- A primeira página estruturada pedido pode ser POST , ea próxima página ainda pode ser convertido para GET com links da página.
- O `@js:` de `discoverNextUrl` deve devolver a string URL e não devolver o objeto solicitado.

## `@js:` Classes encontradas

`discoverUrl` Ao começar com `@js:` , você irá primeiro executar JS, em seguida, converter o valor de retorno em uma lista de categorias, e depois resolvê-lo por lgacy `::` :

```javascript
@js:
(() => {
  const categories = [
    ["玄幻", 1],
    ["都市", 2]
  ];
  return categories.map(item =>
    `分类::${item[0]}::/sort/${item[1]}_$page/`
  ).join("\n");
})()
```

Permitir o retorno:

- Uma única string;
- a) Uma lista aninhada de cadeias/objectos;
- a) Objeto estruturado do pedido (o valor solicitado será salvo como categoria);
- `null` indica que não há classificação.

O ato antigo errado é dividir o código fonte por `::` antes de executar JS. O classificador atual primeiro verifica `@@DiscoverRule:` , em seguida, começa com `@js:` , e por último deixa o texto legado.

## A nova edição encontrou cachoeiras, `@@DiscoverRule:` .

Gerar endereços de combinação com filtros de várias linhas:

```javascript
@js:
`${host}/booklist?${params.join("&")}`
@@DiscoverRule:
{
  "rules": [
    {
      "name": "分类",
      "key": "category",
      "option": "全部",
      "value": "0",
      "options": [
        {"option": "全部", "value": "0"},
        {"option": "漫画", "value": "1"}
      ]
    },
    {
      "name": "排序",
      "key": "sort",
      "option": "最新",
      "value": "new",
      "options": [
        {"option": "最新", "value": "new"},
        {"option": "热门", "value": "hot"}
      ]
    }
  ]
}
```

A expressão de endereço em cascata pode ser usada:

- `host` : Nome de domínio regulamentado;
- `rules` : `{name,key,option,value}` atualmente selecionados para cada linha;
- `values.筛选键` : Pressione `key` para ler o valor atualmente selecionado da linha, por exemplo.
  `values.area`、`values.year`；
- `params` : Lista de parâmetros como `key=value` .

Você também pode retornar uma cadeia de URL ou uma pessoa com um pedido de `url` / `headers` . A configuração da cachoeira de JSON é `rules` , também compatível com aliases `list` .

A expressão atual da queda de água pode usar um número de página dinâmico diretamente. A aplicação irá manter a expressão de quebra de página quando realmente enviar um pedido
Com base na página atual, as páginas de GET URL e POST corpo podem ser automaticamente virados sobre:

```javascript
`${host}/booklist?category=${values.category}&page=${page}`
```

As seguintes pausas de página são suportadas:

- `${page}`、`$page`、`{{page}}`、`searchPage`；
- `${page - 1}`、`${page + 1}`；
- `${page * 20}`、`${(page - 1) * 20}`；
- Algoritmos limitados também suportam números inteiros, braquetes e `+ - * / %` e não impõem JavaScript arbitrários.

Por exemplo, a interface POST JSON a partir de 0 e usando offsets:

```javascript
({
  url: `${host}${group.api}`,
  method: "post",
  headers: {"Content-Type": "application/json"},
  body: `{
    "channel": "${group.channel}",
    "genre": "${values.genre}",
    "page": ${page - 1},
    "offset": ${(page - 1) * 20},
    "limit": 20
  }`
})
```

`discoverNextUrl` quando deixado em branco, o aplicativo atual será usado desde que o pedido combinado contenha uma expressão de quebra de página
Grupos de agrupamento e filtragem geram uma solicitação completa para a próxima página. Se o site retorna o link seguinte respondendo, ou a página seguinte
Algoritmos não podem ser descritos na expressão de número de página e são preenchidos em `discoverNextUrl`; eles ainda têm maior prioridade quando não estão vazios.

### Filtro de Grupos

Quando os canais de primeiro nível, como filmes, programas de TV, animações, etc., precisarem de ser exibidos de forma independente, eles estarão no último andar.
Para `rules` leia `groups` . Cada subgrupo tem o seu próprio `rules` :

```javascript
@js:
({
  url: `${host}${group.path}?${params.join("&")}`,
  headers: {Referer: host}
})
@@DiscoverRule:
{
  "groups": [
    {
      "id": "movie",
      "name": "电影",
      "path": "/vod/movie",
      "rules": [
        {
          "name": "题材",
          "key": "genre",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "动作片", "value": "action"},
            {"option": "喜剧片", "value": "comedy"}
          ]
        },
        {
          "name": "地区",
          "key": "area",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "美国", "value": "usa"},
            {"option": "日本", "value": "japan"}
          ]
        }
      ]
    },
    {
      "id": "anime",
      "name": "动漫",
      "path": "/vod/anime",
      "rules": [
        {
          "name": "类型",
          "key": "type",
          "value": "all",
          "options": [
            {"option": "全部", "value": "all"},
            {"option": "日漫", "value": "jp"},
            {"option": "国漫", "value": "cn"}
          ]
        }
      ]
    }
  ]
}
```

As expressões de agrupamento podem ser utilizadas para além de `host` , `rules` , `params` :

- `group.id` : Estabilização do canal de nível I atual;
- `group.name` : O canal de nível I atual exibe o nome;
- `group.path` : Canal caminho no exemplo;
- `group.自定义字段` : Cordas ou campos numéricos em aglomerados de objectos que não `rules` / `list` .

Quando o site usa parâmetros de posição fixa em vez de parâmetros de consulta, o valor selecionado pode ser selecionado por `values.筛选键`
Criar uma nova lista de tarefas

```javascript
`${host}/vodshow/${values.type}-${values.area}-${values.sort}------${page}---${values.year}.html`
```

Aplicar para mostrar o canal um na primeira linha, apenas a linha de filtro do canal atual, e manter cada um separadamente
A última combinação seleccionada do canal. O agrupamento único original de `rules` no nível superior continua a ser compatível.

## O pequeno jogo recomenda a renovação.

Apenas `recommendUrl` está configurado para continuar com `discoverNextUrl` , que pode usar o modelo de quebra de entrada quando estiver vazio. Quando configurado `recommendFeed` , a próxima solicitação é gerada por um `nextRequest` independente e apenas o primeiro pedido é feito quando estiver vazio. [O pequeno jogo recomenda a renovação.](11-short-drama-recommendations.md#recommendation-pagination)。

## Quebra de página do catálogo do capítulo

```json
"chapterNextUrl": ".right>a@href"
```

Processo de carregamento de pastas:

1. Página 1.
2. Processando e adicionando o capítulo da página atual imediatamente.
3. Notificar UI da lista de páginas carregadas e seções atuais.
4. Use `chapterNextUrl` para encontrar a próxima página da página atual.
5. Desde que a próxima página não esteja vazia e não tenha sido visitada, ela continuará.

** A lista de capítulos não tem um limite fixo de 20 páginas **. Ela pára o ciclo visitando a coleção URL e é pesada pelo capítulo URL .

Se cada página do site e entre páginas retornar por " o último capítulo antes " , configurar:

```json
"chapterSourceOrder": "desc"
```

O aplicativo manterá a ordem de origem no carregamento e converterá todo o diretório para a nova ordem de leitura padrão após o carregamento.
`@css:...@[-1:0]` Reverte apenas uma seleção em uma página e não expressa uma reordenação completa de páginas cruzadas do diretório.

`chapterNextUrl` também pode ser um modelo de endereço:

```json
"chapterNextUrl": "/book/$result/catalog/$page"
```

Mas se o site retorna duplicatas de qualquer número de página para um URL diferente na última página, o modelo puro `$page` não sabe automaticamente quando termina. Prioridade é dada ao link real " Próxima Página ".

Quando `chapterNextUrl` é CSS , XPath , JSONPath ou `@js:` , ele responde à página de índice atual; o link relativo é analisado com o endereço da página de diretório atual em `baseUrl` . Apenas o primeiro não vazio URL é usado quando múltiplos valores são retornados.

## Parte do texto

Sítio Web para “capítulos divididos em 1_2.html, 1_3.html”:

A página normal permite que você leia a próxima página diretamente de CSS :

```json
"contentNextUrl": "a.next@href"
```

JavaScript precisa ser julgado de acordo com o texto do link ou estrutura da página:

```json
"contentNextUrl": "@js:\n(() => {\n  const m = result.match(/href=\"([^\"]+)\"[^>]*>下一页/);\n  return m ? m[1] : null;\n})()"
```

CSS , XPath , JSONPath e `@js:` estão todos respondendo à quebra de texto atual. Links relativos são decifrados com o endereço de quebra de página atual `baseUrl` ; se múltiplos valores são devolvidos, o primeiro URL não vazio é usado. Aqui JS `result` é HTML , `baseUrl` é a quebra de página atual e `page` é o número da página a ser solicitada.

Condições atuais de proteção:

- `contentNextUrl` Para ao retornar `null` / texto vazio;
- Próxima página URL pára ao mesmo tempo que a atual página URL ;
- Nova página `contentItems` para parar quando estiver vazia;
- ** O máximo atual de 20 páginas lidas na parte principal do mesmo capítulo.** Este é o limite máximo de proteção para a parte principal do capítulo, não o limite de página para o diretório do capítulo.

## Quebrar a Página a Percorrer

Search and Discovery Stream registra a assinatura solicitada, que inclui método, URL e corpo. Se a próxima página produz pedidos idênticos, `paginationCycle` será relatado em vez de uma repetição ilimitada.

A página de diretório para o ciclo com acesso a URL . A quebra de página deve realmente criar o endereço da próxima página.

## `result` e `lastResult`

Princípio da Compreensão:

- ** Regra do endereço**: `result` é geralmente o resultado de uma fase anterior URL .
- ** Regra de processamento**: `result` é o único valor da resposta atual, o nó de lista atual ou o topo da cadeia.
- `lastResult` Mantenha os resultados do processo a montante para que as regras atuais mesmo se `result` Mudá-lo para HTML / Subnode, endereço a montante ainda disponível.

Por exemplo, as páginas do capítulo podem conter tanto conteúdo "ler imediatamente" quanto o próximo nível de link, e `contentItems` podem selecionar o `result` ou `lastResult` atual na página.

## Intervalo de Sessão do JS

- `loadJs` é realizado uma vez na sessão inicial.
- Antes de cada regra ser implementada, a variável global será atualizada.
- Um diretório de trabalhos pode ser carregado e o corpo pode ser carregado para compartilhar sessões de fluxo de trabalho visíveis, assim as variáveis globais definidas pelo JS podem ser usadas pelo JS subsequente.
- Regras diferentes e processos simultâneos não compartilham objetos globais.
- A sessão será destruída quando você sair do processo correspondente. Não salve as informações de login permanentes com uma variável global do JS. A sessão de login deverá ser gerenciada pela sessão do Cookie.
