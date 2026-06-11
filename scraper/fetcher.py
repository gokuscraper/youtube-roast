import re
from urllib.parse import urlparse

from tutubo import Channel

from scraper.models import YouTubeChannel, YouTubeVideo


def _parse_count(text: str) -> int:
    if not text:
        return 0
    text = text.strip()
    multipliers = {"K": 1_000, "M": 1_000_000, "B": 1_000_000_000}
    m = re.search(r"([\d.]+)\s*([KMB]?)", text)
    if m:
        num = float(m.group(1))
        suffix = m.group(2)
        return int(num * multipliers.get(suffix, 1))
    m = re.search(r"[\d,]+", text)
    if m:
        return int(m.group(0).replace(",", ""))
    return 0


def _extract_handle(url: str) -> str:
    url = url.strip()
    if not url.startswith("http"):
        if url.startswith("@"):
            return f"https://www.youtube.com/{url}"
        return f"https://www.youtube.com/@{url}"
    return url


def _clean_handle(c) -> str:
    raw = getattr(c, "vanity_url", "") or c.channel_id
    if raw.startswith("http"):
        raw = raw.rsplit("/", 1)[-1]
    if raw.startswith("@"):
        return raw
    if c.channel_id:
        return f"UC...{c.channel_id[-6:]}"
    return raw


def fetch_all(url: str) -> tuple[YouTubeChannel, list[YouTubeVideo]]:
    url = _extract_handle(url)
    c = Channel(url)

    sub_count = _parse_count(c.subscribers or "")
    vid_count = _parse_count(c.video_count_label or "")
    channel_tags = getattr(c, "keywords", []) or []

    channel = YouTubeChannel(
        channel_name=c.channel_name or "",
        channel_id=c.channel_id or "",
        handle=_clean_handle(c),
        avatar=getattr(c, "thumbnail_url", "") or "",
        description=c.description or "",
        subscriber_count=sub_count,
        subscriber_text=c.subscribers or "",
        video_count=vid_count,
        channel_tags=channel_tags,
    )

    videos = []
    for i, v in enumerate(c.videos):
        if i >= 20:
            break
        videos.append(YouTubeVideo(
            video_id=v.video_id or "",
            title=v.title or "",
            view_count=v.view_count or "",
            published_time=v.published_time or "",
            thumbnail_url=getattr(v, "thumbnail_url", "") or "",
            video_url=v.watch_url or "",
            is_live=v.is_live if hasattr(v, "is_live") else False,
            description=v.description or "",
        ))

    return channel, videos
