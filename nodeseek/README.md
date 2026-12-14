# NodeSeek API

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读 NodeSeek 公开数据：读最新帖子和板块下的帖子，帖子正文和评论。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $0.79，失败不收费。这个平台全部 4 个接口：<https://everyinfra.com/nodeseek-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/nodeseek
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py latest --out latest.csv
python main.py board daily --out board.csv
python main.py post "<帖子链接>" --out post.json
python main.py comments https://www.nodeseek.com/post-1098962-1 --out comments.csv
```

- `board` 传板块 slug，如 daily、trade。
- `post` 和 `comments` 传 https://www.nodeseek.com/post-<编号>-1 形式的链接，也可以只传编号；可用列表结果里的 `url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- `--pages N` 按 `next_page_token` 翻页，每翻一页算一次调用。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"nodeseek","action":"latest_posts","params":{}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`category_posts`、`post_detail`、`comments` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 最新帖子 | `latest_posts` | $0.79 |
| 板块下的帖子 | `category_posts` | $0.79 |
| 内容详情 | `post_detail` | $0.79 |
| 评论 | `comments` | $0.79 |

- 按调用次数计费，每次约 $0.00079。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `--pages` 翻的每一页算一次调用。

### 全部接口和价格

这个平台线上共 4 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 最新帖子 | `latest_posts` | $0.79 |
| 板块下的帖子 | `category_posts` | $0.79 |
| 内容详情 | `post_detail` | $0.79 |
| 评论 | `comments` | $0.79 |

每个接口的参数和返回字段：<https://everyinfra.com/nodeseek-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `latest_posts`（最新帖子）

| 字段 | 含义 |
|---|---|
| `id` | 编号：帖子编号（latest_posts、category_posts、post_detail），或回帖的楼层编号（comments），一串数字。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `excerpt` | 帖子摘要（latest_posts、category_posts），站内列表上显示的那一段；有的帖子没有。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `category` | 板块：latest_posts、category_posts 里是板块 slug（如 daily），post_detail 里是板块名（如 测评）；置顶帖可能没有。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（latest_posts、category_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/nodeseek-api/latest_posts?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_zh_fields_latest_posts>

#### `category_posts`（板块下的帖子）

| 字段 | 含义 |
|---|---|
| `id` | 编号：帖子编号（latest_posts、category_posts、post_detail），或回帖的楼层编号（comments），一串数字。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（latest_posts、category_posts、comments）。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/nodeseek-api/category_posts?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_zh_fields_category_posts>

#### `post_detail`（内容详情）

| 字段 | 含义 |
|---|---|
| `id` | 编号：帖子编号（latest_posts、category_posts、post_detail），或回帖的楼层编号（comments），一串数字。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_id` | 作者的数字编号（post_detail、comments）。 |
| `category` | 板块：latest_posts、category_posts 里是板块 slug（如 daily），post_detail 里是板块名（如 测评）；置顶帖可能没有。 |
| `category_id` | 板块 slug（post_detail），如 review，可以原样传给 category_posts 的 category。 |
| `comment_count` | 回帖数（post_detail）；回帖不止一页时没有这个字段，总页数看 comments 的 post_page_count。 |
| `like_count` | 点赞数。 |
| `view_count` | 浏览/播放数。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/nodeseek-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_zh_fields_post_detail>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 编号：帖子编号（latest_posts、category_posts、post_detail），或回帖的楼层编号（comments），一串数字。 |
| `post_id` | 回帖所在帖子的编号（comments）。 |
| `post_url` | 回帖所在帖子的链接（comments）。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者用户名（@handle），通常可用于拼 URL。 |
| `author_id` | 作者的数字编号（post_detail、comments）。 |
| `author_avatar_url` | 作者头像图片链接（多数平台带签名、会过期）。 |
| `floor_number` | 回帖的楼层号（comments），从 1 开始；首帖是 0 楼，不在回帖里。 |
| `like_count` | 点赞数。 |
| `rank` | 这一行在这一次结果里的位置，从 1 开始（latest_posts、category_posts、comments）。 |
| `post_page_count` | 这个帖子的回帖一共几页（comments），每页最多 10 楼。 |
| `collected_at` | 这条数据的抓取时刻（ISO 8601，UTC）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/nodeseek-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_zh_fields_comments>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py latest --out latest.csv` | 2026-12-06 01:27 | 20 | $0.000792 |
| `python main.py board daily --out board.csv` | 2026-12-06 01:27 | 104 | $0.000792 |
| `python main.py post "<帖子链接>" --out post.json` | 2026-12-06 01:28 | 1 | $0.000792 |
| `python main.py comments https://www.nodeseek.com/post-1098962-1 --out comments.csv` | 2026-12-06 01:35 | 9 | $0.000792 |

`post_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "1109490",
  "title": "[出]20出一个V6VPS 0.48",
  "text": "配置\n1 核 · 512 MB · 1 GB · 200 Mbps\n本期流量\n44.34 GB / 1000 GB\n20…",
  "posted_at": "2026-12-05T17:27:42+00:00",
  "category": "交易",
  "comment_count": 0,
  "like_count": 0,
  "view_count": 1
}
```

## English

This repo reads public NodeSeek data with Python or curl. You can read the latest posts and a board's posts, plus a post's full text and its comments. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $0.79 per 1,000 calls, and failed calls are not charged. All 4 capabilities: <https://everyinfra.com/en/nodeseek-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/nodeseek
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py latest --out latest.csv
python main.py board daily --out board.csv
python main.py post "<post url>" --out post.json
python main.py comments https://www.nodeseek.com/post-1098962-1 --out comments.csv
```

- For `board`, pass a board slug such as daily or trade.
- For `post` and `comments`, pass a link like https://www.nodeseek.com/post-<id>-1, or just the id; the `url` from a list row works.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- `--pages N` follows `next_page_token` for N pages. Each page counts as one call.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"nodeseek","action":"latest_posts","params":{}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `category_posts`, `post_detail`, and `comments` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `latest_posts` | $0.79 |
| `category_posts` | $0.79 |
| `post_detail` | $0.79 |
| `comments` | $0.79 |

- Billing is per call, about $0.00079 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Each page fetched with `--pages` counts as one call.

### All endpoints and prices

4 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Latest posts | `latest_posts` | $0.79 |
| Category posts | `category_posts` | $0.79 |
| Post details | `post_detail` | $0.79 |
| Comments | `comments` | $0.79 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/nodeseek-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `latest_posts` (latest posts)

| Field | Meaning |
|---|---|
| `id` | Post number on `latest_posts`, `category_posts` and `post_detail`; on `comments`, the reply's number. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `excerpt` | The post summary shown in the site's lists; absent for some posts. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `category` | On `latest_posts` and `category_posts`, the category slug (such as daily); on `post_detail`, the category name as the site shows it. |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/nodeseek-api/latest_posts?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_en_fields_latest_posts>

#### `category_posts` (category posts)

| Field | Meaning |
|---|---|
| `id` | Post number on `latest_posts`, `category_posts` and `post_detail`; on `comments`, the reply's number. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `rank` | Position of the row in this response, from 1. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/nodeseek-api/category_posts?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_en_fields_category_posts>

#### `post_detail` (post details)

| Field | Meaning |
|---|---|
| `id` | Post number on `latest_posts`, `category_posts` and `post_detail`; on `comments`, the reply's number. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_id` | Numeric ID of the author. |
| `category` | On `latest_posts` and `category_posts`, the category slug (such as daily); on `post_detail`, the category name as the site shows it. |
| `category_id` | Category slug of the post, such as review; pass it as `category` to `category_posts`. |
| `comment_count` | Number of replies, present only when all replies fit on one page; for longer threads use `post_page_count` from `comments`. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/nodeseek-api/post_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_en_fields_post_detail>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | Post number on `latest_posts`, `category_posts` and `post_detail`; on `comments`, the reply's number. |
| `post_id` | Number of the post this reply belongs to. |
| `post_url` | Link to the post this reply belongs to. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | Author's username (@handle), usually usable in URLs. |
| `author_id` | Numeric ID of the author. |
| `author_avatar_url` | Link to the reply author's avatar image. |
| `floor_number` | Floor number of the reply, from 1; the opening post is floor 0 and is not included. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `rank` | Position of the row in this response, from 1. |
| `post_page_count` | How many reply pages the post has, up to 10 replies per page. |
| `collected_at` | When this data was collected (ISO 8601, UTC). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/nodeseek-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_en_fields_comments>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py latest --out latest.csv` | 2026-12-06 01:27 | 20 | $0.000792 |
| `python main.py board daily --out board.csv` | 2026-12-06 01:27 | 104 | $0.000792 |
| `python main.py post "<post url>" --out post.json` | 2026-12-06 01:28 | 1 | $0.000792 |
| `python main.py comments https://www.nodeseek.com/post-1098962-1 --out comments.csv` | 2026-12-06 01:35 | 9 | $0.000792 |
