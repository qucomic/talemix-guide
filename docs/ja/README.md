# TaleMix

小説・マンガを読み、動画を視聴し、音声を聴く。TaleMix ではルールを使ってコンテンツの提供元を追加できます。

[ルールガイド](../ja/rules/README.md) · [ルール例](../../rule_example/all.json)

**言語** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## ダウンロード

デバイスの利用可能なリリースを選択します。 ルールまたはサブスクリプションをインポートして、コンテンツソースを追加します。

- **Android** — ダウンロードリンクは準備中
- **iOS** — ダウンロードリンクは準備中

## スクリーンショット

| ホーム | 検索 | ショートドラマ |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="ホーム"> | <img src="../../screenshots/search.png" width="200" alt="検索"> | <img src="../../screenshots/shorts.png" width="200" alt="ショートドラマ"> |

| 履歴 | カテゴリ | 小説ビューア |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="履歴"> | <img src="../../screenshots/classify.png" width="200" alt="カテゴリ"> | <img src="../../screenshots/read.png" width="200" alt="小説ビューア"> |

| マンガビューア | 動画再生 | ダウンロード |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="マンガビューア"> | <img src="../../screenshots/play.png" width="200" alt="動画再生"> | <img src="../../screenshots/download.png" width="200" alt="ダウンロード"> |

## はじめに

「見つける」で有効なソースを閲覧するか、「検索」で作品を探します。言語の変更やルール・購読の管理は「設定」から行えます。

## ソースルールを書く

ガイドは最初のリクエストから読者またはプレーヤーに示されているコンテンツまでルールを通り抜けます。 フィールドがどのように一致するかを確認するために、例のバンドルを試してください。

## ルール例

バンドルまたは個々のJSONファイルをダウンロードし、ルール管理からインポートします。 これらの例は、固定検索結果で元のデモコンテンツを使用しており、アカウントなしでフルフローを調べることができます。

[すべての4つの例](../../rule_example/all.json) · [小説](../../rule_example/novel.json) · [漫画](../../rule_example/manga.json) · [動画](../../rule_example/video.json) · [音声](../../rule_example/audio.json)

バンドルされたルールは、ローカルのデモサーバを対象としています。このサイトをホスティングする際には、公開ベースURLをビルド時に設定して、ホストされたフィクスチャーを指すインポートファイルを生成します。
