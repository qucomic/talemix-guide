# Autenticação de regras v1

Este protocolo é usado para a conta do site, não para o sistema de contas iKan. Apenas uma sessão atual é salva para cada regra; a senha é padrão e só é criptografada depois que o usuário a abriu por sua própria iniciativa. O novo certificado é escrito na Plataforma para Armazenamento Seguro, a Regra JSON só salva o método de autenticação.

## Localização do Editor

Tanto o móvel quanto o desktop podem editar o objeto de autenticação completo em " Editar login de regras " , configuração certificadora ( JSON ) " ; o botão de ajuda para explicar o campo de protocolo. `auth` será automaticamente trazido para dentro, salvar com a edição ' JSON' e deixar vazio ou preencher `{}` para remover a configuração. Ilegal JSON , não-objeto, versão não suportada do protocolo e a estrutura superior errada irá impedir que a regra original seja salva e preservada.

Somente o método de autenticação é preenchido aqui, sem a senha real ou o Token; a prova real é mantida de forma independente através das Regras de Acesso.

## Autenticação mínima API

Abaixo `auth` Objeto pode ser colocado na regra normal iKan. Exemplo usa exemplo.com, onde o endereço real precisa ser configurado de acordo com o site alvo.

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` Suporte apenas atual `1` , outras versões informam claramente erros. O item é `api` . `manual` . `webview` ; vários pontos de acesso são selecionados pelo usuário. API Não é necessário para login `loginUrl` , `fields` É... `name` é o nome do campo de envio. A solicitação de login mescla o campo de tabela após o cálculo do cabeçalho dinâmico para JSON Envio de codificação; Conteúdo visível Tipo de conteúdo retém valores originais e preenche com tipo padrão apenas quando faltando (alguns sites verificar caso charset); `encoding: "form"` Alterar UTF -8 Código do formulário, manter aspas, `&` , chinês, etc `request` Use URL existente / objeto de pedido / `@js:` sintaxe de endereço, suporte `loadJs` e CryptoJS . Não soletrar uma string de senha em JS.

## Rasga e pré-requisição

O item de extração é suportado por um certificado interno de identificação, `name` e o padrão para `required` é `true` . `persist: false` indica que ele é usado apenas para este processo; o padrão para a retirada de login regular é permanente e o pré-pedido é ad hoc.

| `source` | Configurar | Origem |
| --- | --- | --- |
| `body` | `path` | JSON respondedor à solicitação de autenticação do cliente |
| `header` | `key` , opcional `path` | Cabeçalho de resposta de autenticação do cliente, o nome não é sensível à maiúsculas; `path` a analisar o cabeçalho JSON |
| `cookie` | `key` | API Responde ao Set-Cookie, ou controla o WebView ao Cookie fonte atualmente permitido |
| `localStorage` | `key` , opcional `path` | Controlado WebView Fonte permitida por corrente |
| `sessionStorage` | `key` , opcional `path` | Controlado WebView Fonte permitida por corrente |
| `manual` | `name` Campos correspondentes | Entrada Manual de Interface Nativa |

`path` Localização do ponto de suporte (% 1) `data.token` e JSONPath ( `$.data.token` . O valor de armazenamento é JSON Primeira leitura da string `key` Novamente. `path` Lê o campo interno. Você deve ser a prova de que está vazio e que não está autorizado a iniciar sessão.

O nível superior `prepare` é um máximo de cinco solicitações sequenciais: cada uma contém `request` , opcional `success` e `extract` . O Cookie pré-pedido salva na sessão de regra correspondente e o valor provisório extraído de CSRF pode ser injetado na cabeça ou corpo do próximo pedido por `{{csrfToken}}` . A referência é substituída pelo cliente no final do script e não é fornecida como uma variável global JS. O pedido de autenticação sempre tem um limite de tempo.

`manual` Declaração de entrada `fields` e `extract` Por exemplo, uma `name: "accessToken"` . A caixa de entrada do tipo senha e a entrada de extração com o mesmo nome. `webview` Declaração de entrada `url` Exatamente `origins` com a entrada de extração; clique em " Terminar Login " para ativar a extração. WebView Leia dentro da fonte permitida para evitar o salto para fonte não declarada. Regras diferentes usam sessões de navegador temporárias isoladas. iOS / macOS A partir do Privado atual WebView Não pode abrir a mensagem HttpOnly ;Android/Windows atualmente lê apenas a página atual em Cookie, não extraível HttpOnly . O cliente não retorna ao repositório global de Cookie. O navegador externo do sistema e a página web de terceiros são gratuitos. XHR A mensagem de texto, digitalização e código de autenticação do site podem ser acessados pelo usuário no site. API O desafio multi- passo está fora do escopo do período atual.

## Entrada de registro opcional e senha da conta

Configure a opção `registration` em `auth`, separada do login `entries` :

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

Quando configurado válido, a página de login exibe um " número de conta de registro "; ele está oculto quando não configurado. URL deve ser um endereço HTTPS absoluto dentro da fonte permitida; `origins` contém protocolos, nomes de domínio e portas com precisão, e não pode ser preenchido em qualquer caminho. Uma lista visível de fontes é necessária quando a verificação de código cruzado é necessária. O cliente usa um WebView temporário independente, limitando a navegação de página, proibindo novas janelas e não injetando documentos de login existentes; não intercepta ou extrai uma resposta de rede de registro, não lê a senha de registro, não determina automaticamente o sucesso, não faz login, não retorna automaticamente ao login após a conclusão. Esta configuração não inclui a fonte registrada no intervalo de injeção Token. Quando uma página da web registrada não é confirmada, não cria um link registrado.

API O formulário original fornece dois switches de fim de cliente sem adicionar campos de regras: Lembre- se da abertura por omissão da conta e do fecho por omissão da senha. Só depois de o login ter sido bem sucedido, é que a senha é ocultada e não é enviada automaticamente da próxima vez, apenas prefills. As alterações podem apagar imediatamente o campo salvo e não capturar a entrada pendente. Os valores do campo são usados de forma independente. `login-forms` O armazenamento seguro dos espaços de nomeação, separa o item de login do item de login e vincula o alvo de login; não aparece nas regras, arquivos de exportação, scripts ou logs. Saindo do login e apagando as regras limpa todas as formas de memória da regra. A página web, o manual Entrada de Token não exibe os dois interruptores.

O acordo padrão de senha ainda é válido, e a única nova exceção é a iniciativa do usuário para abrir a senha Lembrar; o arquivo da página irá mudar com o switch. A ajuda do editor de regras de autenticação sincroniza estes campos. Depois de carregar o código atualizado, entre novamente na página de login para inicializar o novo formulário.

## Utilização e actualização dos certificados

`inject` Para cada pedido especificado, `header` , `template` , HTTPS `origins` e opcional `pathPrefix` . O valor original é `{{accessToken}}` , o portador usa `Bearer {{accessToken}}` , Cookie pode usar `header: "cookie"` e modelo `sid={{sessionId}}; csrf={{csrfToken}}` . Vários certificados podem ser combinados em um modelo. Somente enviado dentro do protocolo declarado, nome de domínio, porta e faixa de caminho é permitido, e CDN deve ser configurado de forma independente.

A ordem de execução é " Gerar pedidos reais e assinaturas dinâmicas > > . O cliente injecta a prova a enviar. A cabeça dinâmica recusa- se a enviar quando a cabeça de autenticação é a mesma que a cabeça de autenticação, impedindo a sobreposição silenciosa. O conteúdo/autenticação regular HTTP não redirecciona automaticamente (incluindo co- fontes) ao solicitar para carregar a cabeça de autenticação, as regras devem fornecer um endereço final HTTPS; o salto não autenticado da fonte cruzada remove a cabeça da solicitação original. A pesquisa, descoberta, o diretório, o texto corporal e a imagem usa o canal UACP; o objeto da imagem só irá declarar a cabeça independente que a imagem realmente necessita e não irá copiar a autorização API.

`check` consiste em `request` , `success` ; é salvo apenas por testes após a extração de um certificado. As condições podem ser especificadas como HTTP `status` ou como um respondedor `path` + `equals` / `nonEmpty` . HTTP non-2x sempre falhou. `expired` usa o mesmo formato de condição e é considerado inválido apenas se for claramente combinado; não definir todos os erros 403 ou analisar como não login.

Opcional `refresh` Também inclui `request` `success` `extract` . A mesma regra é compartilhada com um pedido de uma resposta token antiga refrescante e tardia com certificados atualizados. Reproduz automaticamente até um máximo, apenas uma vez GET / HEAD ; POST Os efeitos colaterais de login, compra, etc. não são automaticamente reiniciados. `retryRequest` , é uma regra de endereço de solicitação que revaloriza; `result` É o pedido original. `{url, method, headers, body}` , o tempo/nonce/signature deve ser recriado. O chamador é solicitado a retornar quando a entrada de re-assinação não é fornecida. Refresh não retrace; erro de rede não remove diretamente o documento.

Autenticação de acesso online de vídeo original via CIRL : O jogador recebe apenas endereços de capacidade aleatórios e não recebe provas da estação. Os meios de ligação directa avançam Intervalo/ Se- Range, HEAD e informação de estado por fluxo; HLS listas- mestras, sub- listas, fracções, recursos de inicialização e chaves URL são reescritos ao agente para resolver o caminho relativo com o endereço final da lista. Cada recurso real e cada re- direcção é re- suportada de acordo com um intervalo de código claro; HTTPS os graus de descida são negados entre as fontes. O canal não escreve Token para a mídia URL , baixa as descrições de currículo ou índices de cache e fecha o agente quando o jogador destrói, muda a fonte ou não inicializa. A lista individual actual HLS cap 2 MiB, cada sessão de transmissão tem um máximo de 16384 recursos; não existe suporte para o protocolo adicional do jogador DRM .

O download em linha reta, o download HLS da lista/escore/chave e o jogo online de linhas de tubos de autenticação de recursos comuns do proxy. Os recursos de transmissão são baseados apenas em um gatilho claro HTTP , `expired.status` para atualizar e não ler o código de negócios de julgamento de texto binário; a configuração de falha com as condições de texto não desencadeia refrescante neste canal. A mesma regra é compartilhada, GET / HEAD , que é atualizado e reproduzido no máximo uma vez, e Range; POST não é reproduzido automaticamente. As assinaturas dinâmicas ainda estão sujeitas a regras que fornecem a lógica dos pedidos que podem ser recuperados e não podem ser carimbados para o chefe da mídia.

O `logout` Configura as requisições de saída remota. Sai primeiro remove os certificados locais, corresponde a cookies e sessões de página Web, cancela o login/ refrescamento e tenta sair num fim remoto; a falha sugere que as sessões remotas podem não ser revogadas. As regras de exclusão também limpam as evidências. O armazenamento seguro pode retomar as sessões após reiniciar.

## Regras antigas e exportação

O antigo `cookies` ainda pode ser importado e usado para as regras antigas, e os campos compatíveis são mantidos com os códigos do banco de dados. Cookie do novo login web é salvo em uma sessão de segurança independente e não mais está escrito nas regras. Use uma marca de retirada visível após a saída para evitar que o Cookie predefinido antigo seja automaticamente reativado. As regras orientadas para o usuário exportam a exclusão padrão do antigo `cookies` , de modo que o arquivo compartilhado não carrega o login antigo; o código interno do banco de dados mantém graficamente os campos antigos para evitar uma perda silenciosa do status da conta original. O novo Token, o Cookie dinâmico e a senha que o usuário escolhe lembrar não são exportados das regras.

Não gravar a resposta de autenticação original, o corpo da solicitação, o cookie, a autenticação ou a prova manual no log. A autenticação não indicou o uso da informação controlada e não mostrou o texto original do fim de serviço da possível senha/Token eco.

### Declara que o login é necessário

`auth.requiredFor` é um array de string opcional. Por exemplo, limite a pesquisa para:

```json
{"version": 1, "requiredFor": ["search"]}
```

Suporta `discover` (descoberta), `search` (pesquisa), `detail` (detalhes), `chapter` (catálogo), `content` (texto do corpo) e `all` (todas). Podem ser combinadas várias operações. A omissão ou os arrays vazios continuam com comportamento antigo e não serão interceptados ativamente. Os detalhes são carregados atualmente através de pedidos de diretórios, de modo que os pedidos de diretório atendam tanto aos pedidos de detalhes quanto aos de capítulos. O capítulo `lock` não adiciona VIP à apresentação.

Configure simultaneamente `auth.entries` Ou old. `loginUrl` Como ponto de entrada para login. O login da página web antiga só pode ser declarado `auth.version` `requiredFor` e opcional `registration` , Cookie continua a ser salvo independentemente pelo cliente. O cliente sugere atualizar as regras quando o login é solicitado, mas o acesso está faltando.

O cliente verifica os documentos de login locais antes da solicitação; "ir login" é mostrado quando não há nenhuma prova, e "entrar" é mostrado quando há um lapso claro. Quando o login é bem- sucedido, retorne à página original e tente novamente, e cancele não desencadeia um retry. As pesquisas multi- fontes apenas indicam a fonte afetada, e outros resultados continuam a mostrar. Eles não serão genéricos 403 ou mais VIP bloqueio para assumir que o login é inválido; configurado `expired` A condição ainda é usada para reconhecer a sessão como inválida.


### Autenticação da Web unificada para autenticação

A nova regra já não configura o nível superior `loginUrl` . O site de código de autenticação usa a sessão completa do Cookie:

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` e `extract` Multidão; não preencher o Cookie real. HTTPS Os saltos de páginas Web podem ser preservados; os cross-sources ou degradações não são autorizados a realizar sessões de login. O nome normal é Cookie/ localStorage O método de retirada permanece o mesmo.

O antigo `loginUrl` foi automaticamente classificado como `auth.entries` na importação, leitura e edição da base de dados; foi dada prioridade ao `entries` não vazio, e a migração não altera a sua configuração ou o intervalo de armazenamento dos Token. O Cookie pode continuar a ser usado diretamente na autenticação da página no antigo armazenamento seguro. A antiga regra predefine o primeiro uso do Cookie para transferir o armazenamento seguro, e os dados internos compatíveis são mantidos para evitar que a migração seja perdida; a prioridade de saída das marcas é dada e nunca entra na exportação pública. A página de edição mostra apenas a autenticação, não mais as caixas de entrada de login independentes URL ou Cookie.


### Predefinição Pública para Formulário de Login API

`auth.entries[].fields[].defaultValue` é uma string opcional usada apenas para o pré-preenchimento inicial de formulários de login para API :

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

Os segmentos da tabela acima no portal ainda exigem que as regras reais sejam configuradas. A senha da conta padrão é a informação que é compartilhada publicamente com as regras e é usada apenas para contas compartilhadas que o autor pretende fornecer; `secret` esconde apenas as caixas de entrada e não criptografa o conteúdo das regras. O cliente exibe "uma conta compartilhada fornecida pela fonte, modificada por si mesma" e o usuário pode modificá- la ou esvaziá- la, e deve clicar no login. Ele não se conecta automaticamente, nem injeta o valor padrão no login web.

Os formulários pessoais salvos ou os interruptores de memória definem a prioridade: a senha é mantida vazia apenas quando o número da conta é salvo, e a senha compartilhada não é misturada; nem reentrar nem preencher o valor padrão após o fechamento da memória. Nem as alterações, vazios ou alterações nas configurações de memória na página atual acionam o recarga. Os autores adicionam ou modificam defaultValue não invalidam os formulários pessoais ou documentos de autenticação existentes. Os valores padrão só estão disponíveis para uso de UI, e os serviços de autenticação apenas enviam os valores de formulário confirmados por este usuário.
