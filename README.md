# Andy Matuschak 公开笔记 —— 完整英文镜像归档

本仓库完整归档了 Andy Matuschak 在 <https://notes.andymatuschak.org/> 的公开工作笔记，内容未经改动。

- **来源地址：** <https://notes.andymatuschak.org/>
- **归档 / 抓取时间：** 首次请求 `2026-12-16T10:44:44Z`，末次请求 `2026-12-16T11:00:56Z`（ISO 8601 UTC）
- **归档笔记数：** **2003**
- **原始内容：** 每篇笔记的 `contentMarkdown` 均按 UTF-8 逐字节原样保存；可读的 `notes/<slug>.md` 只在正文前加了一小段 YAML front matter（`title`、`slug`、`source_url`、`fetched_at`），不会改动正文。

## 关于版权与仓库公开

抓取时，站点对批量再分发**没有明确的许可或授权声明**。因此归档最初只保存在私有 GitHub 仓库中，未公开发布；现在已获准公开。所有笔记的著作权仍归 Andy Matuschak 所有，每个文件都保留了原始链接和署名信息。

## 完整语料是如何发现的

站点没有面向读者的索引页。归档用到了所有可用入口，并做了交叉核对：

1. **站点 manifest：** `https://notes.andymatuschak.org/notes/manifest.json` —— 5,862 条标题/别名条目，对应 3,918 个唯一 slug 值。
2. **首页内嵌数据：** 首页内嵌带 `noteCache` 的 `notetower-initial-data` JSON，其中包含 *About these notes*；其规范 slug 已与 manifest 交叉核对。
3. **笔记页面：** 每个有效 slug 返回的 HTML 都带有 `notetower-initial-data` -> `noteCache[slug].data`，包含 `title`、`contentMarkdown`、`linkedNoteSlugs`、`backlinkedNotes`、`ctimeMillis`、`mtimeMillis`。这个 JSON 是 `contentMarkdown` 的权威来源。
4. **链接图闭合：** 每篇笔记中的每个 `[[target:::title]]` wikilink 和 `linkedNoteSlugs` 值都做了解析和检查。所有不在 manifest 中的目标都重新抓取过；多出来的目标全部返回 HTTP 404。
5. **未解析目标探测：** 所有 317 个无法解析到有效笔记的去重 wikilink 目标，都按其标题风格 URL 请求过；全部返回 HTTP 404，并列在 `links.json` 中。
6. **没有 sitemap / robots / 搜索索引：** `sitemap.xml` 和 `robots.txt` 返回 HTTP 404；站点前端直接用 manifest 做标题查找。归档抓取的是 `/notes/manifest.json` 的完整条目列表，而不只是首页或单篇笔记。

### manifest 数量核对

| 类别 | 数量 |
|---|---:|
| manifest 标题/别名条目 | 5,862 |
| manifest 中唯一 slug 值 | 3,918 |
| 已归档的公开有效笔记（HTTP 200 且带笔记数据） | 2,003 |
| 返回 HTTP 404 的 manifest 目标（不可用/未发布） | 1,915 |
| 探测过的未解析 wikilink 去重目标，全部 HTTP 404 | 317 |
| — 不在 manifest 中、在链接闭合阶段抓取的 slug 风格目标（全部 404） | 140 |
| — 单独探测的标题风格目标（全部 404） | 177 |

最终核实的数字见 `VERIFICATION.md`，每个已解析和未解析的链接目标见 `links.json`。

## 目录结构

```
.
├── README.md                  # 本文件
├── VERIFICATION.md            # 可重复执行的校验报告（由 verify.py 生成）
├── manifest.json              # 每篇笔记：slug、标题、内容 sha256、链接列表、fetched_at
├── links.json                 # 站内链接图、未解析目标、外部链接、不可用的 manifest 目标
├── stats.json                 # 每篇笔记的段落/非空行/块统计
├── index.md                   # 全部笔记的可浏览索引
├── notes/<slug>.md            # YAML front matter + 逐字节一致的 contentMarkdown
├── data/<slug>.json           # 来自 notetower-initial-data noteCache[slug].data 的原始笔记数据对象
├── data/_source/              # 原始源站 manifest、首页快照、来源元数据
├── data/_fetch_log.json       # 每次 HTTP 抓取的状态、尝试次数、时间戳、错误
├── data/_target_probe.json    # 未解析 wikilink 目标的 HTTP 状态
├── assets/                    # 笔记引用的已镜像图片和附件
│   └── manifest.json          # 资源 URL -> 本地路径、大小、sha256
└── scripts/
    ├── common.py              # 抓取/解析辅助函数
    ├── collect.py             # 礼貌采集器（manifest -> 笔记 -> 链接闭合 -> 探测 -> 构建）
    ├── build_archive.py       # 从原始数据构建派生文件
    └── verify.py              # 重新抓取全部笔记、比对哈希、写入 VERIFICATION.md
```

## 内容与完整性规则

- 没有做翻译、摘要、改写、规范化或空白清理。
- `notes/<slug>.md` 的 front matter 之后的正文逐字节等同于 `data/<slug>.json` 中按 UTF-8 编码的 `contentMarkdown`。
- `manifest.json` 为每篇笔记记录 `content_sha256`（UTF-8 `contentMarkdown` 的 SHA-256）。
- 站内链接在原始内容中保留原来的 `[[blockId:::title]]` 写法（以及其他原始 Markdown 链接语法）；`links.json` 记录解析出的链接图。
- 笔记内容引用的资源镜像到 `assets/` 下，原始 URL 映射在 `assets/manifest.json`。源站本身失效的资源引用会明确列为缺失，不会静默跳过。
- 文件名使用稳定的 slug（`data/<slug>.json`、`notes/<slug>.md`）；manifest 中的顺序是确定的（按 slug 排序）。

## 校验

在仓库根目录运行：

```bash
python scripts/verify.py
```

`verify.py`：

1. 检查每个预期文件是否存在，以及每个哈希是否与 `manifest.json` 一致；
2. 重新抓取源站**全部 2,003 篇有效笔记**，逐字节比对 `title` 和 `contentMarkdown` 的 SHA-256（必须是 0 缺失 / 0 不一致）；
3. 从存档内容重算每篇笔记的段落 / 非空行统计，检查锚点和截断迹象，并与 `stats.json` 比对；
4. 校验站内链接图，包括每个未解析目标；
5. 对确定性的渲染 HTML 笔记文本样本与 Markdown 内容进行比对，确认存档正文是完整笔记而不是预览；
6. 把完整报告写入 `VERIFICATION.md`；任何断言失败都会以非零状态码退出。

## 采集礼貌策略

- 明确的 User-Agent：`andy-matuschak-notes-archive/1.0`（附带仓库引用）。
- 低并发：4 个工作线程；全局限速器（两次请求开始之间 >= 120 ms）。
- 有界重试：最多 3 次重试，指数退避；每个非 200 状态和错误都记录在 `data/_fetch_log.json` 中（绝不静默跳过）。
