import json
import subprocess
import sys
from pathlib import Path

from scraper.models import DouyinUser, DouyinVideo

_WORKER = str(Path(__file__).resolve().parent / "worker.py")


def _parse_user(d: dict) -> DouyinUser:
    return DouyinUser(
        nickname=d.get("nickname", ""),
        douyin_id=d.get("douyin_id", ""),
        sec_uid=d.get("sec_uid", ""),
        avatar=d.get("avatar", ""),
        signature=d.get("signature", ""),
        follower_count=d.get("follower_count", 0),
        following_count=d.get("following_count", 0),
        total_favorited=d.get("total_favorited", 0),
        video_count=d.get("video_count", 0),
        ip_location=d.get("ip_location", ""),
        verified=d.get("verified", False),
        raw=d.get("raw", {}),
    )


def _parse_video(d: dict) -> DouyinVideo:
    return DouyinVideo(
        aweme_id=d.get("aweme_id", ""),
        desc=d.get("desc", ""),
        create_time=d.get("create_time", 0),
        digg_count=d.get("digg_count", 0),
        comment_count=d.get("comment_count", 0),
        share_count=d.get("share_count", 0),
        play_count=d.get("play_count", 0),
        collect_count=d.get("collect_count", 0),
        is_top=d.get("is_top", False),
        duration=d.get("duration", 0),
        raw=d.get("raw", {}),
    )


def fetch_all(url: str) -> tuple[DouyinUser, list[DouyinVideo]]:
    """在子进程中运行爬虫，返回 (DouyinUser, list[DouyinVideo])。"""
    proc = subprocess.Popen(
        [sys.executable, _WORKER],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=False,
    )

    cmd = json.dumps({"url": url})
    out_b, err_b = proc.communicate(input=cmd.encode("utf-8"), timeout=300)

    out = out_b.decode("utf-8", errors="replace")
    err = err_b.decode("utf-8", errors="replace")

    user = None
    videos = []

    for line in out.strip().split("\n"):
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue

        t = msg.get("type")
        if t == "error":
            raise RuntimeError(msg.get("message", "Unknown error"))
        elif t == "result":
            user = _parse_user(msg.get("user", {}))
            videos = [_parse_video(v) for v in msg.get("videos", [])]

    if user is None:
        raise RuntimeError(f"Worker did not return a result")

    return user, videos


def shutdown():
    """子进程模式下 shutdown 是无操作的（进程已退出）。"""
    pass
