# 微信视频号 API（WeChat Channels API）

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读微信视频号公开数据：按关键词搜视频号视频，读账号资料、账号的视频列表、单条视频详情和评论。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 5 个接口每千次 $6.81 到 $60.00，失败不收费。这个平台全部 5 个接口：<https://everyinfra.com/wechat-channels-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/wechat-channels
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 咖啡 --out search.csv
python main.py account v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder
python main.py posts v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder --out posts.csv
python main.py video <视频 ID> --out video.json
python main.py comments <视频 ID> --out comments.csv
```

- `account` 和 `posts` 传账号 ID（形如 v2_…@finder，取自 `posts` 或 `video` 结果的 `author_username`），也可以传视频号主页上 sph 开头的视频号 ID。
- `search` 的结果没有视频 ID 和账号 ID，不能接着查 `video` 或 `posts`；`video` 和 `comments` 传 `posts` 结果里的 `id`，也可以传视频分享链接。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- `--pages N` 按 `next_page_token` 翻页，每翻一页算一次调用。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"wechat_channels","action":"search","params":{"keyword":"咖啡"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`user_posts`、`video`、`comments` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $60.00 |
| 主页或对象详情 | `profile` | $8.00 |
| 用户内容 | `user_posts` | $46.00 |
| 视频详情 | `video` | $6.81 |
| 评论 | `comments` | $8.00 |

- 按调用次数计费，每次约 $0.0068 到 $0.0600。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `--pages` 翻的每一页算一次调用。

### 全部接口和价格

这个平台线上共 5 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $60.00 |
| 视频详情 | `video` | $6.81 |
| 用户内容 | `user_posts` | $46.00 |
| 主页或对象详情 | `profile` | $8.00 |
| 评论 | `comments` | $8.00 |

每个接口的参数和返回字段：<https://everyinfra.com/wechat-channels-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_all>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `search_rank` | 在这次搜索结果里的名次，从 1 开始（search）。 |
| `title` | 标题。 |
| `cover_url` | 视频封面图链接（带签名，会过期）。 |
| `duration_sec` | 视频时长（秒）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_avatar_url` | 作者头像图片链接（多数平台带签名、会过期）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_seconds` | 时长，单位秒。 |

完整参数和字段：<https://everyinfra.com/wechat-channels-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_fields_search>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `username` | 视频号账号 ID，形如 v2_…@finder（profile），和请求的一致；可作为 user_posts 的 username。 |
| `display_name` | 显示名，可能与 username 不同。 |
| `bio` | 个人简介，账号自己填写的文本。 |
| `avatar_url` | 头像图片链接。 |
| `region` | 账号资料上显示的地区（profile），按平台原文（如 Beijing）。 |
| `post_count` | 账号发布的作品数（profile）。 |
| `collection_count` | 账号建的合集数（profile）；没建合集时没有。 |
| `live_duration_hours` | 账号资料里的直播时长，单位小时（profile），按平台给的原值。 |
| `linked_accounts` | 和这个视频号关联的其他微信账号（profile），每项 name 名称、type 类型（如 公众号）；没有关联账号时没有。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/wechat-channels-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_fields_profile>

#### `user_posts`（用户内容）

| 字段 | 含义 |
|---|---|
| `id` | 视频 ID（user_posts / video），纯数字字符串；作为 video 的 object_id 传回可读这条视频。 |
| `author_username` | 作者的视频号账号 ID，形如 v2_…@finder（user_posts / video）；作为 user_posts 的 username 传回可读这个账号的视频。 |
| `author_name` | 作者昵称（显示名）。 |
| `title` | 标题。 |
| `description` | 简介或描述，通常比 text 短。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `like_count` | 点赞数：search、user_posts、video 是视频的点赞，comments 是这条评论的点赞。 |
| `collect_count` | 收藏数（user_posts / video）。 |
| `share_count` | 分享/转发数。 |
| `comment_count` | 评论数。 |
| `duration_sec` | 视频时长（秒）。 |
| `video_width` | 视频画面宽度（像素）。 |
| `video_height` | 视频画面高度（像素）。 |
| `cover_url` | 视频封面图链接（带签名，会过期）。 |
| `video_url` | 视频文件地址（user_posts / video；带签名，约 24 小时内有效）。 |
| `video_decode_key` | 解密视频文件开头那段加密内容用的密钥（user_posts / video），和 video_url 配套。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_seconds` | 时长，单位秒。 |

完整参数和字段：<https://everyinfra.com/wechat-channels-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_fields_user_posts>

#### `video`（视频详情）

| 字段 | 含义 |
|---|---|
| `id` | 视频 ID（user_posts / video），纯数字字符串；作为 video 的 object_id 传回可读这条视频。 |
| `author_username` | 作者的视频号账号 ID，形如 v2_…@finder（user_posts / video）；作为 user_posts 的 username 传回可读这个账号的视频。 |
| `author_name` | 作者昵称（显示名）。 |
| `title` | 标题。 |
| `description` | 简介或描述，通常比 text 短。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `like_count` | 点赞数：search、user_posts、video 是视频的点赞，comments 是这条评论的点赞。 |
| `collect_count` | 收藏数（user_posts / video）。 |
| `share_count` | 分享/转发数。 |
| `comment_count` | 评论数。 |
| `duration_sec` | 视频时长（秒）。 |
| `video_width` | 视频画面宽度（像素）。 |
| `video_height` | 视频画面高度（像素）。 |
| `cover_url` | 视频封面图链接（带签名，会过期）。 |
| `video_url` | 视频文件地址（user_posts / video；带签名，约 24 小时内有效）。 |
| `video_decode_key` | 解密视频文件开头那段加密内容用的密钥（user_posts / video），和 video_url 配套。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_seconds` | 时长，单位秒。 |

完整参数和字段：<https://everyinfra.com/wechat-channels-api/video?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_fields_video>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 视频 ID（user_posts / video），纯数字字符串；作为 video 的 object_id 传回可读这条视频。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数：search、user_posts、video 是视频的点赞，comments 是这条评论的点赞。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `author_username` | 作者的视频号账号 ID，形如 v2_…@finder（user_posts / video）；作为 user_posts 的 username 传回可读这个账号的视频。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_avatar_url` | 作者头像图片链接（多数平台带签名、会过期）。 |
| `ip_location` | 评论者的 IP 属地，按视频号显示的原样，可能是中文也可能是英文，如 Beijing（comments）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/wechat-channels-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_fields_comments>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search 咖啡 --out search.csv` | 2026-11-29 18:49 | 6 | $0.060000 |
| `python main.py account v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder` | 2026-11-29 18:50 | 1 | $0.008000 |
| `python main.py posts v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder --out posts.csv` | 2026-11-29 18:50 | 15 | $0.046000 |
| `python main.py video <视频 ID> --out video.json` | 2026-11-29 18:50 | 1 | $0.006806 |
| `python main.py comments <视频 ID> --out comments.csv` | 2026-11-29 18:51 | 10 | $0.008000 |

`video` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "15065188354489060224",
  "title": "清真美食 炒荷鲜",
  "description": "清真美食（七十四）炒荷鲜   您听过一道菜叫‘炒荷鲜’吗？荷鲜在哪儿？这一盘里——莲子、核桃、菱角、藕、丝瓜，全是水里长…",
  "posted_at": "2026-11-29T00:00:00+00:00",
  "like_count": 2,
  "collect_count": 2,
  "share_count": 4,
  "comment_count": 0,
  "duration_sec": 95,
  "duration_seconds": 95
}
```

## English

This repo reads public WeChat Channels data with Python or curl. You can search WeChat Channels videos by keyword and read an account's profile, its videos, one video's details, and its comments. You need one EveryInfra API key and no platform account or cookie. These 5 capabilities cost $6.81 to $60.00 per 1,000 calls, and failed calls are not charged. All 5 capabilities: <https://everyinfra.com/en/wechat-channels-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/wechat-channels
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 咖啡 --out search.csv
python main.py account v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder
python main.py posts v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder --out posts.csv
python main.py video <video id> --out video.json
python main.py comments <video id> --out comments.csv
```

- For `account` and `posts`, pass the account id (v2_…@finder, the `author_username` in a `posts` or `video` result) or the sph… channel id shown on the account page.
- `search` results carry no video or account id, so they cannot feed `video` or `posts`. For `video` and `comments`, pass the `id` from a `posts` result or a video share link.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- `--pages N` follows `next_page_token` for N pages. Each page counts as one call.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"wechat_channels","action":"search","params":{"keyword":"咖啡"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile`, `user_posts`, `video`, and `comments` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $60.00 |
| `profile` | $8.00 |
| `user_posts` | $46.00 |
| `video` | $6.81 |
| `comments` | $8.00 |

- Billing is per call, about $0.0068 to $0.0600 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- Each page fetched with `--pages` counts as one call.

### All endpoints and prices

5 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Search | `search` | $60.00 |
| Video details | `video` | $6.81 |
| Posts by user | `user_posts` | $46.00 |
| Details | `profile` | $8.00 |
| Comments | `comments` | $8.00 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/wechat-channels-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_all>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `search_rank` | Position in this search's results, from 1 (search). |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `cover_url` | Cover image URL (signed, expires). |
| `duration_sec` | Video length in seconds. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_name` | Author's display name. |
| `author_avatar_url` | The commenter's avatar link (comments). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |

All parameters and fields: <https://everyinfra.com/en/wechat-channels-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_fields_search>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `username` | Username (@handle). |
| `display_name` | Display name; can differ from username. |
| `bio` | Profile bio written by the account; may contain line breaks and emoji. |
| `avatar_url` | Avatar image link. |
| `region` | Region shown on the account profile (profile), as written, such as Beijing. |
| `post_count` | Number of videos the account has published (profile). |
| `collection_count` | Number of collections the account has created (profile); absent when there is no figure. |
| `live_duration_hours` | Live-stream hours on the account profile (profile), as given. |
| `linked_accounts` | Other WeChat accounts linked to this Channels account (profile), each with name and type, such as an Official Account; absent when there are none. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/wechat-channels-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_fields_profile>

#### `user_posts` (user content)

| Field | Meaning |
|---|---|
| `id` | Video ID (a digit string) on user_posts and video rows; pass it as `object_id` to video or comments. |
| `author_username` | The author's WeChat Channels account ID, v2_...@finder (user_posts / video); pass it as `username` to user_posts. |
| `author_name` | Author's display name. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `description` | Summary or description, usually shorter than text. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `like_count` | Likes: the video's on search, user_posts and video rows, the comment's on comments rows. |
| `collect_count` | Times the video was saved (user_posts / video). |
| `share_count` | Shares. null means not disclosed, not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `duration_sec` | Video length in seconds. |
| `video_width` | Video frame width in pixels. |
| `video_height` | Video frame height in pixels. |
| `cover_url` | Cover image URL (signed, expires). |
| `video_url` | Video file URL (user_posts / video; signed, valid for about 24 hours). |
| `video_decode_key` | Key for decrypting the encrypted start of the video file (user_posts / video); it belongs to that video_url. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |

All parameters and fields: <https://everyinfra.com/en/wechat-channels-api/user_posts?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_fields_user_posts>

#### `video` (video details)

| Field | Meaning |
|---|---|
| `id` | Video ID (a digit string) on user_posts and video rows; pass it as `object_id` to video or comments. |
| `author_username` | The author's WeChat Channels account ID, v2_...@finder (user_posts / video); pass it as `username` to user_posts. |
| `author_name` | Author's display name. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `description` | Summary or description, usually shorter than text. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `like_count` | Likes: the video's on search, user_posts and video rows, the comment's on comments rows. |
| `collect_count` | Times the video was saved (user_posts / video). |
| `share_count` | Shares. null means not disclosed, not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `duration_sec` | Video length in seconds. |
| `video_width` | Video frame width in pixels. |
| `video_height` | Video frame height in pixels. |
| `cover_url` | Cover image URL (signed, expires). |
| `video_url` | Video file URL (user_posts / video; signed, valid for about 24 hours). |
| `video_decode_key` | Key for decrypting the encrypted start of the video file (user_posts / video); it belongs to that video_url. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |

All parameters and fields: <https://everyinfra.com/en/wechat-channels-api/video?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_fields_video>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | Video ID (a digit string) on user_posts and video rows; pass it as `object_id` to video or comments. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes: the video's on search, user_posts and video rows, the comment's on comments rows. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `author_username` | The author's WeChat Channels account ID, v2_...@finder (user_posts / video); pass it as `username` to user_posts. |
| `author_name` | Author's display name. |
| `author_avatar_url` | The commenter's avatar link (comments). |
| `ip_location` | The commenter's IP region as Channels displays it, in Chinese characters or in English, such as Beijing (comments). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/wechat-channels-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_fields_comments>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search 咖啡 --out search.csv` | 2026-11-29 18:49 | 6 | $0.060000 |
| `python main.py account v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder` | 2026-11-29 18:50 | 1 | $0.008000 |
| `python main.py posts v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder --out posts.csv` | 2026-11-29 18:50 | 15 | $0.046000 |
| `python main.py video <video id> --out video.json` | 2026-11-29 18:50 | 1 | $0.006806 |
| `python main.py comments <video id> --out comments.csv` | 2026-11-29 18:51 | 10 | $0.008000 |
