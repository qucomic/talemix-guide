# Manual de regras

[Início](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

A regra é um objeto JSON. Ele não salva conteúdo, mas, em vez disso, salva o método de obtenção de conteúdo: endereço, modo de solicitação, nós lista, seleção de campo, links de quebra de página e necessário JavaScript .

## Quatro fases da página ao conteúdo

| Fase | Campos de Endereços | Campos da Lista | Saída da Chave |
| --- | --- | --- | --- |
| Procurar | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| Encontrado | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| Recomendação de jogo curto. | `recommendUrl` | `recommendFeed.list` ou `discoverList` | Produções, dramas e fontes de distribuição |
| Sumário | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| Texto | `contentUrl` | Nenhum campo de lista separado | `contentItems` |

Os resultados da fase anterior serão introduzidos na fase posterior:

- Pesquisa/descoberta `*Result` Normalmente os detalhes do trabalho são os endereços. `itemOpenMode: "directContent"` , ou um endereço de capítulo direto ou link de mídia.
- A fase de diretório pode ser usada para este endereço em `chapterUrl` ; deixar em branco `chapterUrl` solicita-lo diretamente.
- `chapterResult` é o resultado de um capítulo que é dissecado por cada nó de capítulo e pode ser um endereço, um ID ou uma string estruturada para uso por `contentUrl` .
- `chapterPayload` Os dados de texto originais que retornaram com a resposta do diretório podem ser extraídos do nó do capítulo atual.
- Se `chapterPayload` for válido, o TaleMix pula a requisição de conteúdo e analisa o resultado com `contentItems`. Caso contrário, usa `contentUrl` ou, se esse campo estiver vazio, usa `chapterResult` diretamente.

## Três tipos de expressão de regras

### 1. Regras de endereço

retorna URL , ou salta ou salta pedidos nas palavras `searchUrl` , `chapterUrl` , `contentUrl` .

```text
/search?q=$keyword&page=$page
```

```javascript
@js:
({
  url: "/search",
  method: "post",
  body: { q: keyword, page },
  headers: { "X-Client": "ikan" }
})
```

Para mais detalhes. [Regras de endereço e de pedido](02-address-and-request.md)。

### Regras para a extração de elementos

Retorna elementos ou uma lista de JSON nós em campos de lista como `searchList` , `discoverList` , `chapterList` .

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. Regras de tomada de valor

Retorna texto, atributos, HTML , URL , lista ou objeto estruturado nas palavras `searchName` , `chapterResult` , `contentItems` .

```text
.title@text
a@href
#content@html
$.data.name
```

Para mais detalhes. [& Valores do seletor](03-selectors-and-values.md)。

## O Selector é relativo a quem o executa.

- `searchList` / `discoverList` / `chapterList` responderam à implementação como um todo.
- `searchName` , `searchAuthor` , `searchResult` , etc., estão atualmente realizando `searchList` elementos.
- `discover*` campos são executados em relação ao atual elemento `discoverList`.
- `chapterName` , `chapterResult` , `chapterPayload` , `chapterLock` , contrariamente à execução actual do elemento `chapterList` , `chapterResult` e `chapterPayload` , pelo menos uma delas concluída.
- `contentItems` Responder à execução em relação ao texto; onde há `chapterPayload` , em relação aos resultados.
- Selecione o valor de `@js:` na cadeia traseira do seletor a ser executado separadamente para cada valor retornado na etapa anterior.

## Rota de aprendizagem

- Comece a escrever as regras:[Dicionário de Campo](01-fields.md) → [Seletor](03-selectors-and-values.md) → [Exemplo completo](07-examples.md)。
- A canção, podcast, ou livro de áudio:[Recurso de reprodução de áudio](01-fields.md#audio-playback)。
- Vídeo curto, pré-visualização ou reprodução completa:[A recomendação de jogo curto.](11-short-drama-recommendations.md)。
- POST , cabeçalho ou GBK necessários:[Endereços e Pedidos](02-address-and-request.md)。
- Calculados, descriptografados ou conjunto API é necessário:[Artigo JavaScript.o](04-javascript.md)。
- O texto da pesquisa/catalogo/ corpo tem a seguinte página:[Sessão de quebra de página](05-pagination-and-session.md)。
- As imagens em quadrinhos precisam ser referenciadas ou AES descriptografadas:[Imagens e Transformações](06-images-and-transforms.md)。
- Há muitas camas de desenho ou desenhos diferentes na mesma página:[Linhas e desenhos de imagens em quadrinhos](06-images-and-transforms.md#manga-image-lines)。
- Criar uma nova lista de tarefas[Erros frequentes e busca](08-troubleshooting.md)。

## Recomendado e compatível

O documento utiliza duas etiquetas:

- ** Recomendado**: Clareza do atual motor de regras de tipologia, por exemplo, objeto estruturado, objeto estruturado.
- ** A versão antiga é compatível **: A escrita retida para a importação da antiga regra ESO /Ikan, por exemplo, o sufixo da imagem `@headers{...}`, `searchKey` , `searchPage` . A nova regra pode ser usada, mas não é recomendado continuar a expandir estes protocolos de string.


## Pedidos de login e acesso

Fonte para login: Lido [Harmonizar a configuração de autenticação](09-authentication.md). A nova regra usa `auth` ; o código de autenticação web site pode usar `webview` + `cookieMode: "all"` para declarar quais operações requerem login até `requiredFor` . A prova real é mantê-lo independentemente do lado do cliente , capítulo `chapterLock` mantém a sintaxe original.


Configuração do Domínio de Cópia de Segurança Veja [backupHosts : restrições de co-localização e autenticação](10-backup-hosts.md)。
