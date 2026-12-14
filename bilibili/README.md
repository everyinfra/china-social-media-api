# B站 API（Bilibili API）

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读 B站公开数据：按关键词搜视频，读视频详情和评论，查 UP 主主页和投稿。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $0.56，失败不收费。这个平台全部 21 个接口：<https://everyinfra.com/bilibili-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/bilibili
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 露营装备 --out videos.csv
python main.py video "<视频链接>" --out video.json
python main.py comments "<视频链接>" --out comments.csv
python main.py user <user_id>
python main.py posts <user_id> --out posts.csv
```

- 视频链接用 `search` 结果里的 `url`，形如 https://www.bilibili.com/video/<BV号>。
- `user` 和 `posts` 的 `user_id` 用 `search` 结果里的 `author_id`，就是 UP 主主页 space.bilibili.com/<mid> 里的数字。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"bilibili","action":"search","params":{"keyword":"露营装备"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`video`、`comments`、`profile`、`user_posts` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $0.56 |
| 视频详情 | `video` | $0.56 |
| 评论 | `comments` | $0.56 |
| 主页或对象详情 | `profile` | $0.56 |
| 用户内容 | `user_posts` | $0.56 |

- 按调用次数计费，每次约 $0.00056。失败、参数错误和鉴权失败不收费，空结果也不收费。

### 全部接口和价格

这个平台线上共 21 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $0.56 |
| 主页或对象详情 | `profile` | $0.56 |
| 用户内容 | `user_posts` | $0.56 |
| 视频详情 | `video` | $0.56 |
| 评论 | `comments` | $0.56 |
| 弹幕 | `danmaku` | $0.56 |
| 字幕 | `subtitles` | $0.79 |
| 热门作品 | `popular` | $0.81 |
| 账号搜索 | `user_search` | $0.56 |
| 综合搜索 | `general_search` | $0.79 |
| 评论回复 | `comment_replies` | $0.56 |
| 视频分 P | `video_parts` | $0.56 |
| 粉丝数量 | `followers` | $0.56 |
| 链接识别 | `resolve_links` | $0.56 |
| 分 P 视频流地址 | `media_links` | $0.79 |
| 用户动态 | `user_dynamics` | $0.79 |
| 游戏评价 | `game_reviews` | $0.79 |
| 游戏评分汇总 | `game_score` | $0.79 |
| 游戏评价的回复 | `game_comment_replies` | $0.79 |
| 动态详情 | `dynamic_detail` | $0.56 |
| 动态评论 | `dynamic_comments` | $0.56 |

每个接口的参数和返回字段：<https://everyinfra.com/bilibili-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `duration_seconds` | 时长，单位秒。 |
| `duration_sec` | 视频时长，单位秒，与 duration_seconds 同值（两个名字都返回）；video_parts 上是这一个分 P 的时长，其他能力上多 P 视频是全部分 P 的总时长。 |
| `duration_text` | 时长的展示文本（如 12:34）。 |
| `view_count` | 浏览/播放数。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `danmaku_count` | 弹幕数。 |
| `favorite_count` | 收藏数。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_url` | 作者在原平台的主页链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |

完整参数和字段：<https://everyinfra.com/bilibili-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_fields_search>

#### `video`（视频详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `duration_seconds` | 时长，单位秒。 |
| `duration_sec` | 视频时长，单位秒，与 duration_seconds 同值（两个名字都返回）；video_parts 上是这一个分 P 的时长，其他能力上多 P 视频是全部分 P 的总时长。 |
| `view_count` | 浏览/播放数。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `danmaku_count` | 弹幕数。 |
| `favorite_count` | 收藏数。 |
| `coin_count` | 投币数。 |
| `share_count` | 分享/转发数。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `tags` | 标签数组。 |

完整参数和字段：<https://everyinfra.com/bilibili-api/video?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_fields_video>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_url` | 作者在原平台的主页链接。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `video_id` | 视频 BV 号。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/bilibili-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_fields_comments>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `user_id` | 用户在原平台的唯一 ID。 |
| `name` | 名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `avatar_url` | 头像图片链接。 |
| `gender` | 性别。 |
| `level` | 用户等级（0–6）。 |
| `is_verified` | 是否为平台认证账号（蓝V等）。 |
| `is_vip` | 是否为大会员。 |
| `school` | 学校。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/bilibili-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `duration_seconds` | 时长，单位秒。 |
| `duration_sec` | 视频时长，单位秒，与 duration_seconds 同值（两个名字都返回）；video_parts 上是这一个分 P 的时长，其他能力上多 P 视频是全部分 P 的总时长。 |
| `view_count` | 浏览/播放数。 |
| `danmaku_count` | 弹幕数。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_id` | 作者在原平台的唯一 ID。 |
| `author_url` | 作者在原平台的主页链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/bilibili-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_fields_user_posts>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 露营装备 --out videos.csv` | 2026-11-21 09:24 | 20 | $0.000556 |
| `python main.py video "<视频链接>" --out video.json` | 2026-11-21 09:24 | 1 | $0.000556 |
| `python main.py comments "<视频链接>" --out comments.csv` | 2026-11-21 09:25 | 10 | $0.000556 |
| `python main.py user <user_id>` | 2026-11-21 09:25 | 1 | $0.000556 |
| `python main.py posts <user_id> --out posts.csv` | 2026-11-21 09:26 | 20 | $0.000556 |

`video` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "BV1H44y1t7fU",
  "title": "新手小白第一次露营要买什么装备？看这个视频，看完保证马上退坑 👍",
  "text": "露营要买的装备非常多，坑也多，新手很容易手足无措\n\n今天来跟大家一起盘一盘，一次露营，都需要买些啥\n\n不过，还是建议大家…",
  "duration_seconds": 376,
  "view_count": 500337,
  "like_count": 8799,
  "comment_count": 654,
  "danmaku_count": 777,
  "favorite_count": 10092,
  "coin_count": 2816,
  "share_count": 3379,
  "posted_at": "2021-10-07T04:11:03+00:00",
  "category": "出行",
  "tags": [
    "旅行",
    "生活记录",
    "帐篷",
    "露营",
    "野营",
    "野外",
    "户外",
    "野餐",
    "露营装备"
  ],
  "duration_sec": 376
}
```

## English

This repo reads public Bilibili data with Python or curl. You can search videos by keyword, read video details and comments, and look up an uploader's profile and videos. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $0.56 per 1,000 calls, and failed calls are not charged. All 21 capabilities: <https://everyinfra.com/en/bilibili-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/bilibili
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 露营装备 --out videos.csv
python main.py video "<video url>" --out video.json
python main.py comments "<video url>" --out comments.csv
python main.py user <user_id>
python main.py posts <user_id> --out posts.csv
```

- Take the video link from the `url` field of a `search` result, for example https://www.bilibili.com/video/<BV id>.
- For `user` and `posts`, use the `author_id` from a `search` result as `user_id`. It is the number in the uploader's page link space.bilibili.com/<mid>.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"bilibili","action":"search","params":{"keyword":"露营装备"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `video`, `comments`, `profile`, and `user_posts` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $0.56 |
| `video` | $0.56 |
| `comments` | $0.56 |
| `profile` | $0.56 |
| `user_posts` | $0.56 |

- Billing is per call, about $0.00056 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Prices for the other 3 Bilibili capabilities are on the platform page: <https://everyinfra.com/en/bilibili-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_pricing>

### All endpoints and prices

21 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $0.56 |
| Details | `profile` | $0.56 |
| Posts by user | `user_posts` | $0.56 |
| Video details | `video` | $0.56 |
| Comments | `comments` | $0.56 |
| On-screen video comments | `danmaku` | $0.56 |
| Subtitles | `subtitles` | $0.79 |
| Popular | `popular` | $0.81 |
| Account search | `user_search` | $0.56 |
| General search | `general_search` | $0.79 |
| Comment replies | `comment_replies` | $0.56 |
| Video parts | `video_parts` | $0.56 |
| Followers | `followers` | $0.56 |
| Link recognition | `resolve_links` | $0.56 |
| Media download links | `media_links` | $0.79 |
| User dynamics | `user_dynamics` | $0.79 |
| Game reviews | `game_reviews` | $0.79 |
| Game score summary | `game_score` | $0.79 |
| Replies to a game review | `game_comment_replies` | $0.79 |
| Dynamic detail | `dynamic_detail` | $0.56 |
| Dynamic comments | `dynamic_comments` | $0.56 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/bilibili-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `duration_sec` | Video length in seconds, the same value as duration_seconds (both names are returned); on video_parts it is the length of that one part, elsewhere a multi-part video gives the total of all parts. |
| `duration_text` | Duration as displayed text (for example 12:34). |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `danmaku_count` | Danmaku (on-screen comment) count. **A Bilibili-specific engagement signal; read it alongside comment_count.** |
| `favorite_count` | Favorites. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `author_name` | Author's display name. |
| `author_id` | Author's unique ID on the platform. |
| `author_url` | Link to the author's profile on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |

All parameters and fields: <https://everyinfra.com/en/bilibili-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_fields_search>

#### `video` (video details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `duration_sec` | Video length in seconds, the same value as duration_seconds (both names are returned); on video_parts it is the length of that one part, elsewhere a multi-part video gives the total of all parts. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `danmaku_count` | Danmaku (on-screen comment) count. **A Bilibili-specific engagement signal; read it alongside comment_count.** |
| `favorite_count` | Favorites. |
| `coin_count` | Coins given. |
| `share_count` | Shares. null means not disclosed, not 0. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `tags` | Array of tags. |

All parameters and fields: <https://everyinfra.com/en/bilibili-api/video?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_fields_video>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `author_name` | Author's display name. |
| `author_id` | Author's unique ID on the platform. |
| `author_url` | Link to the author's profile on the platform. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `video_id` | BV number of the video. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/bilibili-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_fields_comments>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `user_id` | User's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `url` | Link to the record on the platform. |
| `avatar_url` | Avatar image link. |
| `gender` | Gender. |
| `level` | User level (0–6). |
| `is_verified` | Whether the platform verified the account. null means it cannot be determined. |
| `is_vip` | Whether the user is a Big Member (Bilibili's paid membership). |
| `school` | School. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/bilibili-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `duration_sec` | Video length in seconds, the same value as duration_seconds (both names are returned); on video_parts it is the length of that one part, elsewhere a multi-part video gives the total of all parts. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `danmaku_count` | Danmaku (on-screen comment) count. **A Bilibili-specific engagement signal; read it alongside comment_count.** |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `author_name` | Author's display name. |
| `author_id` | Author's unique ID on the platform. |
| `author_url` | Link to the author's profile on the platform. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/bilibili-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_fields_user_posts>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 露营装备 --out videos.csv` | 2026-11-21 09:24 | 20 | $0.000556 |
| `python main.py video "<video url>" --out video.json` | 2026-11-21 09:24 | 1 | $0.000556 |
| `python main.py comments "<video url>" --out comments.csv` | 2026-11-21 09:25 | 10 | $0.000556 |
| `python main.py user <user_id>` | 2026-11-21 09:25 | 1 | $0.000556 |
| `python main.py posts <user_id> --out posts.csv` | 2026-11-21 09:26 | 20 | $0.000556 |
