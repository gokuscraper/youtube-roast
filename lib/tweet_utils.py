from scraper.models import DouyinVideo


def format_videos_md(videos: list[DouyinVideo]) -> str:
    parts = []
    for v in videos:
        text_indented = "\n> ".join(v.desc.split("\n"))
        parts.append(
            f">{text_indented}\n\n"
            f"likes: {v.digg_count}, comments: {v.comment_count}, "
            f"shares: {v.share_count}"
        )
    return "\n---\n\n".join(parts)


def summarize_videos(videos: list[DouyinVideo]) -> dict:
    """返回视频统计摘要。"""
    if not videos:
        return {"count": 0}
    likes = [v.digg_count for v in videos]
    comments = [v.comment_count for v in videos]
    shares = [v.share_count for v in videos]
    collects = [v.collect_count for v in videos]
    return {
        "count": len(videos),
        "avg_likes": round(sum(likes) / len(likes)),
        "max_likes": max(likes),
        "avg_comments": round(sum(comments) / len(comments)),
        "avg_shares": round(sum(shares) / len(shares)),
        "total_collects": sum(collects),
    }
