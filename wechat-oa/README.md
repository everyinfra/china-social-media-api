# 微信公众号 API（WeChat Official Accounts API）

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读微信公众号公开数据：按关键词搜文章，读文章正文和留言，查公众号资料。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 4 个接口每千次 $5.56 到 $8.00，失败不收费。这个平台全部 13 个接口：<https://everyinfra.com/wechat-oa-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/wechat-oa
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 咖啡机 --out articles.csv
python main.py article "<文章链接>" --out article.json
python main.py comments "<文章链接>" --out comments.csv
python main.py account "<公众号>"
```

- 文章链接用 `search` 结果里的 `url`。
- `account` 传公众号名称，实测用的是 `search` 结果里的 `account_name`；返回的 `account_id` 是 gh_ 开头的原始 ID。
- `comments` 读文章下的留言，文章没有留言时返回 0 条，不收费。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"wechat_oa","action":"article_search","params":{"keyword":"咖啡机"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`article_detail`、`article_comments`、`account_profile` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 文章搜索 | `article_search` | $8.00 |
| 文章正文 | `article_detail` | $5.56 |
| 文章评论 | `article_comments` | $6.76 |
| 公众号资料 | `account_profile` | $8.00 |

- 按调用次数计费，每次约 $0.0056 到 $0.0080。失败、参数错误和鉴权失败不收费，空结果也不收费。
- 微信公众号其他 8 个可用能力的单价见平台页 <https://everyinfra.com/wechat-oa-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_pricing>

### 全部接口和价格

这个平台线上共 13 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 文章搜索 | `article_search` | $8.00 |
| 文章正文 | `article_detail` | $5.56 |
| 公众号搜索 | `account_search` | $16.00 |
| 小程序搜索 | `mini_program_search` | $5.56 |
| 搜索联想 | `search_suggestions` | $5.56 |
| 公众号资料 | `account_profile` | $8.00 |
| 公众号主体信息 | `account_principal` | $5.56 |
| 公众号历史文章 | `account_articles` | $8.00 |
| 公众号当日文章 | `account_today_articles` | $8.00 |
| 文章评论 | `article_comments` | $6.76 |
| 评论回复 | `comment_replies` | $6.76 |
| 文章传播数据 | `article_metrics` | $5.56 |
| 微信指数 | `wechat_index` | $5.56 |

每个接口的参数和返回字段：<https://everyinfra.com/wechat-oa-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_all>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `article_search`（文章搜索）

| 字段 | 含义 |
|---|---|
| `title` | 标题。 |
| `summary` | 摘要。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `cover_image_url` | 封面图。 |
| `account_name` | 公众号名称。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/wechat-oa-api/article_search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_fields_article_search>

#### `article_detail`（文章正文）

| 字段 | 含义 |
|---|---|
| `title` | 标题。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `content_text` | 文章正文（纯文本，无 HTML 标签）。 |
| `content_html` | 文章正文（原始 HTML，保留排版与图片引用）。 |
| `author` | 文章作者（可能是个人笔名，不一定是公众号名）。 |
| `account_name` | 公众号名称。 |
| `account_ghid` | 公众号的原始 ID，微信体系内唯一。 |
| `cover_image_url` | 封面图。 |
| `images` | 正文内图片 URL 列表。 |
| `is_original` | 是否为原创声明文章。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `ip_region` | 发布时显示的 IP 属地（省份/国家）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/wechat-oa-api/article_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_fields_article_detail>

#### `article_comments`（文章评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_avatar_url` | 作者头像。 |
| `like_count` | 点赞数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `is_top` | 是否为置顶内容。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `country` | 国家或地区。 |
| `province` | 所在省份。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/wechat-oa-api/article_comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_fields_article_comments>

#### `account_profile`（公众号资料）

| 字段 | 含义 |
|---|---|
| `account_id` | 公众号 ID。 |
| `name` | 名称。 |
| `account_type` | 账号类型（订阅号 / 服务号）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/wechat-oa-api/account_profile?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_fields_account_profile>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 咖啡机 --out articles.csv` | 2026-11-21 09:21 | 20 | $0.008000 |
| `python main.py article "<文章链接>" --out article.json` | 2026-11-21 09:22 | 1 | $0.005556 |
| `python main.py comments "<文章链接>" --out comments.csv` | 2026-11-21 09:22 | 13 | $0.006764 |
| `python main.py account "<公众号>"` | 2026-11-21 09:23 | 1 | $0.008000 |

`article_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "title": "家用咖啡机怎么选？从几百到上万，按需求买才不踩坑",
  "content_text": "很多人买家用咖啡机，第一个误区就是：只看品牌、只看价格。其实咖啡机不是越贵越适合你，而是要先看你每天到底怎么喝。\n如果你…",
  "is_original": true,
  "posted_at": "2026-06-15T06:04:57+00:00"
}
```

## English

This repo reads public WeChat Official Accounts data with Python or curl. You can search articles by keyword, read article text and comments, and look up an official account's profile. You need one EveryInfra API key and no platform account or cookie. These 4 capabilities cost $5.56 to $8.00 per 1,000 calls, and failed calls are not charged. All 13 capabilities: <https://everyinfra.com/en/wechat-oa-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/wechat-oa
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 咖啡机 --out articles.csv
python main.py article "<article url>" --out article.json
python main.py comments "<article url>" --out comments.csv
python main.py account "<account>"
```

- Take the article link from the `url` field of a `search` result.
- For `account`, pass the account name. The test run used the `account_name` from a `search` result. The `account_id` it returns is the original ID that starts with gh_.
- `comments` reads the comments under an article. An article without comments returns 0 rows and is not charged.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"wechat_oa","action":"article_search","params":{"keyword":"咖啡机"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `article_detail`, `article_comments`, and `account_profile` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `article_search` | $8.00 |
| `article_detail` | $5.56 |
| `article_comments` | $6.76 |
| `account_profile` | $8.00 |

- Billing is per call, about $0.0056 to $0.0080 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Prices for the other 8 available WeChat Official Accounts capabilities are on the platform page: <https://everyinfra.com/en/wechat-oa-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_pricing>

### All endpoints and prices

13 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Article search | `article_search` | $8.00 |
| Article details | `article_detail` | $5.56 |
| Account search | `account_search` | $16.00 |
| Mini Program search | `mini_program_search` | $5.56 |
| Search suggestions | `search_suggestions` | $5.56 |
| Account details | `account_profile` | $8.00 |
| Account owner | `account_principal` | $5.56 |
| Account articles | `account_articles` | $8.00 |
| Today's account articles | `account_today_articles` | $8.00 |
| Article comments | `article_comments` | $6.76 |
| Comment replies | `comment_replies` | $6.76 |
| Article engagement | `article_metrics` | $5.56 |
| WeChat Index | `wechat_index` | $5.56 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/wechat-oa-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_all>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `article_search` (article search)

| Field | Meaning |
|---|---|
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `summary` | Article summary shown in the search result. |
| `url` | Link to the record on the platform. |
| `cover_image_url` | Cover image URL of the article. |
| `account_name` | Name of the Official Account that published the article. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/wechat-oa-api/article_search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_fields_article_search>

#### `article_detail` (article details)

| Field | Meaning |
|---|---|
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `url` | Link to the record on the platform. |
| `content_text` | Full article body as plain text (no HTML tags). |
| `content_html` | Full article body as original HTML, preserving layout and image references. |
| `author` | Article byline (often a personal pen name, not necessarily the account name). |
| `account_name` | Name of the Official Account that published the article. |
| `account_ghid` | The account's raw ID, unique within WeChat. |
| `cover_image_url` | Cover image URL of the article. |
| `images` | Image URL list from the article body. |
| `is_original` | Whether the article carries an original-content declaration. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `ip_region` | IP region shown at publish time (province/country). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/wechat-oa-api/article_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_fields_article_detail>

#### `article_comments` (article comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on WeChat. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_avatar_url` | Author's avatar. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `is_top` | Whether the content is pinned. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `country` | Country or region: a full name or an ISO code depending on the platform, not normalized. |
| `province` | Province where it is located. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/wechat-oa-api/article_comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_fields_article_comments>

#### `account_profile` (account details)

| Field | Meaning |
|---|---|
| `account_id` | Official Account ID (its WeChat ID). |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `account_type` | Account type (subscription account or service account). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/wechat-oa-api/account_profile?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_fields_account_profile>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 咖啡机 --out articles.csv` | 2026-11-21 09:21 | 20 | $0.008000 |
| `python main.py article "<article url>" --out article.json` | 2026-11-21 09:22 | 1 | $0.005556 |
| `python main.py comments "<article url>" --out comments.csv` | 2026-11-21 09:22 | 13 | $0.006764 |
| `python main.py account "<account>"` | 2026-11-21 09:23 | 1 | $0.008000 |
