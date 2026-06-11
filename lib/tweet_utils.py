from scraper.models import YouTubeVideo


def format_videos_md(videos: list[YouTubeVideo]) -> str:
    parts = []
    for v in videos:
        text_indented = "\n> ".join(v.title.split("\n"))
        parts.append(
            f">{text_indented}\n\n"
            f"views: {v.view_count}, published: {v.published_time}"
        )
    return "\n---\n\n".join(parts)


def summarize_videos(videos: list[YouTubeVideo]) -> dict:
    if not videos:
        return {"count": 0}
    view_counts = []
    for v in videos:
        # "4.2K views" -> 4200
        import re
        m = re.search(r"([\d.]+)\s*([KMB]?)", v.view_count)
        if m:
            num = float(m.group(1))
            mult = {"K": 1_000, "M": 1_000_000, "B": 1_000_000_000}
            view_counts.append(int(num * mult.get(m.group(2), 1)))
    if not view_counts:
        view_counts = [0]
    return {
        "count": len(videos),
        "avg_views": round(sum(view_counts) / len(view_counts)),
        "max_views": max(view_counts),
    }
