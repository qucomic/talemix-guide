# TaleMix

用 TaleMix 阅读小说和漫画、观看视频、收听音频。导入规则即可添加内容来源。

[规则手册](../zh/rules/README.md) · [规则示例](../../rule_example/all.json)

**语言** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## 下载安装

按设备选择可用的安装包或商店入口。安装后，可以导入规则或订阅添加内容来源。

- **Android** — 下载地址待发布
- **iOS** — 下载地址待发布

### 运行要求

- Android 7.0 或以上（API 24）。从应用商店以外安装 APK 时，可能需要允许打开该文件的应用安装未知应用。
- iOS 项目配置的最低部署版本为 iOS 13.0。安装方式以发布版本列出的分发链接为准。

## 项目截图

| 首页 | 搜索 | 短剧 |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="首页"> | <img src="../../screenshots/search.png" width="200" alt="搜索"> | <img src="../../screenshots/shorts.png" width="200" alt="短剧"> |

| 历史 | 分类 | 小说阅读 |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="历史"> | <img src="../../screenshots/classify.png" width="200" alt="分类"> | <img src="../../screenshots/read.png" width="200" alt="小说阅读"> |

| 漫画阅读 | 视频播放 | 我的下载 |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="漫画阅读"> | <img src="../../screenshots/play.png" width="200" alt="视频播放"> | <img src="../../screenshots/download.png" width="200" alt="我的下载"> |

## 项目特色

- 阅读小说和漫画，观看视频和短剧，收听音乐和有声书。
- 通过规则发现和搜索内容，解析详情、章节列表和正文。
- 使用 JSON 配置选择器、请求、分页和 JavaScript 处理逻辑。
- 支持导入规则文件和订阅规则集合。规则作者可以独立维护自己的规则集合。
- 支持收藏、历史记录、适用内容的离线下载和 16 种界面语言。

## 快速开始

打开「发现」浏览已启用的来源，或在「搜索」中查找作品。进入「设置」可以切换界面语言、管理规则和订阅。

## 规则作者自主运营

规则作者可以自行维护内容源、分类、搜索逻辑、名称、图标、订阅和可选的推广内容。订阅链接可以直接分享，也可以通过二维码分享。TaleMix 执行规则并展示结果。

### 运营流程

1. 编写并测试规则，把规则 JSON 发布到公开可访问的 HTTPS 地址。
2. 如需推广内容，将 `adUrl` 设为返回广告 JSON 对象的独立 HTTPS 地址。
3. 在 TaleMix 中添加订阅链接，导入规则。
4. 更新规则后，在 TaleMix 中刷新订阅以获取新配置。
5. 广告数据可独立维护，客户端下次获取广告数据时会读取更新。

> 订阅与广告使用不同的地址。`adUrl` 应指向返回 JSON 的接口。

### 广告字段说明

| 字段 | 说明 |
| --- | --- |
| `version` | 必填整数，目前为 `1`。 |
| `ads` | 必填数组。空数组表示没有作者广告。 |
| `id` | 必填的非空标识符，在同一个响应内唯一。 |
| `placement` | 必填。使用 `category_masonry`、`detail_card`、`reader_chapter_end` 或 `video_preroll`。 |
| `imageUrl` / `targetUrl` | 图片广告使用绝对 HTTPS 地址。 |
| `videoUrl` | 前贴片广告必填，使用 HTTPS MP4 链接。最多播放 15 秒，5 秒后可跳过，10 秒内未开始播放则超时。 |
| `posterUrl` | 可选的绝对 HTTPS 图片地址，用于前贴片加载时的封面。 |
| `title` | 详情页和章末广告必填，前贴片可选，分类瀑布流不使用。 |
| `description` / `buttonText` | 详情页和章末广告的可选文字。 |
| `openMode` | 可选。`in_app` 在 TaleMix 内打开，`external` 交给系统打开。默认为 `in_app`。 |

分类广告建议使用 5:7 图片，详情页和章末广告建议使用 1:1 图片。其他比例按中心裁切。每个位置最多读取五条有效广告。广告示例里的地址用于展示格式。

## 规则示例

下载完整示例包或单个 JSON，在「规则管理」中导入。示例使用原创测试内容，搜索固定返回一个作品。

[所有四个例子](../../rule_example/all.json) · [小说](../../rule_example/novel.json) · [漫画](../../rule_example/manga.json) · [视频](../../rule_example/video.json) · [音频](../../rule_example/audio.json) · [广告字段说明 JSON](../../rule_example/rule_ads.json)

仓库内的规则默认使用本地演示服务。部署时把公开站点的根网址传给构建脚本，便可生成访问已部署示例的规则文件。

## 规则开发

从完整手册和章节索引入手。手册涵盖字段、请求、选择器、JavaScript、分页、图片、认证、备用域名和短剧推荐。可以下载示例查看导入格式。

[规则手册](../zh/rules/README.md)

- [规则字段字典](../zh/rules/01-fields.md)
- [地址与请求规则](../zh/rules/02-address-and-request.md)
- [选择器与取值规则](../zh/rules/03-selectors-and-values.md)
- [JavaScript 规则](../zh/rules/04-javascript.md)
- [分页、上下文与会话](../zh/rules/05-pagination-and-session.md)
- [图片请求、Base64/AES 解码与命名 JS](../zh/rules/06-images-and-transforms.md)
- [完整规则示例](../zh/rules/07-examples.md)
- [常见错误与排查](../zh/rules/08-troubleshooting.md)
- [规则认证 v1](../zh/rules/09-authentication.md)
- [备用域名 backupHosts](../zh/rules/10-backup-hosts.md)
- [短剧推荐规则](../zh/rules/11-short-drama-recommendations.md)

## 使用 AI 智能体辅助编写规则

可以让智能体读取仓库中的规则编写技能，协助起草和检查 JSON 规则。如果智能体无法自动发现该技能，可以在请求里指定文件路径。

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### 提示词示例

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

对单条 JSON 规则运行校验脚本，然后在 TaleMix 中验证实际结果。

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## 使用声明

TaleMix 执行规则并展示从来源获取的内容。示例规则和作者广告用于演示格式。规则作者对其发布的来源、推广内容与配置负责。

## 问题反馈

反馈时请附上应用版本、平台、设备型号和复现步骤。规则问题请注明失败环节，并提供已移除凭据的最小规则示例。

## 关于本仓库

本仓库收录 TaleMix 发布链接、截图、规则文档和示例。客户端代码单独维护。
