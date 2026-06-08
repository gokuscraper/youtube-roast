from dataclasses import dataclass, field
from typing import Optional


@dataclass
class DouyinUser:
    nickname: str
    douyin_id: str
    sec_uid: str
    avatar: str
    signature: str
    follower_count: int
    following_count: int
    total_favorited: int
    video_count: int
    ip_location: str = ""
    verified: bool = False
    raw: dict = field(default_factory=dict)


@dataclass
class DouyinVideo:
    aweme_id: str
    desc: str
    create_time: int
    digg_count: int
    comment_count: int
    share_count: int
    play_count: int
    collect_count: int = 0
    is_top: bool = False
    duration: int = 0
    raw: dict = field(default_factory=dict)
