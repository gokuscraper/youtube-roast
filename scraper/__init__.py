from scraper.subprocess_client import fetch_all, shutdown
from scraper.models import DouyinUser, DouyinVideo

__all__ = [
    "fetch_all",
    "DouyinUser",
    "DouyinVideo",
    "shutdown",
]


def close_browser():
    shutdown()
