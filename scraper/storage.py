import json
from pathlib import Path
from typing import Optional

from scraper.models import YouTubeChannel, YouTubeVideo

DATA_ROOT = Path(__file__).resolve().parent.parent / "data"


def _channel_dir(channel_id: str) -> Path:
    return DATA_ROOT / channel_id.lower()


def save_raw(channel_id: str, channel: YouTubeChannel, videos: list[YouTubeVideo]):
    udir = _channel_dir(channel_id)
    udir.mkdir(parents=True, exist_ok=True)

    with open(udir / "channel.json", "w", encoding="utf-8") as f:
        json.dump(
            {k: v for k, v in channel.__dict__.items() if k != "raw"},
            f, ensure_ascii=False, indent=2,
        )
    with open(udir / "videos.json", "w", encoding="utf-8") as f:
        json.dump(
            [{k: v for k, v in v.__dict__.items() if k != "raw"} for v in videos],
            f, ensure_ascii=False, indent=2,
        )


def load_raw(channel_id: str) -> tuple[Optional[dict], Optional[list]]:
    udir = _channel_dir(channel_id)
    channel_raw = None
    videos_raw = None

    ch_path = udir / "channel.json"
    vid_path = udir / "videos.json"

    if ch_path.exists():
        with open(ch_path, "r", encoding="utf-8") as f:
            channel_raw = json.load(f)
    if vid_path.exists():
        with open(vid_path, "r", encoding="utf-8") as f:
            videos_raw = json.load(f)

    return channel_raw, videos_raw


def has_cached(channel_id: str) -> bool:
    udir = _channel_dir(channel_id)
    return (udir / "channel.json").exists() and (udir / "videos.json").exists()
