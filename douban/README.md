# 豆瓣 API（Douban API）

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读豆瓣公开数据：按关键词搜书、电影和音乐条目，读条目的短评和长评，读小组话题和回复。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $1.39 到 $24.00，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/douban-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/douban
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 小王子 --out items.csv
python main.py comments "<条目链接>" --out comments.csv
python main.py reviews "<条目链接>" --limit 3 --out reviews.json
python main.py topic "<小组话题链接>" --out topic.json
```

- 条目链接用 `search` 结果里的 `url`，形如 https://book.douban.com/subject/<ID>/；电影和音乐条目也是这种链接。
- `reviews` 按要的条数计费，`--limit 3` 只要 3 条；不加 `--limit` 时默认 15 条。
- `topic` 传小组话题链接，形如 https://www.douban.com/group/topic/<ID>/，返回话题正文和回复。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"douban","action":"search","params":{"keyword":"小王子"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`comments`、`reviews`、`group_topic` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 评论 | `comments` | $1.39 |
| 评价 | `reviews` | $24.00 |
| 小组话题 | `group_topic` | $1.39 |

- 按调用次数计费，每次约 $0.0014 到 $0.0240。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `reviews` 按要的条数计费，每条算一次调用，没返回的条数退回。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 评价 | `reviews` | $24.00 |
| 评论 | `comments` | $1.39 |
| 小组话题 | `group_topic` | $1.39 |

每个接口的参数和返回字段：<https://everyinfra.com/douban-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `subject_type` | 条目类型（电影/书/音乐）。 |
| `year` | 年份。 |
| `author` | 作者。 |
| `cover_url` | 封面。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/douban-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_zh_fields_search>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `subject_id` | 条目 ID。 |
| `subject_name` | 条目名称。 |
| `subject_type` | 条目类型（电影/书/音乐）。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `rating_label` | 评分档位文字。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_avatar_url` | 评论者头像。 |
| `vote_count` | 这条评论被点「有用」的次数（comments）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/douban-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_zh_fields_comments>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `subject_id` | 条目 ID。 |
| `subject_name` | 条目名称。 |
| `subject_type` | 条目类型（电影/书/音乐）。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `rating_label` | 评分档位文字。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `author_avatar_url` | 评论者头像。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/douban-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_zh_fields_reviews>

#### `group_topic`（小组话题）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `group_id` | 小组 ID。 |
| `group_name` | 小组名。 |
| `group_url` | 小组链接。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `replies` | 回复列表。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/douban-api/group_topic?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_zh_fields_group_topic>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 小王子 --out items.csv` | 2026-11-21 09:19 | 5 | $0.001389 |
| `python main.py comments "<条目链接>" --out comments.csv` | 2026-11-21 09:19 | 20 | $0.001389 |
| `python main.py reviews "<条目链接>" --limit 3 --out reviews.json` | 2026-11-21 09:20 | 3 | $0.072000 |
| `python main.py topic "<小组话题链接>" --out topic.json` | 2026-11-21 09:20 | 1 | $0.001389 |

`reviews` 返回的一条（正文截到 60 字，作者字段和评分字段没放进来）：

```json
{
  "id": "1000104",
  "subject_name": "小王子",
  "subject_type": "book",
  "title": "长大就笨了",
  "text": "那天我第一次打开《小王子》，就呆了。不是因为它的清新剔透，而是圣埃克苏佩里的那些画儿。在过去的一年里，我收到过很多画着小…",
  "reply_count": 445,
  "posted_at": "2005-04-06T03:51:52+00:00"
}
```

## English

This repo reads public Douban data with Python or curl. You can search books, movies, and music by keyword, read the short comments and long reviews of an item, and read a group topic with its replies. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $1.39 to $24.00 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/douban-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/douban
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 小王子 --out items.csv
python main.py comments "<item url>" --out comments.csv
python main.py reviews "<item url>" --limit 3 --out reviews.json
python main.py topic "<group topic url>" --out topic.json
```

- Take the item link from the `url` field of a `search` result, for example https://book.douban.com/subject/<ID>/. Movie and music items use the same kind of link.
- `reviews` is billed by the rows you ask for. `--limit 3` asks for 3 rows. Without `--limit`, it asks for 15.
- `topic` takes a group topic link such as https://www.douban.com/group/topic/<ID>/ and returns the topic text with its replies.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"douban","action":"search","params":{"keyword":"小王子"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `comments`, `reviews`, and `group_topic` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `comments` | $1.39 |
| `reviews` | $24.00 |
| `group_topic` | $1.39 |

- Billing is per call, about $0.0014 to $0.0240 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- `reviews` is billed by the rows you ask for: each row counts as one call, and rows that do not come back are refunded.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $1.39 |
| Reviews | `reviews` | $24.00 |
| Comments | `comments` | $1.39 |
| Group topic | `group_topic` | $1.39 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/douban-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `subject_type` | Item type (movie, book or music). |
| `year` | Year. |
| `author` | Author. |
| `cover_url` | Cover image. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/douban-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_en_fields_search>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `subject_id` | Item ID. |
| `subject_name` | Item name. |
| `subject_type` | Item type (movie, book or music). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `rating_label` | Text label of the rating tier. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Avatar of the commenter. |
| `vote_count` | Number of times this comment was marked "useful" (comments). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/douban-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_en_fields_comments>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `subject_id` | Item ID. |
| `subject_name` | Item name. |
| `subject_type` | Item type (movie, book or music). |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `rating_label` | Text label of the rating tier. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Avatar of the commenter. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/douban-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_en_fields_reviews>

#### `group_topic` (group topic)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `group_id` | Group ID. |
| `group_name` | Group name. |
| `group_url` | Group link. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `replies` | List of replies. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/douban-api/group_topic?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_en_fields_group_topic>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 小王子 --out items.csv` | 2026-11-21 09:19 | 5 | $0.001389 |
| `python main.py comments "<item url>" --out comments.csv` | 2026-11-21 09:19 | 20 | $0.001389 |
| `python main.py reviews "<item url>" --limit 3 --out reviews.json` | 2026-11-21 09:20 | 3 | $0.072000 |
| `python main.py topic "<group topic url>" --out topic.json` | 2026-11-21 09:20 | 1 | $0.001389 |
