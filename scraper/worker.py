"""
scraper/worker.py — 在独立进程中运行爬虫，通过 stdin/stdout JSON 通信。

协议：
  主进程 → stdin:  {"url": "..."}
  主进程 ← stdout: {"type": "log",  "message": "..."}      (进度消息)
  主进程 ← stdout: {"type": "result", "user": {...}, "videos": [...]}  (最终结果)
  主进程 ← stdout: {"type": "error", "message": "..."}      (错误)
"""

import io
import json
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scraper.fetcher import fetch_all
from scraper.client import shutdown
from scraper.models import DouyinUser, DouyinVideo


def _log(msg: str):
    _send({"type": "log", "message": msg})


def _send(data: dict):
    sys.stdout.write(json.dumps(data, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def _user_to_dict(u: DouyinUser) -> dict:
    return {
        "nickname": u.nickname,
        "douyin_id": u.douyin_id,
        "sec_uid": u.sec_uid,
        "avatar": u.avatar,
        "signature": u.signature,
        "follower_count": u.follower_count,
        "following_count": u.following_count,
        "total_favorited": u.total_favorited,
        "video_count": u.video_count,
        "ip_location": u.ip_location,
        "verified": u.verified,
        "raw": u.raw,
    }


def _video_to_dict(v: DouyinVideo) -> dict:
    return {
        "aweme_id": v.aweme_id,
        "desc": v.desc,
        "create_time": v.create_time,
        "digg_count": v.digg_count,
        "comment_count": v.comment_count,
        "share_count": v.share_count,
        "play_count": v.play_count,
        "collect_count": v.collect_count,
        "is_top": v.is_top,
        "duration": v.duration,
        "raw": v.raw,
    }


def main():
    line = sys.stdin.readline()
    if not line:
        return

    try:
        cmd = json.loads(line)
        url = cmd.get("url", "")
    except json.JSONDecodeError as e:
        _send({"type": "error", "message": f"Invalid command: {e}"})
        return

    if not url:
        _send({"type": "error", "message": "Missing 'url' field"})
        return

    _log("Launching browser...")
    _log(f"Scraping...")

    try:
        user, videos = fetch_all(url)
    except Exception as e:
        try:
            shutdown()
        except Exception:
            pass
        _send({"type": "error", "message": str(e)})
        return

    _log(f"Done: {len(videos)} videos for {user.nickname}")

    try:
        shutdown()
    except Exception:
        pass

    _send({
        "type": "result",
        "user": _user_to_dict(user),
        "videos": [_video_to_dict(v) for v in videos],
    })


if __name__ == "__main__":
    main()
