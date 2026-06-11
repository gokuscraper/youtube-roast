from dataclasses import dataclass, field
from typing import Optional


@dataclass
class YouTubeChannel:
    channel_name: str
    channel_id: str
    handle: str
    avatar: str
    description: str
    subscriber_count: int
    subscriber_text: str
    video_count: int
    channel_tags: list[str] = field(default_factory=list)
    verified: bool = False
    raw: dict = field(default_factory=dict)


@dataclass
class YouTubeVideo:
    video_id: str
    title: str
    view_count: str
    published_time: str
    thumbnail_url: str
    video_url: str
    is_live: bool = False
    description: str = ""
    duration: int = 0
    raw: dict = field(default_factory=dict)
