# ショートドラマのおすすめ

ショートプレイの推奨事項は、モバイルビデオルールに適用されます。 `contentType: "video"` を設定し、 `enableDiscover: true` (デフォルト値) を保持します。 ショートプレイの推奨事項のみがソースによって提供されている場合、`discoverUrl` は省略可能で、 `enableSearch` は閉じられます。

## エントリーと通訳

- `recommendUrl` は最初の推薦です。 正常な URL のサポート、ページ ブレイクの型板、要求およびアドレス規則 `@js:` の目的。 目的は `method`、`headers` および `body` を指定することができます。
- `recommendUrl` は、作品の抽出のために `discover*` を引き続き使用しています。, `discoverNextUrl` 次のバッチをロードします。, と `chapter*` , `content*` ディレクトリと再生ソースを取得. デフォルトのカタログポータルは構成されていません `recommendUrl` .
- 同時に, `recommendFeed` , ショートプレイは、独立したマップの使用をお勧めします.

| `recommendFeed` フィールド | プロフィール |
| --- | --- |
| `list` | 推奨される応答全体に相対的な抽出物のリストを記入する必要があります。 |
| `title` | インターフェイスフィールド名は、セレクターによって決定されます。 |
| `id` | 作業を安定させます。 `url` 。 2つは少なくとも1つで構成されます。 |
| `url` | 作品の詳細やカタログ API . 完全なコレクションは、組み合わせて必要に応じてアクセスすることができます `chapter*` . |
| `poster` | アドレス、アドレス配列、または画像リソースオブジェクトをサポートするカバーを選択します。 |
| `media` | 直接再生できるショートビデオまたはプレビュー。 複数の値は、同じビデオの候補です [ビデオリソース](01-fields.md#video-resources)。 |
| `episodes` | `list`、`title`、`id`、`url`、`media`の地図を含む選択された演劇の完全なカタログ。 |
| `mediaRole` | 既に完全な単一ビデオである場合、外層 `media` は `full` に置くことができます。 詳細なアドレスとディレクトリルールが提供される場合でも、外層リソースは直接再生されます。 |
| `nextRequest` | 現在の応答を受信し、次のリクエストを生成するためのオプション拡張ルール。 |

3つのアドレスは異なるステージに対応します。 `url` カタログダウンロード `chapter*`、単一のコレクション `url` 再生情報のため `content*`, と `media` プレーヤーから直接利用できます。 相対アドレスは、対応するリクエストに対応する現在のアドレスに基づいています。

## シングルビデオとカーソル

以下は、完全なイラストルールです。 インターフェイスアドレスとセレナーは、実際のソースに置き換える必要があります。

```json
{
  "id": "example-short-clips",
  "name": "短视频推荐示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": {
    "url": "/api/shorts/feed",
    "method": "GET",
    "headers": {"Accept": "application/json"}
  },
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.media",
    "nextRequest": "@js:(() => { const data = JSON.parse(result); return data.cursor ? {url: '/api/shorts/feed?cursor=' + encodeURIComponent(data.cursor), method: 'GET'} : null; })()"
  }
}
```

IDs を安定させ、アドレスを再生するショートビデオのみが `url` を省略することができます。詳細なビデオを追加することができます。`url` 地図とセット `"mediaRole": "full"` 、ページはフルビデオのみを再生し続けます。

## インターフェイスのセットをEntire

`episodes.list` フルプレイリストは、現在の作業に相対的に取られています。 他の`episodes`フィールドは、単一のセットに相対的に抽出されます。 少なくとも`media`または`url` セットは、`media`で直接再生されます。 シングルセットでのみ `url` 、トップフロア `contentItems` 設定され、`contentUrl` リクエストを変換する必要があります。 プレイアドレスの変更後に同じセットを復元できるようにするために、安定した単セット `id` がマップされることをお勧めします。

```json
{
  "id": "example-embedded-series",
  "name": "内嵌剧集示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/series/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "poster": "@json:$.poster",
    "media": "@json:$.preview",
    "episodes": {
      "list": "@json:$.episodes[*]",
      "id": "@json:$.id",
      "title": "@json:$.title",
      "media": "@json:$.media"
    }
  }
}
```

## ページのリターン ボディかフル セット

推奨応答には、プレビューまたはプレイの一部のみが含まれている場合、完全なカタログは、作業`url`と既存の`chapter*`フィールドで入手されます。 次の仮定は、APIがアクティブなエントリを`videos`に戻す、各ポイントは単一のメッセージAPIのセットになります。

```json
{
  "id": "example-preview-with-details",
  "name": "预览与正片示例",
  "host": "https://example.com",
  "contentType": "video",
  "enableSearch": false,
  "recommendUrl": "/api/movies/feed",
  "recommendFeed": {
    "list": "@json:$.items[*]",
    "id": "@json:$.id",
    "title": "@json:$.title",
    "url": "@json:$.detailUrl",
    "poster": "@json:$.poster",
    "media": "@json:$.preview"
  },
  "chapterList": "@json:$.videos[*]",
  "chapterName": "@json:$.title",
  "chapterResult": "@json:$.url",
  "contentItems": "@json:$.media"
}
```

`chapterUrl` あなたは、作業を要求するためにスペースを残した場合 `url` . ディレクトリ API 変換する必要があります `chapterUrl` . あなたはプレビューを持っていないとき, クライアントは、ディレクトリをとり、最初のセットを再生します. あなたは、プレビューを構成するとき, ディレクトリは、独立してロードされ、検索することができます, プレビューと実際の部分は、個別に記録されます. ディレクトリは、あなたが1つのアクティブな部分を持っているとき、「完全なコピーを見る」のみが表示されます, そして、「完全な再生を見る」は、2つのエントリが、または複数のエントリが1つのポイントだけを再生します.

<a name="recommendation-pagination"></a>
## 再構成と検証

- `recommendFeed.nextRequest` スペースを離れるときに最初のバッチだけを要求します。それはアドレスの次のフル セットを抽出でき、また `@js:` 参照の現在の応答 `result` _Other Organizer URLor 要求される `null` 。同じソースは最初の要求を更新し、延長構成はカバーすることができます。 HTTP 方法および要求のボディは更新の規則によって指定されます。
- 空のバッチまたはバッチ全体が重複すると、新しいリクエストを持っている限り、カーソルに沿って続行できます。 一度に最大3つのバッチがロードされ、繰り返しリクエストが更新されます。 インターフェイスがランダムなコンテンツを返すたびに、たとえば、カーソルまたはページがインターフェイスによってサポートされているパラメーターを破棄する必要があります。
- 作業 ID の安定性、 Playbook ID と実際の応答のリンクを確認します。最初のチェック、空のバッチ、カーソルを繰り返し、エントリの完全部分と要求のディレクトリ。オフライン検証は、ルール構造のみを検証します。
