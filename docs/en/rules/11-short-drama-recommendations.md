# Short-drama recommendations

Short play recommendations apply to mobile video rules. Set `contentType: "video"` and retain `enableDiscover: true` (default value). If only short play recommendations are provided by the source, `discoverUrl` can be omitted and `enableSearch` closed.

## Entry and interpretation

- `recommendUrl` is the first recommendation. Supports normal URL, page break templates, object of request and address rule `@js:`. The object can be designated `method`, `headers` and `body`.
- Only `recommendUrl` continues to use `discover*` for extracting works, `discoverNextUrl` for loading the next batch, and `chapter*`, `content*` for acquiring directories and playing sources. The default cataloguing portal is not configured `recommendUrl`.
- At the same time, `recommendFeed`, the short play recommends the use of an independent map.

| `recommendFeed` Fields | Role |
| --- | --- |
| `list` | It is necessary to fill out the list of extracts relative to the entire recommended response. |
| `title` | The interface field name is determined by the selector. |
| `id` | Stabilizes the work. `url`. The two are configured at least one. |
| `url` | Details of the work or catalogue API. The full collection can be accessed as needed in conjunction with `chapter*`. |
| `poster` | Select the cover to support the address, address array or picture resource object. |
| `media` | Short video or preview that can be played directly. Multiple values are candidates for the same video [Video Resources](01-fields.md#video-resources)。 |
| `episodes` | A full catalogue of selected plays containing `list`, `title`, `id`, `url`, `media` maps. |
| `mediaRole` | The outer layer `media` can be set to `full` when it is already a complete single video. Even if detailed address and directory rules are provided, the outer layer resources are played directly. |
| `nextRequest` | Optional extension rules to receive the current response and generate the next request. |

The three addresses correspond to different stages. The work `url` is available for Catalogue `chapter*`, a single collection `url` for playback information `content*`, and `media` is available directly from the player. The relative address is based on the current address responding to the corresponding request.

## Single video and cursor

The following is the full illustrative rule. The interface address and the chooser need to be replaced by the actual source.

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

Only short videos that stabilize IDs and play addresses can be omitted `url`. You can add the full video to the details page. `url` Map and Set `"mediaRole": "full"`, the page continues to play only the full video.

## Entire set of interfaces

`episodes.list` The full play list is taken relative to the current work. Other `episodes` fields are extracted relative to a single set. At least `media` or `url` per set is played directly at `media`. Only in a single set `url`, top floor `contentItems` is configured and configured `contentUrl` is required to convert the request. It is recommended that the stable monoset `id` be mapd to allow the same set to be restored after the play address changes.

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

## Details Page Return Body or Full Set

If the recommended response contains only previews or part of the play, complete catalogues are obtained with the work `url` plus the existing `chapter*` fields. The following assumption is that the details API return the active entry with `videos`, each of which points to a single set of messages API.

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

`chapterUrl` When you leave a space to request the work `url`. The directory API needs to be converted using `chapterUrl`. When you do not have a preview, the client takes the directory and plays the first set. When you configure the preview, the directory can be independently loaded and retried, the preview and the actual piece progress recorded separately. The directory only shows the "watch full copy" when you have one active piece, and the "watch full play" is shown in two or more episodes. Only one full direct play source is provided without the two entry points.

<a name="recommendation-pagination"></a>
## Reconsideration and Validation

- `recommendFeed.nextRequest` Only the first batch is requested when you leave space. It can extract the next full set of addresses and it can also be used `@js:` Read Current Response `result`_Other Organiser URLor requested by `null`. The same source renews the first request and the extension configuration can be covered.HTTP The method and the body of the request are specified by the rule of renewal.
- When an empty batch or entire batch is duplicated, you can continue along the cursor as long as you have new requests. A maximum of three batches will be loaded at a time and repeated requests will be renewed. Each time the interface returns random content, it will also be necessary to distinguish between requests, for example, from the cursor or page break parameters supported by the interface.
- Verify the stability of the work ID, playbook ID and links in the actual response. Check the first, empty batches, repeat the cursor, the complete piece of the entry and the directory on demand. Offline verification only validates the rule structure.
