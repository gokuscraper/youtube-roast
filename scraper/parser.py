from scraper.models import DouyinUser, DouyinVideo


def parse_user(raw: dict) -> DouyinUser:
    user = raw.get("user", {}) or raw
    avatar = ""
    for key in ("avatar_larger", "avatar_medium", "avatar_thumb"):
        url_list = user.get(key, {}).get("url_list", [])
        if url_list:
            avatar = url_list[0]
            break
    return DouyinUser(
        nickname=user.get("nickname", ""),
        douyin_id=user.get("unique_id", "") or user.get("short_id", ""),
        sec_uid=user.get("sec_uid", ""),
        avatar=avatar,
        signature=user.get("signature", ""),
        follower_count=int(user.get("follower_count", 0)),
        following_count=int(user.get("following_count", 0)),
        total_favorited=int(user.get("total_favorited", 0)),
        video_count=int(user.get("aweme_count", 0)),
        ip_location=user.get("ip_location", ""),
        verified=bool(user.get("custom_verify", "")),
        raw=raw,
    )


def parse_videos(raw: dict) -> list[DouyinVideo]:
    aweme_list = raw.get("aweme_list", [])
    if not isinstance(aweme_list, list):
        return []
    videos = []
    for item in aweme_list:
        if not isinstance(item, dict):
            continue
        stats = item.get("statistics", {}) or {}
        videos.append(DouyinVideo(
            aweme_id=str(item.get("aweme_id", "")),
            desc=item.get("desc", ""),
            create_time=int(item.get("create_time", 0)),
            digg_count=int(stats.get("digg_count", 0)),
            comment_count=int(stats.get("comment_count", 0)),
            share_count=int(stats.get("share_count", 0)),
            play_count=int(stats.get("play_count", 0)),
            collect_count=int(stats.get("collect_count", 0)),
            is_top=bool(item.get("is_top", 0)),
            duration=int(item.get("duration", 0)),
            raw=item,
        ))
    return videos
