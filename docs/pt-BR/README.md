# TaleMix

Leia romances e mangá. Assista vídeos. Ouça áudio. TaleMix reúne essas experiências em um aplicativo com fontes que você pode adicionar através de regras.

[Guia de regras](../pt-BR/rules/README.md) · [Exemplos de regras](../../rule_example/all.json)

**Idioma** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## Download e instalação

Escolha uma versão disponível para o seu dispositivo. Importar uma regra ou assinatura para adicionar fontes de conteúdo.

- **Android** — Link de download pendente
- **iOS** — Link de download pendente

### Requisitos em matéria de tempo de execução

- Android 7.0 ou posterior (API 24). Instalar um APK fora de uma loja pode exigir permissão de instalação para o aplicativo que abre o arquivo.
- iOS 13.0 ou posterior é o alvo de implantação configurado. Use o link de distribuição listado para o lançamento quando um estiver disponível.

## Capturas de tela

| Início | Buscar | Minidramas |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="Início"> | <img src="../../screenshots/search.png" width="200" alt="Buscar"> | <img src="../../screenshots/shorts.png" width="200" alt="Minidramas"> |

| Histórico | Categorias | Leitor de romances |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="Histórico"> | <img src="../../screenshots/classify.png" width="200" alt="Categorias"> | <img src="../../screenshots/read.png" width="200" alt="Leitor de romances"> |

| Leitor de mangá | Reprodutor de vídeo | Meus downloads |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="Leitor de mangá"> | <img src="../../screenshots/play.png" width="200" alt="Reprodutor de vídeo"> | <img src="../../screenshots/download.png" width="200" alt="Meus downloads"> |

## Recursos do projeto

- Leia romances e mangá, assista vídeo e dramas curtos, e ouça música ou audiolivros.
- Descubra e pesquise o conteúdo através de regras. As regras podem processar detalhes, listas de capítulos e conteúdo.
- Configure seletores, solicitações, paginação e processamento JavaScript em JSON .
- Importar um arquivo ou assinar uma coleção de regras. Os autores de regras podem manter suas coleções de forma independente.
- Use favoritos, histórico, downloads offline onde suportado, e 16 idiomas de interface.

## Primeiros passos

Abrir o Descobrir para procurar fontes habilitadas, ou usar o Procurar para encontrar um título. Abrir Configurações para alterar o idioma da interface ou gerenciar regras e assinaturas.

## Publicação independente para autores de regras

Autores de regras podem manter suas próprias fontes, categorias, comportamento de busca, nomes, ícones, assinaturas e promoções opcionais. Compartilhe uma assinatura URL diretamente ou como um código QR. TaleMix executa as regras e exibe os resultados.

### Fluxo de trabalho de publicação

1. Escreva e teste suas regras. Publique seu JSON para um endereço acessível ao público HTTPS.
2. Para adicionar uma promoção de autor, defina `adUrl` para um HTTPS URL separado que retorna o objeto ad JSON.
3. Em TaleMix , adicione a assinatura URL para importar as suas regras.
4. Após alterar as regras, atualize a assinatura em TaleMix para obter a nova configuração.
5. Mantenha os dados de anúncio de forma independente. O cliente capta as alterações quando obtém os dados de anúncio novamente.

> A assinatura e ad URLs são separadas. Use um endpoint JSON para `adUrl` , em vez da imagem URL em si.

### Campos de anúncios do autor

| Campo | Designação das mercadorias |
| --- | --- |
| `version` | Número inteiro necessário, atualmente `1` . |
| `ads` | Array necessário. Um array vazio significa que não existem anúncios de autor. |
| `id` | Identificador não vazio exigido, único dentro da resposta. |
| `placement` | Use `category_masonry` , `detail_card` , `reader_chapter_end` , ou `video_preroll` . |
| `imageUrl` / `targetUrl` | Os anúncios de imagem usam absoluto HTTPS URLs . |
| `videoUrl` | Necessário para pré-rolagem. Use um link HTTPS MP4. Clips jogar por no máximo 15 segundos, pode ser pulado após 5 segundos, e o tempo fora após 10 segundos se a reprodução não começou. |
| `posterUrl` | Opcional imagem absoluta HTTPS mostrado enquanto as cargas pré-rolo. |
| `title` | Necessário para anúncios detalhados e de fim de capítulo, opcional para pré-roll, não utilizado em azulejos de categoria. |
| `description` / `buttonText` | Texto opcional para anúncios detalhados e de fim de capítulo. |
| `openMode` | Opcional. `in_app` abre em TaleMix, enquanto `external` mãos fora para o sistema. Predefinições para `in_app` . |

Razões de imagem recomendadas são 5:7 para categorias e 1:1 para detalhes e anúncios de fim de capítulo. Razões diferentes são centradas no centro. Cada colocação lê até cinco entradas válidas. O ad incluído JSON usa o exemplo URLs para demonstrar o formato.

## Exemplos de regras

Baixe o pacote ou um arquivo JSON individual e importe-o do gerenciamento de regras. Estes exemplos usam conteúdo de demonstração original com um resultado de pesquisa fixo, para que você possa inspecionar o fluxo completo sem uma conta.

[Todos os quatro exemplos](../../rule_example/all.json) · [Romances](../../rule_example/novel.json) · [Mangá](../../rule_example/manga.json) · [Vídeos](../../rule_example/video.json) · [Áudio](../../rule_example/audio.json) · [Campos de anúncios do autor JSON](../../rule_example/rule_ads.json)

As regras empacotadas visam o servidor de demonstração local. Ao hospedar este site, defina o URL da base pública em tempo de compilação para gerar arquivos de importação que apontem para suas instalações hospedadas.

## Desenvolvimento de regras

Comece com o manual completo e seu índice de capítulo. Tópicos incluem campos, requisições, seletores, JavaScript , paginação, imagens, autenticação, hosts de backup e recomendações de curto-drama. Use as amostras para download para aprender o formato de importação.

[Guia de regras](../pt-BR/rules/README.md)

- [Referência de campos](../pt-BR/rules/01-fields.md)
- [Endereços e requisições](../pt-BR/rules/02-address-and-request.md)
- [Seletores e valores](../pt-BR/rules/03-selectors-and-values.md)
- [JavaScript](../pt-BR/rules/04-javascript.md)
- [Paginação e sessões](../pt-BR/rules/05-pagination-and-session.md)
- [Imagens e transformações](../pt-BR/rules/06-images-and-transforms.md)
- [Exemplos completos](../pt-BR/rules/07-examples.md)
- [Solução de problemas](../pt-BR/rules/08-troubleshooting.md)
- [Autenticação de regras v1](../pt-BR/rules/09-authentication.md)
- [Hosts alternativos (backupHosts)](../pt-BR/rules/10-backup-hosts.md)
- [Recomendações de minidramas](../pt-BR/rules/11-short-drama-recommendations.md)

## Regras de escrita com um agente de IA

Um agente pode ler a habilidade de escrita de regras do repositório para redigir e verificar as regras JSON. Se o agente não descobrir habilidades automaticamente, peça-lhe para ler o arquivo de habilidade explicitamente.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### Prompt de exemplo

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

Execute o validador em um objeto de regra JSON comum, em seguida, verifique os resultados reais dentro de TaleMix .

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## Declaração de uso

TaleMix executa regras e exibe conteúdo recuperado de suas fontes. As regras de demonstração e anúncios do autor ilustram o formato. Autores de regras são responsáveis pelas fontes, promoções e configurações que publicam.

## Feedback

Ao relatar um problema, inclua a versão do aplicativo, plataforma, modelo de dispositivo e passos para reproduzi-lo. Para um problema de regra, incluir o estágio de falha e uma regra mínima com quaisquer credenciais removidas.

## Sobre este repositório

Este repositório contém links de versão TaleMix, capturas de tela, documentação de regras e exemplos. O código da aplicação é mantido separadamente.
