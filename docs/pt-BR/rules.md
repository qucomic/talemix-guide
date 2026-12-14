# Guia de regras

[Início](README.md) · **Idioma** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

Uma regra descreve como TaleMix encontra e lê o conteúdo de uma fonte. Este guia cobre os campos principais, o fluxo de trabalho de teste e casos de falha comuns.

## Importar e testar

Abrir configurações e, em seguida, gerenciamento de regras. Use Importar para selecionar um arquivo JSON. Você também pode colar o JSON na janela de importação. Importar o pacote de exemplo, habilitar a regra que deseja e tentar na depuração de regras antes de editá- lo.

Um arquivo JSON pode conter um objeto de regra ou um array de objetos de regra. Dê a cada regra um identificador único e um nome legível. Teste a pesquisa e descoberta de forma independente, então verifique capítulos e conteúdo nessa ordem.

## Domínios de regras e fluxo de conteúdo

Use um identificador estável, um nome de exibição, um URL de origem e um tipo de conteúdo. Habilite a pesquisa e a descoberta separadamente. Os nomes dos campos abaixo são as teclas JSON literais.

A pesquisa e a descoberta produzem um título e um endereço de resultado. O endereço abre a página de detalhes por padrão. As regras do capítulo transformam essa página em links de capítulo. As regras do conteúdo transformam uma resposta de capítulo em texto, imagens ou mídia jogável.

Se o campo de requisição do capítulo estiver vazio, o motor poderá usar o endereço de trabalho seleccionado. Se o campo de requisição do conteúdo estiver vazio, o motor poderá usar o endereço de capítulo seleccionado. Para um único item jogável, o modo de conteúdo directo poderá saltar a lista de capítulos.

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## Endereços e pedidos

Um endereço pode ser absoluto ou relativo à fonte. O motor resolve os resultados relativos no contexto da resposta que os produziu. Compila consultas com as variáveis da palavra- chave e da página. Adicione um item de descoberta e confirme que a sua selecção abre o URL esperado.

Use um objeto de solicitação quando um endpoint precisar de um método HTTP, cabeçalhos ou um corpo além de uma URL simples. Mantenha as codificações de requisição e resposta separadas quando uma fonte mais antiga precisar delas. Verifique o URL e o status final na depuração de Regras.

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## Selectores e valores

Use CSS para combinar listas HTML e extrair texto ou atributos. Seletores de campo são executados contra cada nó de resultado, então um seletor que funciona contra uma página inteira pode não produzir nada dentro de um item. XPath e JSONPath também são suportados para tipos de resposta apropriados.

Verifique se o título e os seletores de resultados retornam valores para o mesmo item. Texto, links e imagens têm extratores diferentes. Para respostas do JSON, inspecione a estrutura real antes de escrever um caminho.

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## Processamento JavaScript

Use o JavaScript quando uma requisição ou um valor extraído necessitar de uma transformação que os seletores não possam expressar. Teste o seletor primeiro e depois adicione a menor transformação necessária. Devolva um valor do tipo esperado pelo campo de recepção.

Ajudantes compartilhados podem ser declarados no script de sessão. Mantenha suas entradas explícitas e mantenha credenciais fora de scripts e exemplos. Uma transformação de campo pode receber o valor extraído atual.

```text
loadJs
.title@text@js:String(result).trim()
```

## Paginação e sessões

Os campos da página seguinte deverão retornar um endereço seguinte real da resposta atual. Parar quando o endereço estiver vazio. Testar as duas primeiras páginas e a última página para capturar resultados duplicados, um cursor repetido ou um link que retorne à primeira página.

Mantenha as etapas dependentes da sessão no mesmo fluxo de regras. Se um resultado funcionar apenas após a reabertura de um navegador, verifique se as requisições precisam da mesma sessão de regras e se a fonte precisa de ser iniciada.

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## Novelas, mangá, vídeo e áudio

Uma regra nova retorna texto legível. Uma regra de mangá retorna URLs de imagens ou objetos de recursos de imagens. O leitor mantém a ordem retornada pela regra, então verifique a ordem da página antes de adicionar paginação ou imagens transformadas.

As regras de vídeo e áudio podem retornar uma URL de mídia jogável ou um objeto de recurso suportado. Uma página web que incorpora um player e um arquivo de mídia jogável são saídas diferentes. Verifique a solicitação de mídia, formato e quaisquer cabeçalhos necessários no player.

Um recurso de imagem pode especificar um URL e cabeçalhos. Adicione uma transformação de imagem apenas quando a fonte o necessita e o cliente suporta essa transformação. Comece com uma regra de imagem simples antes de habilitar o processamento adicional.

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## Autenticação do site

Uma regra pode descrever o método de entrada de um site. O objeto de autenticação define o método e onde ele se aplica. O usuário final entra credenciais através do fluxo de entrada de regras do aplicativo.

Mantenha senhas, cookies de sessão e tokens de acesso fora do JSON compartilhado. Use origens HTTPS confiáveis explícitas para solicitações autenticadas e teste o fluxo de login contra um serviço que você administra.

```text
auth.version
auth.entries
auth.inject
```

## Servidores de backup

Configure uma máquina de backup somente quando ela serve a mesma estrutura de origem. Verifique seus URLs, seletores e respostas de mídia separadamente. Mantenha as restrições de entrada e origem ao alcance dos endpoints para os quais foram projetados.

```text
backupHosts
```

## Recomendações de curta duração

Recomendações de drama curto usam uma regra de vídeo. Defina o endereço de entrada de recomendação e mapeie os itens de alimentação. Uma fonte dedicada pode mapear antevisões, listas de episódios e um cursor; uma regra mais simples pode reutilizar os campos de descoberta quando o seu resultado corresponder à fonte.

```text
recommendUrl
recommendFeed
```

## Resolução de Problemas

Comece com a primeira fase de falha. Verifique o URL e o estado da solicitação e, em seguida, verifique o seletor de lista, os campos de itens e o seletor de conteúdo final. Compare um item bem- sucedido com um que falhou usando as respostas de amostra salvas.

Para obter resultados vazios, verifique se o servidor retornou uma página de login, uma página de erro ou um formato de resposta diferente. Um status HTTP bem- sucedido não garante que a resposta contenha conteúdo.

Ao compartilhar um relatório de erro, inclua a versão do aplicativo, o tipo de conteúdo, a fase falhada e uma regra mínima ou resposta redigida. Remova endereços privados e credenciais.

## Exemplos para baixar

Estas regras de exemplo usam selectores CSS e dispositivos de HTML simples. Leia o JSON para cada tipo de conteúdo ou importe o pacote combinado.

[Todos os quatro exemplos](../../rule_example/all.json) · [Romances](../../rule_example/novel.json) · [Mangá](../../rule_example/manga.json) · [Vídeos](../../rule_example/video.json) · [Áudio](../../rule_example/audio.json)

As regras empacotadas visam o servidor de demonstração local. Ao hospedar este site, defina o URL da base pública em tempo de compilação para gerar arquivos de importação que apontem para suas instalações hospedadas.
