#!/usr/bin/env bash
# 网易云音乐 API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the NetEase Cloud Music API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh toplist
#   bash examples/curl.sh playlist 3778678     # 歌单数字 ID / a playlist id
#   bash examples/curl.sh comments "<song id>" # 歌曲数字 ID / a song id
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <toplist|playlist|comments> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a playlist id or a song id" >&2; exit 2; }; }

case "$action" in
  toplist)  params="{}" ;;
  playlist) need; params="{\"playlist_id\":\"$value\"}" ;;
  comments) need; params="{\"song_id\":\"$value\"}" ;;
  *) echo "unknown action: $action (use toplist, playlist or comments)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"netease_music\",\"action\":\"$action\",\"params\":$params}"
echo
