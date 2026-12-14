# ルールマニュアル

[ホーム](../README.md) · [English](../../en/rules/README.md) · [简体中文](../../zh/rules/README.md) · [繁體中文](../../zh-Hant/rules/README.md) · [日本語](../../ja/rules/README.md) · [한국어](../../ko/rules/README.md) · [Español (Latinoamérica)](../../es-419/rules/README.md) · [Português (Brasil)](../../pt-BR/rules/README.md) · [Bahasa Indonesia](../../id/rules/README.md) · [हिन्दी](../../hi-IN/rules/README.md) · [Tiếng Việt](../../vi/rules/README.md) · [ไทย](../../th/rules/README.md) · [Français](../../fr/rules/README.md) · [Русский](../../ru/rules/README.md) · [Filipino](../../fil/rules/README.md) · [Bahasa Melayu](../../ms/rules/README.md) · [العربية](../../ar/rules/README.md)

ルールはJSONオブジェクトです。 コンテンツを保存しませんが、代わりにコンテンツの取得方法を保存します。アドレス、リクエストモード、リストノード、フィールド選択、ページブレイクリンク、および必要なJavaScript 。

## ページからコンテンツまでの4つのフェーズ

| フェーズ | アドレスフィールド | リストフィールド | 主出力 |
| --- | --- | --- | --- |
| おすすめ商品 | `searchUrl` | `searchList` | `searchName` + `searchResult` |
| 新着情報 | `discoverUrl` | `discoverList` | `discoverName` + `discoverResult` |
| ショートプレイの推奨事項 | `recommendUrl` | `recommendFeed.list` または `discoverList` | 生産・ドラマ・流通情報 |
| コンテンツ | `chapterUrl` | `chapterList` | `chapterName` + `chapterResult` |
| テキスト | `contentUrl` | 別々のリストフィールドなし | `contentItems` |

前のフェーズの結果は後続フェーズに入力されます。

- Search/discovery `*Result` 通常、作業の詳細はアドレスです。 `itemOpenMode: "directContent"`、または直接のチャプターアドレスまたはメディアリンク。
- ディレクトリフェーズは、`chapterUrl` のこのアドレスに使用できます。空白の `chapterUrl` リクエストを直接残します。
- `chapterResult` は、各チャプターノードが解散するチャプターの結果であり、`contentUrl` で使用するためのアドレス、ID、または構造化された文字列であることができます。
- `chapterPayload` ディレクトリ応答で返された元のテキストデータは、現在のチャプターノードから抽出することができます。
- `chapterPayload` が有効な場合、本文リクエストを省略して `contentItems` で解析します。それ以外の場合は `contentUrl` にリクエストを送ります。空なら `chapterResult` を直接使います。

## 3種類のルール式

### 1. アドレスルール

URL を返すか、`searchUrl` 、`chapterUrl` 、`contentUrl` という単語でリクエストをスキップまたはスキップします。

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

詳しくはこちら [アドレスとルールの要求](02-address-and-request.md)。

### 要素を抽出するためのルール

`searchList`、`discoverList`、`chapterList` などのリストフィールドに JSON ノードの要素またはリストを返します。

```text
.book-list > li
//ul[@id="chapter-list"]/li
$.data.items[*]
```

### 3. 価値あるルール

テキスト、属性、HTML、URL、`searchName`、`chapterResult`、`contentItems` という単語でリストまたは構造化されたオブジェクトを返します。

```text
.title@text
a@href
#content@html
$.data.name
```

詳しくはこちら [セレクター&バリュー](03-selectors-and-values.md)。

## セレナーは、それを実行する人に対して相対的です。

- `searchList` / `discoverList` / `chapterList` は、実装全体に応答しました。
- `searchName`、`searchAuthor`、`searchResult`、等は、現在`searchList`要素を実行しています。
- `discover*` フィールドは、現在の `discoverList` 要素に対して実行されます。
- `chapterName`、`chapterResult`、`chapterPayload`、`chapterLock`、現在の`chapterList`要素の実行とは対照的に; `chapterResult`および`chapterPayload`、少なくとも1つは完了しました。
- `contentItems` テキストに関連して実行する応答; 結果に関連して、`chapterPayload` がある場所。
- 前の段階で返された各値に対して、選択した者のリアチェーンで`@js:`の値を選択します。

## 学習ルート

- ルールを書くだけです。[フィールド辞書](01-fields.md) → [セレクター](03-selectors-and-values.md) → [完全な例](07-examples.md)。
- 歌、ポッドキャスト、またはオーディオブック:[オーディオプレイリソース](01-fields.md#audio-playback)。
- ショートビデオ、プレビューまたはフルプレイ:[ショートプレイの推奨事項。](11-short-drama-recommendations.md)。
- POST のヘッダーか GBK 要求される:[アドレスとリクエスト](02-address-and-request.md)。
- 計算、復号化、API アセンブリが必要です。[JavaScript ルール](04-javascript.md)。
- 検索/カタログ/本文には、次のページがあります。[ページブレイクセッション](05-pagination-and-session.md)。
- コミックの画像は、レファまたはAESの復号化が必要です:[写真と変革](06-images-and-transforms.md)。
- 同じページには多くの描画ベッドや異なる図面があります。[コミックフォトラインと図面](06-images-and-transforms.md#manga-image-lines)。
- _その他の組織[頻繁なエラーとクエスト](08-troubleshooting.md)。

## 推奨と互換性

ドキュメントは2つのラベルを使用します。

- ** 推奨**: 現在のタイポロジー規則エンジンの明確性、例えば、構造化されたオブジェクト、構造化されたオブジェクト。
- ** 古いバージョンは互換性があります**: 古いルールESO /Ikanのインポートのために保持されている書き込み、例えば`@headers{...}`画像サフィックス、`searchKey`、`searchPage`。 新しいルールは使用できますが、これらの文字列プロトコルを拡張し続けることはお勧めしません。


## ログインとアクセスリクエスト

ログインのソース: 読む [認証設定を解除する](09-authentication.md). 新しい規則は `auth` を使用します; 認証コード Web サイトは `webview` + `cookieMode: "all"` を使用して、どの操作が `requiredFor` によってログインを必要とするかを宣言することができます。 実際の証拠は、クライアント側で独立してそれを維持することです。 章 `chapterLock` は元の構文を維持します。


バックアップドメイン構成 参照 [backupHosts : 共同配置と認証の制限](10-backup-hosts.md)。
