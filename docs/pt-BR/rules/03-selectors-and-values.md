# Seletores e valores

As regras de extração suportam CSS , XPath , JSONPath , regular, JavaScript , template, resultado merge e saída alternativa. O motor compila toda a expressão, e não faz simplesmente um global `split("||")` para o código fonte JS.

## CSS

```text
@css:.book-item
.book-item
```

`@css:` pode ser omitido. Quando as regras não começarem com `//`, `$.` ou outros prefixos explícitos, o tratamento padrão é CSS.

### Tomar Campos

```text
.title@text
a@href
img@src
img@data-src
#content@html
article@outerHtml
```

| Postfixo | Resultado |
| --- | --- |
| `@text` | Texto do nó, padrão |
| `@html` | Convertendo nó HTML para texto legível remove scripts e interferência de tag pura |
| `@outerHtml` | Nó original HTML |
| `@href`、`@src`、`@data-src` | Propriedades Correspondentes |
| `@abs:href` | ** sintaxe compatível**: Resolução atual é o atributo `href`, absoluto verdadeiro URL padronizado pelo processo de endereço/recurso subseqüente |

### Leitura directa do texto

Ao distinguir o próprio texto do nó do das gerações futuras, use o visível `@css:` :

```text
@css:#content@ownText
@css:#content>p@textNodes
```

- `@ownText` retorna o texto direto do próprio elemento, que não contém o texto de subelementos.
- `@textNodes` retorna o nó de texto direto do elemento; os resultados de múltiplos elementos correspondentes são mesclados de acordo com as regras normais da lista.

### CSS Resultados da Consulta Definir a Operação

O conjunto de resultados é escrito após o selector CSS completo e antes do leitor:

```text
@css:.item@[0]@text
@css:.item@[0,2,-1]@href
@css:.item@[1:5:2]@text
@css:.item@[!0,2]@text
@css:.item@[-1:0]@text
```

- Selecione um resultado para um único número, e números negativos são contados no final.
- `start:end` é um intervalo de duas extremidades que pode ser adicionado a `step` .
- `!` Exclui índices ou intervalos especificados.
- `[-1:0]` Reordenar os resultados.
- A operação foi executada para o resultado completo da consulta e , portanto , não pode ser escrita como `@css:.group@[1]>a` .

CSS pode ser usado para subseletores relativos:

```text
.book-card 作为 searchList
.title>a@text 作为 searchName
.title>a@href 作为 searchResult
```

Quando os campos são executados em relação ao nó de lista atual, a seleção começa com `>`, o que significa que apenas os subelementos diretos do nó atual são pareados, o que significa o equivalente de `:scope > ...` no domínio de nó atual:

```text
>a@text
>h3>a@text
@css:>a@[0]@href
```

- `a@text` pede qualquer descendência futura em qualquer profundidade dentro do nó atual `a` .
- `>a@text` Consultar apenas os subelementos diretos do nó atual `a` .
- Prefácio `>` extensões relativas de Ikan CSS; entre seletores `>` Ainda normal. CSS Subconjunto direto.

### O nó de lista atual em si toma valor

As frases `searchName` , `discoverName` , `chapterName` são executadas em relação aos nós da lista atual.
A escrita depende se o seletor de listas selecionou o elemento alvo.

Quando os nós de lista são embalagens exteriores, os elementos internos devem ser continuados:

```json
{
  "chapterList": "#chapters li",
  "chapterName": "a@text",
  "chapterResult": "a@href"
}
```

List Node já é o alvo `<a>` , leu diretamente o nó atual:

```json
{
  "chapterList": "#chapters a",
  "chapterName": "text",
  "chapterResult": "href"
}
```

Compatibilidade atual do motor `@text` , `@html` , `@outerHtml` , `@href` Espere pela liderança. `@` Está escrito em inglês.
Mas as novas regras são uniformemente usados sem uma liderança. `@` É... `text` , `html`, `outerHtml`, `href`.
O chumbo `@` é usado principalmente para o sufixo de valor no dispositivo de seleção completo, por exemplo, `a@text` .

### Hipótese estrutural

O motor de regra suporta as hipóteses estruturais mais comuns no navegador:

- Localização das crianças: `:first-child`, `:last-child` , `:only-child` , `:nth-child(...)` , `:nth-last-child(...)`
- Mesmo tipo: `:first-of-type` , `:last-of-type` , `:only-of-type` , `:nth-of-type(...)` , `:nth-last-of-type(...)`
- Exclusão simples: `:not(...)`

`nth-*` Suporta inteiros, `odd` , `even` e fórmulas padrão `An+B`:

```text
.pager>a:last-of-type@href
.book:nth-child(even)
.book:nth-of-type(2n+1)
.book:nth-last-of-type(-n+3)
.book:not(.disabled)
```

Posição por Nó de elemento, quebras de linha e texto puro em HTML não irá ocupar números de série; `*-of-type`
Conta apenas entre os mesmos elementos da etiqueta no mesmo ponto pai.

O navegador atual CSS4 não está completo. `:has(...)` , `:is(...)` , `:where(...)` ,
Elementos de hipocrisia como `:hover` , `:active` , `:checked` e `::before` não estão disponíveis para uso em seletores de regras.
Estes casos devem ser substituídos por um selector de classe/ atributo estável, utilizando JavaScript se não for possível expressá-los.

### Versão antiga CSS Breve

Salvar para importação de regras antigas:

```text
class.book-card
tag.a.0@text
tag.a.1@href
tag.img.0@src
```

A nova regra dá preferência ao seletor padrão CSS.

## XPath

```text
@xpath://ul[@id="chapter-list"]/li
//ul[@id="chapter-list"]/li
```

`@xpath:` pode ser omitido, e automaticamente identificado no início de `//` .

```text
//h1/text()
//a[contains(@class, "chapter")]/@href
//*[@class="title"]/text()
//*[@id="content"]/html()
/html/body/main/div[2]/only()
(//div[contains(@class, "item")])[2]/a/text()
//a[contains(@href, "chapter") and contains(normalize-space(.), "下一章")]/@href
```

O motor atual produz um subconjunto de XPath necessário para a resolução da regra, que não é um motor W3C XPath completo. Suporte claro:

- `/` subeixo, `//` eixos descendentes, e `/html/body/...` caminho absoluto;
- `[2]` e por trás do agrupamento `(//div)[2]` ;
- Atributos como `[@id="content"]` , `[@data-type="book"]` ;
- As propriedades incluem `contains(@class, "item")` ;
- O texto contém `contains(normalize-space(.), "下一章")` ;
- `and` , `or` combinações no termo;
- `/text()` leva texto, `/@href` toma propriedades, `/html()` converte para texto legível, `/only()` usa leitura de nó interno compatível.

Não adivinhe que qualquer eixo, função ou palavra complexa XPath também pode funcionar. Se você for além do intervalo acima, use CSS ou `@js:` em vez disso, e verifique-o com uma resposta real.

## JSONPath

```text
@json:$.data.items[*]
$.data.items[*]
$..url
```

`@json:` pode ser omitido, prefixo não é sensível.

Retomar valores para cada objeto JSON na lista:

```json
"searchList": "$.data.items[*]",
"searchName": "$.name",
"searchResult": "$.url"
```

## Valor regular

** A versão antiga é compatível**: uma correspondência regular pode ser obtida a partir do texto atual começando com `:` :

```text
:第\d+章
```

Positivos complexos recomendam regras de substituição ou JSs , que são mais legíveis.

## Resultados combinados `&&`

`&&` implementará todas as sucursais e consolidará os resultados:

```text
.newbook_list&&.articlegeneral
```

```text
.newbook_title>a@text&&.p2>.blue@text
```

Existem dois tipos diferentes de estruturas de cartões que se aplicam à mesma página. Não é uma "intersecção" de CSS , mas uma combinação dos resultados das regras.

## Mesclar o Stagger `%%`

`%%` terá um resultado na ordem dos ramos até que todos os ramos estejam esgotados:

```text
.primary%%.secondary
```

Se ambos retornarem `[A1, A2]` e `[B1, B2, B3]` respectivamente, o resultado é:
`[A1, B1, A2, B2, B3]` . É usado para preservar a sintaxe da expressão escalonada de Legado, que não é equivalente a `&&` .

## Voltar Alternativo `||`

`||` executará da esquerda para a direita e retornará o primeiro resultado não vazio:

```text
.primary-title@text||h1@text||title@text
```

Não em conflito com JS `||` :

```javascript
@js:result.name || "未知名称"
```

O compilador identificará o separador entre aspas, parênteses, objetos, arrays e internos regulares e não se dividirá cegamente.

## Corrente JavaScript

```javascript
.bookname>a@href@js:
(() => {
  const parts = result.split("/");
  const id = parts[parts.length - 2];
  return `https://img.example.com/${id}.jpg`;
})()
```

Ordem de execução:

1. `.bookname>a@href` retorna a lista de URL primeiro.
2. `@js:` executa separadamente para cada URL na lista.
3. Cada JS `result` é a cadeia URL atual.
4. O valor de retorno de cada JS é mesclado na lista final.

Se você quer que o JS processe a lista inteira de uma vez, comece com `@js:` , chame a seleção no JS:

```javascript
@js:
(async () => {
  const urls = await css(result, ".content-img@data-src");
  return urls.map(url => ({ url }));
})()
```

Você também pode continuar a dar o valor de retorno do JS para um analista de acompanhamento.

```javascript
@js:
const decoded = decode(result);
decoded
@json:$..url
```

A ordem de execução é: JS executa primeiro e retorna a string ou objeto JSON, então `@json:$..url`
Pegue todos os endereços de fotos deste valor de retorno. A etiqueta na etapa subsequente deve estar localizada na camada superior JavaScript; escrita em strings,
`@json:` dentro do regular, objeto ou função não será usado como um separador de palco.

## Modelo de texto `{{...}}`

```text
作者：{{.author@text}}
```

Os valores da lista múltipla são agrupados por índice:

```text
{{@css:.name@text}} - {{@css:.status@text}}
```

Se o comprimento das duas listas é diferente, o resultado é uma lista mais curta.

## Substituição de `##`

Formato:

```text
规则##正则##替换文本##是否只替换第一个
```

Exemplo:

```text
.title@text##\s+## ##false
text##book##novel##true
```

- Não escreva um texto de substituição para apagar a correspondência.
- O último parágrafo `true` indica a substituição apenas do primeiro; `false` ou a omissão de todas as substituições.
- Substituir texto em apoio de `$1` e `${1}` grupos de captura.
- `##` será analisado como um gramatical superior, e recomenda-se ser substituído por JS em um tempo muito complexo.

Ao escrever JSON , a barra negativa na regra regular passa por outra conversão JSON. Por exemplo, filtragem
`.txtnav@html` de `dingdianzww.org` :

```json
"contentItems": ".txtnav@html##dingdianzww\\.org"
```

JSON decodificado, o positivo real é `dingdianzww\.org` . `@` é o separador de regra Ikan, escrito diretamente
`@` é suficiente; não escreva `\@` , o que não é uma conversão legal JSON .

## Diferença entre Lista e Texto

- campo da lista.
- O campo de valor devolve várias cadeias de caracteres.
- Quando uma chamada interna requer uma única string, o valor múltiplo é conectado em dois espaços.
- Não confie no JS para transformar automaticamente o objeto do elemento em JSON . O nó HTML que cruza o limite JS é expresso em uma string de HTML .
