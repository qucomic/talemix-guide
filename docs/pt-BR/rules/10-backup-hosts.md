# Hosts alternativos (backupHosts)

Use apenas uma imagem espelhada do mesmo site que corresponda à sintaxe do caminho, ao ID de trabalho, ao ID de capítulo e à interface. Um site separado com o mesmo modelo, mas dados diferentes, devem ainda usar regras diferentes.

```json
{
  "host": "https://www.example.com",
  "backupHosts": ["https://mirror.example.net", "https://mirror.example.org"]
}
```

`backupHosts` pode ser omitido, até 8. Preencha uma fonte completa HTTP (S), excluindo caminhos, parâmetros, clipes, códigos de conta; repetir nomes de domínio serão pesados e removidos. HTTPS estação principal não permite HTTP nomes de domínio de backup. A página de edição pode ser preenchida com um nome de domínio para cada linha e um grupo é exportado.

## AutoSelection

- Quando a solicitação para dentro da estação de lançamento é lançada pela primeira vez, a estação principal e o nome do domínio de backup são emitidos com uma detecção leve e não suportada de GET . Use o parágrafo de resposta apenas, sem enviar uma pesquisa, login ou outra forma de negócio, e sem salvar a detecção Cookie. A primeira pessoa a retornar à resposta normal é selecionada, e o estado de erro, página de espaço de validação identificada não é uma resposta normal.
- A mesma regra também pede para compartilhar um endereço. A sessão atual usa uma cache de slides de 10 minutos e continua a solicitar uma extensão; ela não é repetida para cada imagem até que fique ociosa por um longo tempo, se a cache falhar, ou se for retestada por sua própria iniciativa. Re- seleccionar depois de re- activar a aplicação e definir manualmente a reserva.
- Apenas connects/timeout/ TLS avarias e 408, 502, 503, 504 pode desencadear uma re-seleção e um re-teste para o corpo não solicitado GET / HEAD . 401, 403, 404, 429, login/validação erro, e resolução de espaços em branco não irá desencadear um re-teste.
- Público JSON / Formulário POST Uma consulta também pode ser enviada uma vez para o domínio selecionado, mas não será reproduzida automaticamente como resultado de uma falha. Contém o número da conta, senha, frases de Token, um solicitante não transparente e outros efeitos colaterais. O endereço original é mantido por padrão e claramente autorizado em toda a fonte; é manualmente fixo e não contorna o limite de autenticação. `auth` O endereço da instrução é especificado.
- A primeira página da detecção não é uma validação da página de negócios: se a primeira página falhou (por exemplo, o acesso requer códigos de login ou autenticação), o endereço original é mantido para tentar a solicitação de negócios; o usuário também pode corrigir manualmente o nome de domínio conhecido. A detecção mede apenas a resposta atual e não garante uma taxa de absorção ou consistência de conteúdo subsequente.

## Endereço e certificado

Apenas a fonte na lista principal de estação/reforço é solicitada para ser reescrita, com o caminho real, código, parâmetros e clipes retidos; o link relativo continua a ser analisado a partir da atual baseUrl e a camada de transferência é removida para a fonte selecionada. Terceiros CDN , API externo não reescrever. Fotos de estação e recursos atuais permanecem no mesmo endereço; terceiros diretamente acessados dentro da página original ou recurso URL não expandem esta lista.

Muda antes da autenticação ser injectada. Cookie, Autoration, Host e o cabeçalho de autenticação declarado não são enviados da fonte original; o cabeçalho de autenticação é reavaliado de acordo com o objetivo real `auth.inject.origins` e pathPrefix , e o Cookie é mantido de acordo com a respectiva fonte. O nome do domínio de cópia de segurança não entra automaticamente no intervalo de confiança de autenticação. Se estiver em vigor um estado de autenticação ou parâmetro sensível, a selecção automática exclui outras fontes não autorizadas e mantém a fonte original; o pedido sensível é por omissão para reter o endereço original. Uma selecção manual de outras fontes que não estejam autorizadas poderá indicar de volta à estação principal ou refinar a configuração de autenticação; poderá ser necessário um ponto de entrada independente dessa fonte. Se a assinatura depender do nome do domínio, o autor deverá verificar o sinónimo de assinatura do nome do domínio alvo e não pode confiar na substituição do Host.

## Selecção Manual

Nos menus “Mais” geridos pelas regras, as regras com um nome de domínio de backup aparecerão como “seleção de fios”. Apoiando a estação principal automática, fixa ou o nome de domínio de backup fixo mostrarão linhas e endereços de uso atuais, podendo ser retestados em modo automático. Corrigidos e depois não saltam automaticamente. Regras protegidas continuam a ocultar nomes de domínio e exibem apenas números de linha fixa: linha 1 (estação principal), linha 2 ... .

As configurações manuais são salvas por regras e configuração do nome de domínio mestre, e a regra JSON não é gravada de volta. A seleção fixa antiga não é seguida quando o nome de domínio principal é alterado.

## Política padrão para as regras de autenticação

`auth` (incluindo as regras de login antigo compatíveis URL ) são configurados para usar a estação principal por padrão, sem detectar ou mudar automaticamente a linha de backup. Os usuários ainda podem definir a linha manualmente em "seleção de linha"; o certificado de autenticação deve atender às origens do alvo/ limite pathPrefix, e Cookie não irá copiar em todo o domínio. A regra de autenticação não configurada mantém seleção automática de mérito.

Configure apenas quando o usuário tiver confirmado o sistema de autenticação de compartilhamento de espelhos `auth.allowHostSwitch: true` And... `auth.inject[].origins` ou WebView Entrada de login. `origins` Indica claramente as fontes alternativas permitidas. Duas não são necessárias. `allowHostSwitch` é um valor booleano opcional, padrão false, não estende a confiança de orgins; a solicitação de autenticação automatizada ainda está pendente no limite pathPrefix. Mude a cache de linha antiga e a seleção manual para falhar e reaplicar a política padrão. As requisições de login originais ainda estão usando o endereço de login explicitamente configurado da autenticação.
