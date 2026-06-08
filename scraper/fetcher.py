import re

import httpx

from scraper.client import fetch_data
from scraper.models import DouyinUser, DouyinVideo
from scraper.parser import parse_user, parse_videos
from scraper.storage import save_raw


_URL_RE = re.compile(r"https?://[\w.-]*douyin\.[\w./?=&%-]+")


def _extract_url(text: str) -> str:
    """从任意文本中提取抖音链接。"""
    m = _URL_RE.search(text)
    if m:
        return m.group(0)
    raise ValueError(f"未找到抖音链接: {text[:60]}")


def extract_sec_uid(text: str) -> str:
    """从抖音用户链接或文本中提取 sec_user_id，支持短链接和长链接。"""
    url = _extract_url(text.strip())
    if re.search(r"v\.douyin\.com|v\.iesdouyin\.com", url):
        resp = httpx.get(url, follow_redirects=True, timeout=10)
        url = str(resp.url)
    m = re.search(r"douyin\.com/user/([^?/]+)", url)
    if m:
        return m.group(1)
    from urllib.parse import parse_qs, urlparse
    qs = parse_qs(urlparse(url).query)
    if "sec_uid" in qs:
        return qs["sec_uid"][0]
    raise ValueError(f"无法从链接提取 sec_user_id: {url}")


def fetch_all(url: str) -> tuple[DouyinUser, list[DouyinVideo]]:
    """采集抖音用户信息 + 作品列表。"""
    sec_uid = extract_sec_uid(url)
    user_raw, posts_raw = fetch_data(sec_uid)
    save_raw(sec_uid, user_raw, posts_raw)
    return parse_user(user_raw), parse_videos(posts_raw)
