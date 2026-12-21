# 中国社媒数据 API 示例：微博、知乎、B 站、公众号、视频号、豆瓣、头条（China Social Media API）

[中文](#中文) · [English](#english)

## 中文

11 个平台的公开数据，用 Python 或 curl 读。每个平台一个目录，能单独运行。只需一把 EveryInfra API Key，不用平台账号和 Cookie。

| 平台 | 示例里有什么 | 每千次 | 全部接口 |
|---|---|---|---|
| [微博](weibo/) | 按关键词搜微博，读单条微博详情和评论，查博主资料和他发布的微博 | $0.56 到 $0.81 | [29](https://everyinfra.com/weibo-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=weibo_zh_table) |
| [知乎](zhihu/) | 按关键词搜内容，读回答或文章的详情和评论，查作者主页和他写的文章 | $0.56 到 $0.79 | [28](https://everyinfra.com/zhihu-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_zh_table) |
| [B 站](bilibili/) | 按关键词搜视频，读视频详情和评论，查 UP 主主页和投稿 | $0.56 | [21](https://everyinfra.com/bilibili-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_zh_table) |
| [微信公众号](wechat-oa/) | 按关键词搜文章，读文章正文和留言，查公众号资料 | $5.56 到 $8.00 | [13](https://everyinfra.com/wechat-oa-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_zh_table) |
| [微信视频号](wechat-channels/) | 按关键词搜视频号视频，读账号资料、账号的视频列表、单条视频详情和评论 | $6.81 到 $60.00 | [5](https://everyinfra.com/wechat-channels-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_zh_table) |
| [豆瓣](douban/) | 按关键词搜书、电影和音乐条目，读条目的短评和长评，读小组话题和回复 | $1.39 到 $24.00 | [4](https://everyinfra.com/douban-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_zh_table) |
| [今日头条](toutiao/) | 读用户资料、用户的发文列表和文章详情 | $0.56 | [6](https://everyinfra.com/toutiao-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=toutiao_zh_table) |
| [优酷](youku/) | 按关键词搜节目和视频，读视频详情和创作者资料 | $1.39 | [4](https://everyinfra.com/youku-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=youku_zh_table) |
| [爱奇艺](iqiyi/) | 按关键词搜视频，读单条视频详情，按剧名查国际站专辑的分集和演员 | $1.39 | [3](https://everyinfra.com/iqiyi-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=iqiyi_zh_table) |
| [网易云音乐](netease-music/) | 读官方榜单、歌单里的歌曲和歌曲评论 | $0.56 | [3](https://everyinfra.com/netease-music-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_zh_table) |
| [NodeSeek](nodeseek/) | 读最新帖子和板块下的帖子，帖子正文和评论 | $0.79 | [4](https://everyinfra.com/nodeseek-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_zh_table) |

「全部接口」一列是这个平台在线上一共有多少个接口，这 11 个平台合计 120 个。

### 快速开始

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/weibo
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search 露营装备
```

换平台就进另一个目录，命令写在那个目录的 README 里。API Key 在控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zh_quickstart#quickstart>

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zh_mcp>

### 怎么收费

按调用次数计费，没有月费。支持在控制台设置单 Key 消费上限与 RPM 速率限制。个别接口查到「内容不存在」也算一次调用，写在那个平台的 README 里。价格见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zh_pricing>

用数据时请遵守所在地法律和平台条款，用到昵称、头像等个人信息时只留业务用得上的字段。

## English

Read public data from 11 platforms with Python or curl. Each platform has its own folder that runs on its own. You need one EveryInfra API key and no platform account or cookie.

| Platform | What the example reads | Per 1,000 calls | All endpoints |
|---|---|---|---|
| [Weibo](weibo/) | Search posts by keyword, read a single post and its comments, and look up an account's profile and posts | $0.56 to $0.81 | [29](https://everyinfra.com/en/weibo-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=weibo_en_table) |
| [Zhihu](zhihu/) | Search content by keyword, read an answer or article with its comments, and look up an author's profile and articles | $0.56 to $0.79 | [28](https://everyinfra.com/en/zhihu-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=zhihu_en_table) |
| [Bilibili](bilibili/) | Search videos by keyword, read video details and comments, and look up an uploader's profile and videos | $0.56 | [21](https://everyinfra.com/en/bilibili-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=bilibili_en_table) |
| [WeChat Official Accounts](wechat-oa/) | Search articles by keyword, read article text and comments, and look up an official account's profile | $5.56 to $8.00 | [13](https://everyinfra.com/en/wechat-oa-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_oa_en_table) |
| [WeChat Channels](wechat-channels/) | Search WeChat Channels videos by keyword and read an account's profile, its videos, one video's details, and its comments | $6.81 to $60.00 | [5](https://everyinfra.com/en/wechat-channels-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=wechat_channels_en_table) |
| [Douban](douban/) | Search books, movies, and music by keyword, read the short comments and long reviews of an item, and read a group topic with its replies | $1.39 to $24.00 | [4](https://everyinfra.com/en/douban-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=douban_en_table) |
| [Toutiao](toutiao/) | Read a user's profile, the user's posts, and an article's details | $0.56 | [6](https://everyinfra.com/en/toutiao-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=toutiao_en_table) |
| [Youku](youku/) | Search shows and videos by keyword and read a video's details and a creator's profile | $1.39 | [4](https://everyinfra.com/en/youku-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=youku_en_table) |
| [iQIYI](iqiyi/) | Search videos by keyword, read the details of one video, and look up a series on the international site with its episodes and cast | $1.39 | [3](https://everyinfra.com/en/iqiyi-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=iqiyi_en_table) |
| [NetEase Cloud Music](netease-music/) | Read the official charts, the songs in a playlist, and a song's comments | $0.56 | [3](https://everyinfra.com/en/netease-music-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=netease_music_en_table) |
| [NodeSeek](nodeseek/) | Read the latest posts and a board's posts, plus a post's full text and its comments | $0.79 | [4](https://everyinfra.com/en/nodeseek-api?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=nodeseek_en_table) |

The last column is the number of live endpoints for that platform, 120 in total.

### Quick start

```bash
git clone https://github.com/everyinfra/china-social-media-api.git
cd china-social-media-api/weibo
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search 露营装备
```

For another platform, go to its folder. The commands are in that folder's README. Create the API key in the console: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=en_quickstart#quickstart>

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=en_mcp>

### Price

Billing is per call, with no monthly fee. Set per-key USD spend caps and RPM limits in the console. A few endpoints count "this item does not exist" as one call, and the platform's README says so. Prices: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=china-social-media-api&utm_content=en_pricing>

Follow applicable law and each platform's terms when you use the data. When you use personal information such as nicknames and avatars, keep only the fields you need.

<!-- ecosystem-shelf -->
## Official EveryInfra Ecosystem (138 Platforms · 1,142 Structured APIs)

- **Cloud CLI** (no local Chrome/cookies): [`everyinfra/everyinfra-cli`](https://github.com/everyinfra/everyinfra-cli) (`npx @everyinfra/cli` · `uvx --from everyinfra-cli everyinfra`)
- **Dify Marketplace Official Plugin**: [EveryInfra on Dify Marketplace](https://marketplace.dify.ai/plugins/everyinfra/everyinfra)
- **n8n Verified Community Node**: [`n8n-nodes-everyinfra@0.2.3`](https://github.com/everyinfra/n8n-nodes-everyinfra)
- **Official Chrome Extension**: [EveryInfra on Chrome Web Store](https://chromewebstore.google.com/detail/gnmkblkcbedikacekhcbjklafgdifknk)
- **MCP Server & SDKs** (Node · Python · Go · Ruby · LangChain · CrewAI · LlamaIndex · Haystack · PydanticAI · OpenAI Agents · Vercel AI): [`everyinfra/everyinfra-agent-plugins`](https://github.com/everyinfra/everyinfra-agent-plugins)
- **Full API Docs & Console**: [everyinfra.com/en/docs](https://everyinfra.com/en/docs?ref=d1-repo-cnsoc-b1)
<!-- /ecosystem-shelf -->

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com/en/xiaohongshu-api?ref=d1-repo-cnsoc-b1)
<!-- /company-info -->

## License

MIT
