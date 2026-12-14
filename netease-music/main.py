"""网易云音乐 API 示例（NetEase Cloud Music API in Python）。

  python main.py toplist --out toplist.csv               # 榜单 / charts
  python main.py playlist 3778678 --out playlist.csv     # 歌单 / playlist
  python main.py comments "<歌曲 ID>" --out comments.csv # 歌曲评论 / comments
"""
import argparse

from everyinfra import fetch, report

SORTS = ["hot", "recommend", "time"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("toplist", help="官方榜单 / official charts")
    pl = sub.add_parser("playlist", help="歌单里的歌曲 / songs in a playlist")
    pl.add_argument("playlist_id")
    c = sub.add_parser("comments", help="歌曲评论 / comments on a song")
    c.add_argument("song_id")
    c.add_argument("--sort", choices=SORTS, help="hot 热度 / recommend 推荐 / time 时间")
    for x in (t, pl, c):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "toplist":
        rows, charged = fetch("toplist", {})
    elif a.cmd == "playlist":
        rows, charged = fetch("playlist", {"playlist_id": a.playlist_id})
    else:
        params = {"song_id": a.song_id, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("comments", params)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
