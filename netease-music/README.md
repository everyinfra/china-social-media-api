# 网易云音乐 API（NetEase Cloud Music API）

[中文](#中文) · [English](#english)

## 中文

本仓库用 Python 或 curl 读网易云音乐公开数据：读官方榜单、歌单里的歌曲和歌曲评论。只需一把 EveryInfra API Key，不用平台账号和 Cookie。这 3 个接口每千次 $0.56，失败不收费。这个平台全部 3 个接口：<https://everyinfra.com/netease-music-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/netease-music
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py toplist --out toplist.csv
python main.py playlist 3778678 --out playlist.csv
python main.py comments "<歌曲 ID>" --out comments.csv
```

- `playlist` 传歌单数字 ID 或含 playlist?id= 的歌单链接；3778678 是热歌榜。
- `comments` 传歌曲数字 ID，用 `playlist` 或 `toplist` 结果里的 `track_id`；歌单 ID 不能代替歌曲 ID。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"netease_music","action":"toplist","params":{}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`playlist`、`comments` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 榜单 | `toplist` | $0.56 |
| 播放列表 | `playlist` | $0.56 |
| 评论 | `comments` | $0.56 |

- 按调用次数计费，每次约 $0.00056。失败、参数错误和鉴权失败不收费，空结果也不收费。
- `toplist` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `playlist` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `comments` 按要的条数计费，每 50 条算一次调用，没返回数据的部分不收费。

### 全部接口和价格

这个平台线上共 3 个接口，2026-12-14 的价格。上面示例没用到的，用同一个地址换 `action` 就能调。

| 接口 | `action` | 每千次 |
|---|---|---|
| 榜单 | `toplist` | $0.56 |
| 播放列表 | `playlist` | $0.56 |
| 评论 | `comments` | $0.56 |

每个接口的参数和返回字段：<https://everyinfra.com/netease-music-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_zh_all>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `toplist`（榜单）

| 字段 | 含义 |
|---|---|
| `rank` | 榜单名次。 |
| `track_id` | 曲目 ID。 |
| `track_name` | 曲目名。 |
| `duration_ms` | 时长，**单位毫秒**（除以 1000 才是秒）。 |
| `artists` | 艺人列表。 |
| `artist_ids` | 艺人 ID 列表。 |
| `album_id` | 专辑 ID。 |
| `album_name` | 专辑名。 |
| `album_cover_url` | 专辑封面。 |
| `published_at` | 发行时间。 |
| `is_explicit` | 是否含限制级内容。 |
| `popularity_score` | 网易云热度分，**0–100 分制**，不是播放量。 |
| `track_url` | 曲目链接。 |
| `playlist_id` | 歌单 ID。 |
| `playlist_name` | 歌单名。 |
| `playlist_type` | 歌单类型。 |
| `playlist_cover_url` | 歌单封面。 |
| `playlist_track_count` | 歌单曲目数。 |
| `playlist_play_count` | 歌单播放量。 |
| `playlist_subscribed_count` | 歌单收藏数。 |
| `playlist_updated_at` | 歌单最近更新时间。 |
| `snapshotted_at` | 该条数据的抓取时刻。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `track_alias` | 曲目别名（副标题/外文名）。 |

完整参数和字段：<https://everyinfra.com/netease-music-api/toplist?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_zh_fields_toplist>

#### `playlist`（播放列表）

| 字段 | 含义 |
|---|---|
| `rank` | 榜单名次。 |
| `track_id` | 曲目 ID。 |
| `track_name` | 曲目名。 |
| `track_alias` | 曲目别名（副标题/外文名）。 |
| `duration_ms` | 时长，**单位毫秒**（除以 1000 才是秒）。 |
| `artists` | 艺人列表。 |
| `artist_ids` | 艺人 ID 列表。 |
| `album_id` | 专辑 ID。 |
| `album_name` | 专辑名。 |
| `album_cover_url` | 专辑封面。 |
| `published_at` | 发行时间。 |
| `is_explicit` | 是否含限制级内容。 |
| `popularity_score` | 网易云热度分，**0–100 分制**，不是播放量。 |
| `track_url` | 曲目链接。 |
| `playlist_id` | 歌单 ID。 |
| `playlist_name` | 歌单名。 |
| `playlist_type` | 歌单类型。 |
| `playlist_cover_url` | 歌单封面。 |
| `playlist_track_count` | 歌单曲目数。 |
| `playlist_play_count` | 歌单播放量。 |
| `playlist_subscribed_count` | 歌单收藏数。 |
| `playlist_updated_at` | 歌单最近更新时间。 |
| `snapshotted_at` | 该条数据的抓取时刻。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/netease-music-api/playlist?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_zh_fields_playlist>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `song_id` | 歌曲 ID。 |
| `song_name` | 歌曲名。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `like_count` | 点赞数。 |
| `reply_count` | 回复数，通常用于评论的子回复。 |
| `is_hot` | 是否为热门内容。 |
| `is_reply` | 该评论是否为回复。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_avatar_url` | 评论作者头像。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/netease-music-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_zh_fields_comments>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py toplist --out toplist.csv` | 2026-12-06 09:31 | 20 | $0.000556 |
| `python main.py playlist 3778678 --out playlist.csv` | 2026-12-06 09:32 | 20 | $0.000556 |
| `python main.py comments "<歌曲 ID>" --out comments.csv` | 2026-12-06 09:32 | 50 | $0.000556 |

`playlist` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "published_at": "2022-08-19T16:00:00+00:00",
  "playlist_track_count": "200",
  "playlist_play_count": "14282596352",
  "playlist_subscribed_count": "13279415"
}
```

## English

This repo reads public NetEase Cloud Music data with Python or curl. You can read the official charts, the songs in a playlist, and a song's comments. You need one EveryInfra API key and no platform account or cookie. These 3 capabilities cost $0.56 per 1,000 calls, and failed calls are not charged. All 3 capabilities: <https://everyinfra.com/en/netease-music-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/netease-music
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py toplist --out toplist.csv
python main.py playlist 3778678 --out playlist.csv
python main.py comments "<song id>" --out comments.csv
```

- For `playlist`, pass a numeric playlist id or a link containing playlist?id=. 3778678 is the Hot Songs chart.
- For `comments`, pass a numeric song id; use the `track_id` from a `playlist` or `toplist` result. A playlist id does not work here.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"netease_music","action":"toplist","params":{}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `playlist` and `comments` are in [examples/curl.sh](examples/curl.sh).

### Price

| `action` | Per 1,000 calls |
|---|---|
| `toplist` | $0.56 |
| `playlist` | $0.56 |
| `comments` | $0.56 |

- Billing is per call, about $0.00056 each. Failed calls, parameter errors and authentication failures are not charged, and neither are empty results.
- `toplist` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `playlist` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `comments` is billed by the rows you ask for: every 50 rows count as one call, and blocks that come back with no rows are not charged.

### All endpoints and prices

3 endpoints are live, with prices as of 2026-12-14. To call one that the example does not use, keep the same URL and change `action`.

| Endpoint | `action` | Per 1,000 calls |
|---|---|---|
| Music charts | `toplist` | $0.56 |
| Playlist | `playlist` | $0.56 |
| Comments | `comments` | $0.56 |

Parameters and fields for each endpoint: <https://everyinfra.com/en/netease-music-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_en_all>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `toplist` (music charts)

| Field | Meaning |
|---|---|
| `rank` | Position on the chart. |
| `track_id` | Track ID. |
| `track_name` | Track name. |
| `duration_ms` | Duration in milliseconds (divide by 1000 for seconds). |
| `artists` | List of artists. |
| `artist_ids` | List of artist IDs. |
| `album_id` | Album ID. |
| `album_name` | Album name. |
| `album_cover_url` | Album cover. |
| `published_at` | Release time. |
| `is_explicit` | Whether the track has explicit content. |
| `popularity_score` | NetEase Cloud Music popularity score on a 0-100 scale; it is not a play count. |
| `track_url` | Track link. |
| `playlist_id` | Playlist ID. |
| `playlist_name` | Playlist name. |
| `playlist_type` | Playlist type. |
| `playlist_cover_url` | Playlist cover. |
| `playlist_track_count` | Number of tracks in the playlist. |
| `playlist_play_count` | Playlist play count. |
| `playlist_subscribed_count` | Number of times the playlist is saved. |
| `playlist_updated_at` | Time the playlist was last updated. |
| `snapshotted_at` | Time this record was captured. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `track_alias` | Track alias (subtitle or foreign-language name). |

All parameters and fields: <https://everyinfra.com/en/netease-music-api/toplist?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_en_fields_toplist>

#### `playlist` (playlist)

| Field | Meaning |
|---|---|
| `rank` | Position on the chart. |
| `track_id` | Track ID. |
| `track_name` | Track name. |
| `track_alias` | Track alias (subtitle or foreign-language name). |
| `duration_ms` | Duration in milliseconds (divide by 1000 for seconds). |
| `artists` | List of artists. |
| `artist_ids` | List of artist IDs. |
| `album_id` | Album ID. |
| `album_name` | Album name. |
| `album_cover_url` | Album cover. |
| `published_at` | Release time. |
| `is_explicit` | Whether the track has explicit content. |
| `popularity_score` | NetEase Cloud Music popularity score on a 0-100 scale; it is not a play count. |
| `track_url` | Track link. |
| `playlist_id` | Playlist ID. |
| `playlist_name` | Playlist name. |
| `playlist_type` | Playlist type. |
| `playlist_cover_url` | Playlist cover. |
| `playlist_track_count` | Number of tracks in the playlist. |
| `playlist_play_count` | Playlist play count. |
| `playlist_subscribed_count` | Number of times the playlist is saved. |
| `playlist_updated_at` | Time the playlist was last updated. |
| `snapshotted_at` | Time this record was captured. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/netease-music-api/playlist?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_en_fields_playlist>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `song_id` | Song ID. |
| `song_name` | Song name. |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `reply_count` | Replies, usually replies to a comment. null means not disclosed. |
| `is_hot` | Whether the item is popular. |
| `is_reply` | Whether the comment is a reply. |
| `author_name` | Author's display name. |
| `author_avatar_url` | Avatar of the comment author. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/netease-music-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_en_fields_comments>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py toplist --out toplist.csv` | 2026-12-06 09:31 | 20 | $0.000556 |
| `python main.py playlist 3778678 --out playlist.csv` | 2026-12-06 09:32 | 20 | $0.000556 |
| `python main.py comments "<song id>" --out comments.csv` | 2026-12-06 09:32 | 50 | $0.000556 |
