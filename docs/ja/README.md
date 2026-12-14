# TaleMix

小説・マンガを読み、動画を視聴し、音声を聴く。TaleMix ではルールを使ってコンテンツの提供元を追加できます。

[ルールガイド](../ja/rules/README.md) · [ルール例](../../rule_example/all.json)

**言語** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## ダウンロードとインストール

デバイスの利用可能なリリースを選択します。 ルールまたはサブスクリプションをインポートして、コンテンツソースを追加します。

- **Android** — ダウンロードリンクは準備中
- **iOS** — ダウンロードリンクは準備中

### ランタイムの要件

- Android 7.0以降(API 24)。 ストアの外にAPKをインストールすると、ファイルを開くアプリにインストール権限を付与する必要があります。
- iOS 13.0以降は、設定されたデプロイメントターゲットです。 1つが利用可能なときにリリースにリストされているディストリビューションリンクを使用してください。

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

## プロジェクトの特徴

- 小説やマンガを読んで、ビデオやショートドラマを見て、音楽やオーディオブックを聴く。
- ルールを通してコンテンツを発見し、検索します。 ルールは詳細、チャプターリスト、およびコンテンツを解析することができます。
- セレクター、リクエスト、ペジネーション、JavaScript 処理を JSON で構成します。
- ファイルをインポートするか、規則コレクションを購読します。 ルールの作者は、コレクションを独立して維持することができます。
- お気に入り、履歴、オフラインでサポートされているダウンロード、16のインターフェイス言語を使用します。

## はじめに

「見つける」で有効なソースを閲覧するか、「検索」で作品を探します。言語の変更やルール・購読の管理は「設定」から行えます。

## 定評者のための独立した出版

ルールの著者は、独自のソース、カテゴリ、検索行動、名前、アイコン、サブスクリプション、およびオプションのプロモーションを維持することができます。サブスクリプションURLを直接またはQRコードとして共有します。 TaleMixはルールを実行し、結果を表示します。

### ワークフローの公開

1. ルールを記述してテストします。JSON をパブリックリーチ可能な HTTPS アドレスに公開します。
2. 作者のプロモーションを追加するには、`adUrl` を別々の HTTPS URL にセットして、広告 JSON オブジェクトを返します。
3. TaleMix では、サブスクリプション URL を追加して、ルールをインポートします。
4. ルールを変更した後、 TaleMix でサブスクリプションを更新して、新しい設定を取得します。
5. 広告データを独立して維持します。 クライアントは、広告データを再び取得したときに変更を拾います。

> サブスクリプションと広告 URLs 別です。JSON エンドポイントは、`adUrl` ではなく、画像 URL 自体で使用できます。

### 著者の広告分野

| フィールド | 説明: |
| --- | --- |
| `version` | 必須整数, 現在 `1` . |
| `ads` | 必須配列。空の配列は、著者の広告がないことを意味します。 |
| `id` | 必須非空の識別子, 応答内で一意. |
| `placement` | 必須。`category_masonry`、`detail_card`、`reader_chapter_end`、または`video_preroll`を使用して下さい。 |
| `imageUrl` / `targetUrl` | イメージの広告は絶対HTTPS URLsを使用します。 |
| `videoUrl` | プレロールが必要です。HTTPS MP4リンクを使用してください。ほとんどの15秒で再生するクリップは、5秒後にスキップすることができ、再生が開始されていない場合は10秒後にタイムアウトすることができます。 |
| `posterUrl` | プリロール負荷中に表示されたオプションの絶対HTTPSイメージ。 |
| `title` | プレロール、カテゴリタイルで未使用のオプション、詳細とチャプターエンド広告のために必要です。 |
| `description` / `buttonText` | 細部および章端の広告のための任意テキスト。 |
| `openMode` | 任意。 `in_app` は TaleMix で、`external` はシステムに消えます。 デフォルトは `in_app` に。 |

推奨画像の比率は、カテゴリと1:1の5:7で、詳細とチャプターエンド広告です。異なる比率は、中央で刻まれています。各配置は最大5つの有効なエントリを読みます。付属の広告JSONは、フォーマットを実証するために、例URLsを使用します。

## ルール例

バンドルまたは個々のJSONファイルをダウンロードし、ルール管理からインポートします。 これらの例は、固定検索結果で元のデモコンテンツを使用しており、アカウントなしでフルフローを調べることができます。

[すべての4つの例](../../rule_example/all.json) · [小説](../../rule_example/novel.json) · [漫画](../../rule_example/manga.json) · [動画](../../rule_example/video.json) · [音声](../../rule_example/audio.json) · [著者の広告分野 JSON](../../rule_example/rule_ads.json)

バンドルされたルールは、ローカルのデモサーバを対象としています。このサイトをホスティングする際には、公開ベースURLをビルド時に設定して、ホストされたフィクスチャーを指すインポートファイルを生成します。

## ルール開発

完全なマニュアルおよびそのチャプターインデックスから始めましょう。 トピックには、フィールド、リクエスト、セレクター、JavaScript、ペジネーション、画像、認証、バックアップホスト、およびショートドラマの推奨事項が含まれます。 ダウンロード可能なサンプルを使用して、インポート形式を学びます。

[ルールガイド](../ja/rules/README.md)

- [ルールのフィールド一覧](../ja/rules/01-fields.md)
- [URL とリクエスト](../ja/rules/02-address-and-request.md)
- [セレクターと値の取得](../ja/rules/03-selectors-and-values.md)
- [JavaScript](../ja/rules/04-javascript.md)
- [ページ分割とセッション](../ja/rules/05-pagination-and-session.md)
- [画像リクエストと変換](../ja/rules/06-images-and-transforms.md)
- [ルールの完全な例](../ja/rules/07-examples.md)
- [トラブルシューティング](../ja/rules/08-troubleshooting.md)
- [ルール認証 v1](../ja/rules/09-authentication.md)
- [予備ホスト (backupHosts)](../ja/rules/10-backup-hosts.md)
- [ショートドラマのおすすめ](../ja/rules/11-short-drama-recommendations.md)

## AIエージェントでルールを書く

エージェントは、レポジトリのルールライティングスキルを読み取り、JSONのルールをドラフトしてチェックすることができます。エージェントが自動的にスキルを発見しない場合は、スキルファイルを明示的に読むようにしてください。

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### サンプルプロンプト

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

通常のJSON規則オブジェクトでバリデータを実行し、TaleMix内の実際の結果を確認します。

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## 使用法の声明

TaleMix はルールを実行し、ソースから取得されたコンテンツを表示します。 デモルールと著者の広告は、フォーマットを示しています。 ルールの著者は、ソース、プロモーション、および公開設定を担当しています。

## フィードバック

問題の報告には、アプリのバージョン、プラットフォーム、デバイスモデル、およびそれを再現するための手順が含まれます。 ルールの問題には、任意の資格情報を削除したフェイリングステージと最小限のルールが含まれます。

## このリポジトリについて

このリポジトリには、TaleMixリリースのリンク、スクリーンショット、ルールのドキュメント、および例が含まれています。 アプリケーションコードは別々に維持されます。
