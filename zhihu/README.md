# 知乎 API（Zhihu API）

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读知乎公开数据：按关键词搜内容，读回答或文章的详情和评论，查作者主页和他写的文章。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $0.56 到 $0.79，失败不收费。这个平台全部 28 个接口：<https://everyinfra.com/zhihu-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/zhihu
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 咖啡机 --out results.csv
python main.py detail "<回答或文章链接>" --out detail.json
python main.py comments "<回答或文章链接>" --out comments.csv
python main.py user "<作者主页链接>"
python main.py articles "<作者主页链接>" --out articles.csv
```

- `detail` 和 `comments` 传回答或文章链接：用 `search` 结果里 `type` 为 answer 或 article 的那一行的 `url`，问题页链接不能用。
- `user` 和 `articles` 传作者主页链接，用 `search` 结果里的 `author_url`。
- 这次实测 `user` 只返回了回答数和文章数。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"zhihu","action":"search","params":{"keyword":"咖啡机"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`content_detail`、`content_comments`、`profile`、`user_articles` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $0.79 |
| 内容详情 | `content_detail` | $0.56 |
| 内容评论 | `content_comments` | $0.56 |
| 主页或对象详情 | `profile` | $0.56 |
| 用户文章 | `user_articles` | $0.56 |

- 按调用次数计费，每次约 $0.00056 到 $0.00079。失败、参数错误和鉴权失败不收费，空结果也不收费。
- 知乎其他 11 个可用能力的单价见平台页 <https://everyinfra.com/zhihu-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_pricing>

### 全部接口和价格

这个平台线上共 28 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $0.79 |
| 内容详情 | `content_detail` | $0.56 |
| 内容评论 | `content_comments` | $0.56 |
| 评论回复 | `comment_replies` | $0.56 |
| 主页或对象详情 | `profile` | $0.56 |
| 用户文章 | `user_articles` | $0.56 |
| 热榜 | `hot_list` | $0.81 |
| 问题下的回答 | `question_answers` | $0.81 |
| 用户回答 | `user_answers` | $0.81 |
| 用户想法 | `user_pins` | $0.81 |
| 账号搜索 | `user_search` | $0.79 |
| 专栏搜索 | `column_search` | $0.79 |
| 学术论文搜索 | `scholar_search` | $0.79 |
| 盐选搜索 | `salt_search` | $0.79 |
| 想法评论 | `pin_comments` | $0.81 |
| 话题搜索 | `topic_search` | $0.79 |
| 电子书搜索 | `ebook_search` | $0.79 |
| 搜索联想词 | `search_suggest` | $0.56 |
| 搜索预设词 | `search_presets` | $0.56 |
| 搜索发现 | `search_discover` | $0.56 |
| 问题详情 | `question_detail` | $0.79 |
| 想法详情 | `pin_detail` | $0.79 |
| 问题评论 | `question_comments` | $0.56 |
| 专栏内容 | `column_articles` | $0.56 |
| 文章推荐阅读 | `related_articles` | $0.56 |
| 文章互动关系 | `article_relationship` | $0.56 |
| 文章评论区设置 | `article_comment_config` | $0.56 |
| 相关问题 | `related_questions` | $0.56 |

每个接口的参数和返回字段：<https://everyinfra.com/zhihu-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `type` | 内容类型（answer 回答 / article 文章 / video 视频；hot_list 上是 question 问题；user_pins 是 pin 想法；column_search 是 column 专栏；salt_search 是盐选商品类型，如 paid_column_chapter 付费专栏的一篇；scholar_search 是 paper 论文；ebook_search 是 publication 整本书 / publication_chapter 书里的一章；question_detail 是 question 问题；pin_detail 是 pin 想法；column_articles 是 article 文章 / answer 回答 / pin 想法 / video 视频；related_articles 是 article 文章；article_relationship 是那一行提示的种类，如 reaction_endorse 赞同）。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者主页链接。 |
| `author_avatar_url` | 作者头像链接；评论类结果里是评论者的头像。 |
| `author_follower_count` | 作者粉丝数。 |
| `author_bio` | 作者简介。 |
| `collect_count` | 收藏数。 |
| `author_verification_label` | 认证说明。 |

完整参数和字段：<https://everyinfra.com/zhihu-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_fields_search>

#### `content_detail`（内容详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `type` | 内容类型（answer 回答 / article 文章 / video 视频；hot_list 上是 question 问题；user_pins 是 pin 想法；column_search 是 column 专栏；salt_search 是盐选商品类型，如 paid_column_chapter 付费专栏的一篇；scholar_search 是 paper 论文；ebook_search 是 publication 整本书 / publication_chapter 书里的一章；question_detail 是 question 问题；pin_detail 是 pin 想法；column_articles 是 article 文章 / answer 回答 / pin 想法 / video 视频；related_articles 是 article 文章；article_relationship 是那一行提示的种类，如 reaction_endorse 赞同）。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `collect_count` | 收藏数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者主页链接。 |
| `author_avatar_url` | 作者头像链接；评论类结果里是评论者的头像。 |
| `author_bio` | 作者简介。 |
| `author_verified` | 作者是否认证。 |
| `author_verification_label` | 认证说明。 |

完整参数和字段：<https://everyinfra.com/zhihu-api/content_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_fields_content_detail>

#### `content_comments`（内容评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_avatar_url` | 作者头像链接；评论类结果里是评论者的头像。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/zhihu-api/content_comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_fields_content_comments>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `answer_count` | 回答数：profile、user_search 是这个账号写过的回答总数；hot_list、question_detail 是这个问题下的回答数。 |
| `article_count` | 文章数：profile、user_search 是这个账号的文章总数；column_search 是这个专栏收录的文章数。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/zhihu-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_fields_profile>

#### `user_articles`（用户文章）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `collect_count` | 收藏数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `cover_image_url` | 封面图。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者主页链接。 |
| `author_avatar_url` | 作者头像链接；评论类结果里是评论者的头像。 |
| `author_bio` | 作者简介。 |
| `author_verified` | 作者是否认证。 |
| `author_verification_label` | 认证说明。 |

完整参数和字段：<https://everyinfra.com/zhihu-api/user_articles?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_fields_user_articles>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 咖啡机 --out results.csv` | 2026-11-21 09:32 | 20 | $0.000792 |
| `python main.py detail "<回答或文章链接>" --out detail.json` | 2026-11-21 09:32 | 1 | $0.000556 |
| `python main.py comments "<回答或文章链接>" --out comments.csv` | 2026-11-21 09:32 | 20 | $0.000556 |
| `python main.py user "<作者主页链接>"` | 2026-11-21 09:32 | 1 | $0.000556 |
| `python main.py articles "<作者主页链接>" --out articles.csv` | 2026-11-21 09:33 | 20 | $0.000556 |

`content_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "114770929599",
  "type": "answer",
  "title": "为什么不建议买一千左右的咖啡机?",
  "text": "当你弄懂了咖啡制作原理，千元的咖啡机肯定不会买，要买千元以下的、300元左右就行了。\n咖啡机二个重要零件：过滤网、水泵。…",
  "like_count": 148,
  "comment_count": 202,
  "collect_count": 150,
  "posted_at": "2025-03-02T23:48:04+00:00"
}
```

## English

This repo reads public Zhihu data with Python or curl. You can search content by keyword, read an answer or article with its comments, and look up an author's profile and articles. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $0.56 to $0.79 per 1,000 calls, and failed calls are not charged. All 28 capabilities: <https://everyinfra.com/en/zhihu-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/zhihu
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 咖啡机 --out results.csv
python main.py detail "<answer or article url>" --out detail.json
python main.py comments "<answer or article url>" --out comments.csv
python main.py user "<profile url>"
python main.py articles "<profile url>" --out articles.csv
```

- For `detail` and `comments`, pass an answer or article link: use the `url` of a `search` row whose `type` is answer or article. Question page links do not work.
- For `user` and `articles`, pass the author's profile link from the `author_url` field of a `search` result.
- In this test run, `user` returned only the answer count and the article count.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"zhihu","action":"search","params":{"keyword":"咖啡机"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `content_detail`, `content_comments`, `profile`, and `user_articles` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $0.79 |
| `content_detail` | $0.56 |
| `content_comments` | $0.56 |
| `profile` | $0.56 |
| `user_articles` | $0.56 |

- Billing is per call, about $0.00056 to $0.00079 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Prices for the other 11 available Zhihu capabilities are on the platform page: <https://everyinfra.com/en/zhihu-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_pricing>

### All endpoints and prices

28 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $0.79 |
| Content detail | `content_detail` | $0.56 |
| Content comments | `content_comments` | $0.56 |
| Comment replies | `comment_replies` | $0.56 |
| Details | `profile` | $0.56 |
| User articles | `user_articles` | $0.56 |
| Hot list | `hot_list` | $0.81 |
| Answers to a question | `question_answers` | $0.81 |
| User answers | `user_answers` | $0.81 |
| User pins | `user_pins` | $0.81 |
| Account search | `user_search` | $0.79 |
| Column search | `column_search` | $0.79 |
| Scholar search | `scholar_search` | $0.79 |
| Yan Selection search | `salt_search` | $0.79 |
| Pin comments | `pin_comments` | $0.81 |
| Topic search | `topic_search` | $0.79 |
| Ebook search | `ebook_search` | $0.79 |
| Search suggestions | `search_suggest` | $0.56 |
| Search presets | `search_presets` | $0.56 |
| Search discovery | `search_discover` | $0.56 |
| Question details | `question_detail` | $0.79 |
| Pin details | `pin_detail` | $0.79 |
| Question comments | `question_comments` | $0.56 |
| Column items | `column_articles` | $0.56 |
| Recommended articles | `related_articles` | $0.56 |
| Article upvote line | `article_relationship` | $0.56 |
| Article comment settings | `article_comment_config` | $0.56 |
| Related questions | `related_questions` | $0.56 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/zhihu-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `type` | Record type; values depend on the capability (for example video / image / text). |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `author_id` | Author's unique ID on the platform. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Author avatar URL; on comment results, the commenter's avatar. |
| `author_follower_count` | Author's follower count. null means not disclosed. |
| `author_bio` | Author bio as written on Zhihu. |
| `collect_count` | Saves or favorites. null means not disclosed, not 0. |
| `author_verification_label` | Verification description of the author, such as a profession or institution. |

All parameters and fields: <https://everyinfra.com/en/zhihu-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_fields_search>

#### `content_detail` (content detail)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `type` | Record type; values depend on the capability (for example video / image / text). |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `collect_count` | Saves or favorites. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `author_id` | Author's unique ID on the platform. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Author avatar URL; on comment results, the commenter's avatar. |
| `author_bio` | Author bio as written on Zhihu. |
| `author_verified` | Whether the author is verified. |
| `author_verification_label` | Verification description of the author, such as a profession or institution. |

All parameters and fields: <https://everyinfra.com/en/zhihu-api/content_detail?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_fields_content_detail>

#### `content_comments` (content comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `author_id` | Author's unique ID on the platform. |
| `author_name` | Author's display name. |
| `author_avatar_url` | Author avatar URL; on comment results, the commenter's avatar. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/zhihu-api/content_comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_fields_content_comments>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `answer_count` | Answer count: on profile, the answers the author has written; on hot_list, the answers under the question. |
| `article_count` | Number of articles. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/zhihu-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_fields_profile>

#### `user_articles` (user articles)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `collect_count` | Saves or favorites. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `cover_image_url` | Cover image URL. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `author_id` | Author's unique ID on the platform. |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `author_avatar_url` | Author avatar URL; on comment results, the commenter's avatar. |
| `author_bio` | Author bio as written on Zhihu. |
| `author_verified` | Whether the author is verified. |
| `author_verification_label` | Verification description of the author, such as a profession or institution. |

All parameters and fields: <https://everyinfra.com/en/zhihu-api/user_articles?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_fields_user_articles>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 咖啡机 --out results.csv` | 2026-11-21 09:32 | 20 | $0.000792 |
| `python main.py detail "<answer or article url>" --out detail.json` | 2026-11-21 09:32 | 1 | $0.000556 |
| `python main.py comments "<answer or article url>" --out comments.csv` | 2026-11-21 09:32 | 20 | $0.000556 |
| `python main.py user "<profile url>"` | 2026-11-21 09:32 | 1 | $0.000556 |
| `python main.py articles "<profile url>" --out articles.csv` | 2026-11-21 09:33 | 20 | $0.000556 |
