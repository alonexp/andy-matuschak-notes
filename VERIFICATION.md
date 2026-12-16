# 校验报告

- 生成时间：`2026-12-16T12:32:59Z`
- 来源：<https://notes.andymatuschak.org/>
- 归档快照：笔记抓取时间 `2026-12-16T10:44:44Z` 至 `2026-12-16T11:00:56Z`
- **结论：PASS**
- 断言失败数：**0**
- 归档笔记数：**2003**

## 1. 本地字节级完整性

| 检查项 | 结果 |
|---|---:|
| `notes/<slug>.md` 期望 / 实际文件数 | 2003 / 2003 |
| `data/<slug>.json` 期望 / 实际文件数 | 2003 / 2003 |
| `notes/<slug>.md` 逐字节校验通过（front matter + 原始 `contentMarkdown`） | 2003 / 2003 |
| `data/<slug>.json` 笔记对象已检查 | 2003 / 2003 |
| Manifest / data 内容 SHA-256 不一致 | 0 |
| `notes/<slug>.md` 字节不一致 | 0 |
| Data JSON 结构问题 | 0 |
| `stats.json` 本地重算不一致 | 0 |

每个可读笔记文件都严格等于 `front_matter(title, slug, source_url, fetched_at)` 后接原始 UTF-8 `contentMarkdown` 字节，未做任何规范化。

## 2. 全量源站重新抓取比对

每篇已归档的有效笔记都从 `https://notes.andymatuschak.org/<slug>` 重新抓取；从新页面的 `notetower-initial-data` 中提取 `title` 和 `contentMarkdown`，按 SHA-256 比对。

| 检查项 | 数量 |
|---|---:|
| 笔记尝试数 | 2003 / 2003 |
| HTTP 200 且成功解析笔记数据 | 2003 |
| 重新抓取时缺失 / 无法读取 | 0 |
| 标题不一致 | 0 |
| 标题 SHA-256 不一致 | 0 |
| `contentMarkdown` SHA-256 不一致 | 0 |
| `contentMarkdown` 字节长度不一致 | 0 |
| 新抓内容与存档段落/统计不一致 | 0 |

**结果：0 篇缺失、0 篇不一致、0 篇截断。**

## 3. 覆盖证明（无静默遗漏）

发现入口与数量核对：

- `https://notes.andymatuschak.org/notes/manifest.json`：**5,862** 条标题/别名条目 -> **3,918** 个唯一 slug 值。
- 已归档的公开有效笔记（HTTP 200 且带笔记数据）：**2,003**。
- 返回 HTTP 404 的 manifest slug 值（不可用/未发布）：**1,915**；每一条都记录在 `links.json` 的 `manifest_unavailable_targets` 下，并附带别名。
- 首页内嵌的 *About these notes* `noteCache` 条目对应规范 slug `zWfAoTKF7wKKivTbh7kQLPK`（已归档，且可通过其规范 URL 访问）。
- 链接图闭合：所有笔记中的 `[[target:::title]]` wikilink 和站内绝对链接均已解析并核对。
- Wikilink 出现次数：**5,879**；解析到有效笔记：**5,290**；未解析：**589** 次，涉及 **317** 个去重目标。
- 指向 `notes.andymatuschak.org` 的站内绝对 Markdown/autolink 出现次数：**77**；已解析：**77**；未解析：**0**。
- 所有 **317** 个未解析的 wikilink 去重目标都按其标题风格 URL 查询过，均返回 HTTP **404**；每个目标都列在 `links.json` 中，包含状态、出现次数和来源 slug（从未静默丢弃）。
- 源站的 `sitemap.xml` 与 `robots.txt` 均返回 HTTP 404；站点前台没有单独的搜索索引端点——`/notes/manifest.json` 就是站点自己的标题/别名索引。
- 源站 `/notes/manifest.json` 复核：状态 200，条目数 5862，唯一 slug 数 3918，与抓取时相比未变化：True。

Manifest 数量核对：

| 类别 | 数量 |
|---|---:|
| Manifest 标题/别名条目 | 5,862 |
| Manifest 中的唯一 slug 值 | 3,918 |
| 已归档有效笔记 | 2,003 |
| 返回 HTTP 404 的 manifest 目标 | 1,915 |
| 额外探测的未解析 wikilink 目标（不在 manifest 中），全部 404 | 317 |

## 4. 段落 / 块统计与截断检查

定义：`paragraphs` = `contentMarkdown` 中由一个或多个空行分隔的非空块；`nonempty_lines` = 至少包含一个非空白字符的行。逐笔记数值保存在 `stats.json`（`per_note`）。

| 指标 | 总计 | 最小 | 中位数 | 均值 | 最大 |
|---|---:|---:|---:|---:|---:|
| 段落块 | 17,415 | 1 | 6 | 8.69 | 179 |
| 非空行 | 26,452 | 1 | 8 | 13.21 | 243 |
| 字符数 | 4,350,788 | 10 | 1,092 | 2,172.14 | 48,435 |
| UTF-8 字节数 | 4,411,938 | 10 | 1,109 | 2,202.67 | 49,263 |
| 标题 | 3,503 | 1 | 1 | 1.75 | 32 |
| 列表项 | 5,979 | 0 | 0 | 2.99 | 135 |
| 引用块行 | 1,384 | 0 | 0 | 0.69 | 41 |
| 代码围栏行 | 332 | 0 | 0 | 0.17 | 2 |
| Wikilink 出现次数 | 5,879 | 0 | 2 | 2.94 | 71 |

- 以换行符结尾的笔记：**2,003 / 2,003**；末尾没有换行的笔记：**0**。
- 末尾换行符数量分布：`{'3': 81, '5': 1919, '7': 3}`。
- 包含 U+FFFD 替换字符的笔记：**0**；包含 NUL 的笔记：**0**。
- 段落块为零的笔记：**0**。
- 每篇笔记的完整源站哈希 + 字节长度均匹配，确认相对源站没有截断；新的段落/统计重算与每篇笔记的存档统计一致。

## 5. 链接解析统计

| 类别 | 数量 |
|---|---:|
| 站内链接出现次数（wikilink + 站内绝对链接） | 5,956 |
| — `[[target:::title]]` wikilink 出现次数 | 5,879 |
| — 指向 `notes.andymatuschak.org` 的绝对 Markdown/autolink 出现次数 | 77 |
| 已解析的站内出现次数 | 5,367 |
| 未解析的站内出现次数 | 589 |
| 未解析 wikilink 去重目标数（均 HTTP 404） | 317 |
| Manifest 不可用 slug 目标数（均 HTTP 404） | 1,915 |
| 外部 Markdown/autolink 出现次数（http/https/mailto） | 2,796 |
| 外部唯一 URL 数 | 2,392 |
| 其他协议 / 未解析相对链接出现次数（orbit:、message:、urn:、file:、损坏的相对链接） | 2,339 |
| 入站已解析站内链接为零的笔记数 | 614 |
| 出站已解析站内链接为零的笔记数 | 675 |
| 从 *About these notes* 经有向已解析链接可达的笔记数 | 1,114 / 2,003 |
| 从 *About these notes* 经有向链接不可达的笔记数（仍在 manifest 中且已归档） | 889 |

所有已解析目标都存在于 `notes/<slug>.md`；所有未解析目标都明确列在 `links.json` 中（`unresolved_targets`、`manifest_unavailable_targets`、`other_or_relative_links`、`relative_unresolved_links`、`empty_url_links`）。

## 6. 渲染文本抽样比对

确定性抽样 **18** 篇笔记（包含 About、最短/最长、段落最多、站内链接最多、资源最多、含 HTML 图片的笔记，以及随机种子 20261216）。从新抓取 HTML 页面的 `<div class="MarkdownContainer">` 提取渲染后的笔记文本，与存档 Markdown 正文的纯文本转换结果比对（token 多重集覆盖率、字符数比值、尾部匹配）。通过条件：找到容器、token 覆盖率 >= 0.98、尾部匹配、比值在 [0.95, 1.05] 内。

| Slug | 标题 | Markdown 字符数 | 渲染字符数 | 比值 | Token 覆盖率 | 尾部匹配 | 结果 |
|---|---|---:|---:|---:|---:|---|---|
| `zWfAoTKF7wKKivTbh7kQLPK` | About these notes | 1,514 | 1,155 | 1.000 | 1.0000 | True | PASS |
| `z6o812Byd7FbDk3t6bPTa5d` | PDF | 10 | 3 | 1.000 | 1.0000 | True | PASS |
| `z7EuuFrSgYUU9hykNZJJPUP` | CHI | 10 | 3 | 1.000 | 1.0000 | True | PASS |
| `z5C2p9LqYPSjhK5eoZ6Z28i` | Vision Pro | 48,435 | 45,221 | 1.000 | 1.0000 | True | PASS |
| `zPQ2ZZdMCQqRFF1E7nBKAM9` | Reflections on 2020 as an independent researcher | 40,672 | 38,816 | 1.000 | 1.0000 | True | PASS |
| `zAQj4GEE7PWDDcSreCGHTP9` | In the Cells of the Eggplant - Chapman | 36,654 | 32,937 | 1.000 | 1.0000 | True | PASS |
| `z4aHDptpw3omTUsaMq1wRpj` | Log: improve background domain knowledge | 23,055 | 20,793 | 1.000 | 1.0000 | True | PASS |
| `zKPv6qkSErdRGqyryvgS2wS` | Mnemonic medium | 8,245 | 5,492 | 1.000 | 1.0000 | True | PASS |
| `zCAUiGe5aHakEY2F6YMdamU` | Self-Therapy - Earley | 12,125 | 8,218 | 1.000 | 1.0000 | True | PASS |
| `zHuC7w2YnQrzoF44XwUKCoV` | Chapter 13 Inference with mathematical models \| Introduction to Moder | 23,366 | 13,759 | 1.003 | 0.9970 | True | PASS |
| `z4QXCRm7gfK3Rw7Zma5ETBd` | The capacity to be alone | 1,713 | 1,622 | 1.000 | 1.0000 | True | PASS |
| `zG2RNJeLaP4i6rk3PF6aRzN` | Deck of cards as non-fiction medium | 359 | 295 | 1.000 | 1.0000 | True | PASS |
| `z8VaTq89LUfrqdxFG2BrF8F` | Cherries | 15 | 8 | 1.000 | 1.0000 | True | PASS |
| `zRjguCrsEK2Yh31J1vjXKMu` | Calm technology | 2,218 | 1,222 | 1.000 | 1.0000 | True | PASS |
| `zKMdUvghDYaHbMFa8xfLLuG` | Artichoke | 16 | 9 | 1.000 | 1.0000 | True | PASS |
| `zJVYdtDqVvFbBDaF1fbW5ZT` | Anderson et al. - 1985 - Intelligent Tutoring Systems | 4,168 | 3,744 | 0.999 | 1.0000 | True | PASS |
| `zMjVwTZCK3vJmfxqexQVYYQ` | Cantor | 424 | 288 | 1.000 | 1.0000 | True | PASS |
| `zT8UTKmMGm5n99i3brquHUm` | All-you-can-read subscription services | 690 | 294 | 1.000 | 1.0000 | True | PASS |

抽样结果：**18 / 18 通过**；失败：**0**。

## 7. 资源文件

- 引用到的唯一资源 URL 数：**466**
- 成功镜像到 `assets/`：**464** 个文件，**484,151,503** 字节（461.7 MiB），全部通过 `assets/manifest.json` 的大小 + SHA-256 校验。
- 源站失效的资源引用（HTTP 404）记录在 `assets/manifest.json` 和 `links.json`：**2**
  - `https://notes.andymatuschak.org/13-foundations-mathematical_files/figure-html/twoSampleNormalsStacked-1.png`（状态 404）
  - `https://notes.andymatuschak.org/Pasted%20image%2020240104073622.png`（状态 404）
- 笔记中的资源引用与资源清单一致；没有任何被引用的资源被静默省略。

## 8. 未解析目标复查

- 从源站重新请求的未解析 wikilink 去重目标：**317**；HTTP 状态计数：`{'404': 317}`；现在有效的：**0**。
- 抽样重新请求的 manifest 不可用 slug 目标：**20**；状态计数：`{'404': 20}`；现在有效的：**0**。

## 9. 异常与说明（明确记录，不隐瞒）

- 除下列源站层面失效的引用外，没有其他意外异常。

已知源站问题 / 记录的非笔记目标：
- **1,915 个 manifest slug 目标返回 HTTP 404**（manifest 包含没有对应有效页面的单个旧 block-id 键）。它们不是笔记；全部记录在 `links.json` 的 `manifest_unavailable_targets` 中，包含别名和状态。
- **317 个未解析 wikilink 去重目标**出现在笔记正文中（裸 `[[Person Name]]`、`[[YYYY-MM-DD]]` 等）；全部探测为 HTTP 404，并连同来源列在 `links.json` 中。
- **2 条源站失效的资源引用**（`Pasted%20image%2020240104073622.png`、`./13-foundations-mathematical_files/figure-html/twoSampleNormalsStacked-1.png`）返回 HTTP 404，已记录。
- **2 个空目标 Markdown 链接**（`[...](<>)`）存在于源内容中；记录在 `links.json` 的 `empty_url_links`。
- **2,339 条其他协议/相对链接出现**（多为 `orbit://task/...`、`message:`、`urn:`，一个 `file:`）不是笔记链接；记录在 `links.json` 的 `other_or_relative_links`。
- **889 篇笔记无法从 *About these notes* 经有向已解析链接到达**；它们仍属于完整的 `/notes/manifest.json` 语料库，已归档并重新抓取成功。这反映的是站点链接图，并非笔记缺失。

## 10. 失败项

- 无。所有断言均通过。

## 复现

```bash
python scripts/collect.py      # 采集（可续跑）并构建
python scripts/verify.py       # 重新抓取全部笔记、校验并写入 VERIFICATION.md
```
