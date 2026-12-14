# 规则手册

[首页](README.md) · **语言** · [English](../en/rules.md) · [简体中文](../zh/rules.md) · [繁體中文](../zh-Hant/rules.md) · [日本語](../ja/rules.md) · [한국어](../ko/rules.md) · [Español (Latinoamérica)](../es-419/rules.md) · [Português (Brasil)](../pt-BR/rules.md) · [Bahasa Indonesia](../id/rules.md) · [हिन्दी](../hi-IN/rules.md) · [Tiếng Việt](../vi/rules.md) · [ไทย](../th/rules.md) · [Français](../fr/rules.md) · [Русский](../ru/rules.md) · [Filipino](../fil/rules.md) · [Bahasa Melayu](../ms/rules.md) · [العربية](../ar/rules.md)

规则描述 TaleMix 如何从来源查找、解析并展示内容。本手册说明常用字段、测试流程和排查方法。

## 导入和测试

打开设置, 然后是规则管理 。 使用导入来选择 JSON 文件。 您可以在导入对话框中粘贴 JSON 。 导入示例捆绑, 启用您想要的规则, 并在规则调试中尝试后再编辑它 。

JSON 文件可以包含一个规则对象或一系列规则对象。给每个规则一个独特的标识符和一个可读名称。独立测试搜索和发现,然后按此顺序检查章节和内容。

## 规则领域和内容流动

使用稳定的标识符、 显示名称、 源 URL 和 内容类型。 启用单独搜索和发现。 下面的字段名称是字串 JSON 密钥 。

搜索和发现生成一个标题和一个结果地址。地址默认打开了细节页。章节规则将该页变成章节链接。内容规则将章节响应变为文本、图像或可播放媒体。

如果章节请求字段是空的,引擎可以使用选定的工作地址。如果内容请求字段是空的,引擎可以使用选定的章节地址。对于单个可播放项目,直接内容模式可以跳过章节列表。

```text
id · name · host · contentType
searchList → searchName + searchResult
discoverList → discoverName + discoverResult
chapterList → chapterName + chapterResult
contentItems
```

## 地址和请求

地址可以是绝对的,也可以是相对源的。引擎在生成这些地址的响应中解决相对结果。用关键词和页面变量构建查询。添加一个发现条目,确认其选择打开了预期的URL。

当一个端点需要一个 HTTP 方法、 信头或一个超出简单 URL 的机构时使用请求对象。 当一个旧源需要时, 请将请求和响应编码分开 。 请检查规则调试中的最后 URL 和状态 。

```text
"searchUrl": "/search?q=$keyword&page=$page"
category::all::/catalog
```

## 选择者和数值

使用 CSS 来匹配 HTML 列表并提取文本或属性 。 字段选择器运行于每个结果节点, 因此一个对整页工作的选择器可能不会在项目内产生任何效果 。 XPath 和 JSONPath 也支持合适的响应类型 。

检查标题和结果选择器返回同一项目的值。 文本、 链接和图像有不同的提取器。 对于 JSON 响应, 请在写入路径前检查真实结构 。

```text
.item
.title@text
a@href
img@src
$.items[*]
```

## JavaScript 处理

当请求或提取的值需要选择者无法表达的转换时使用 JavaScript。先测试选择者,然后添加所需的最小的转换。返回接收字段所期望的类型值 。

共享的帮助者可以在会话脚本中声明。 保持输入清晰, 并且不包含脚本和示例。 字段转换可以接收当前提取的值 。

```text
loadJs
.title@text@js:String(result).trim()
```

## 休会和会话

下一页字段应该从当前响应中返回一个实际的下一个地址。当地址为空时停止。测试前两页和最后一页以获取重复的结果、重复的光标或返回第一页的链接。

在同一规则流中保持对会话的依赖步骤。 如果结果只在重新打开浏览器后才有效, 请检查请求是否需要相同的规则会话, 以及源代码是否需要登录 。

```text
searchNextUrl · discoverNextUrl
chapterNextUrl · contentNextUrl
```

## 小说、漫画、视频和音频

小说规则返回可读文本。 漫画规则返回图像 URL 或图像资源对象。 读者保留规则返回的顺序, 所以在添加 pagination 或图像转换前检查页面顺序 。

视频和音频规则可以返回一个可播放的媒体URL或一个支持的资源对象。嵌入玩家和可播放的媒体文件的网页是不同的产出。检查媒体请求、格式以及玩家中需要的任何标题。

一个图像资源可以指定一个 URL 和信头。 只有在源代码需要时, 并且客户端支持该修改时, 才会添加一个图像转换 。 在允许额外处理之前, 以工作化的普通图像规则开始 。

```text
"contentType": "novel" | "manga" | "video" | "audio"
"itemOpenMode": "directContent"
{ "url": "/page.png", "headers": {} }
```

## 站点认证

一个规则可以描述一个站点的登录方法。认证对象定义了该方法及其适用之处。终端用户通过应用程序的规则登录流程输入证书。

保留密码、 会话 cookie 和共享 JSON 中的访问令牌。 使用明确信任的 HTTPS 源头来验证请求, 并对照您管理的一项服务测试登录流 。

```text
auth.version
auth.entries
auth.inject
```

## 备份主机

仅在备份主机服务于同一源结构时才设置备份主机。 请单独验证其 URL、 选择器和媒体响应。 请将签名和源限制范围保持到它们设计的终点 。

```text
backupHosts
```

## 短片建议

短剧建议使用视频规则。设置推荐条目地址并映射种子项目。专用种子可以映射预览、插曲列表和光标;更简单的规则可以在输出与种子匹配时重新使用发现字段。

```text
recommendUrl
recommendFeed
```

## 麻烦的解决

从第一个失败阶段开始。 请检查请求 URL 和状态, 然后验证列表选择器、 项目字段和最终内容选择器。 使用保存的样本响应比较一个失败项目 。

对于空结果,请检查服务器是否返回了登录页面,错误页面,或者不同的响应格式. HTTP 状态成功不能保证响应包含内容.

共享错误报告时, 包括应用程序版本、 内容类型、 失败的阶段, 以及最小规则或编辑的响应 。 删除私有地址和证书 。

## 下载规则示例

这些样板规则使用 CSS 选择器和简单的 HTML 定点器。 读取每个内容类型的 JSON, 或导入组合捆绑 。

[所有四个例子](../../rule_example/all.json) · [小说](../../rule_example/novel.json) · [漫画](../../rule_example/manga.json) · [视频](../../rule_example/video.json) · [音频](../../rule_example/audio.json)

仓库内的规则默认使用本地演示服务。部署时把公开站点的根网址传给构建脚本，便可生成访问已部署示例的规则文件。
