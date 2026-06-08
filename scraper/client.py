import asyncio
import atexit
import sys
import threading
import time

# Windows + Anaconda 下 Playwright 需要 Proactor 事件循环
if sys.platform == "win32":
    try:
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    except AttributeError:
        pass

from cloakbrowser import launch

from scraper.config import BASE_URL, HEADLESS, VIEWPORT, PAGE_LOAD_TIMEOUT

_browser = None
_context = None
_page = None
_lock = threading.Lock()


def get_browser():
    global _browser
    if _browser is None:
        with _lock:
            if _browser is None:
                _browser = launch(headless=HEADLESS)
                atexit.register(shutdown)
    return _browser


def shutdown():
    global _browser, _context, _page
    if _page:
        try:
            _page.close()
        except Exception:
            pass
        _page = None
    if _context:
        try:
            _context.close()
        except Exception:
            pass
        _context = None
    if _browser:
        try:
            _browser.close()
        except Exception:
            pass
        _browser = None


def _get_page():
    """获取全局持久化 page（首次自动创建 + 初始化抖音 session）。"""
    global _context, _page
    if _page is None or _page.is_closed():
        browser = get_browser()
        _context = browser.new_context(viewport=VIEWPORT)
        _page = _context.new_page()
        _page.set_default_timeout(PAGE_LOAD_TIMEOUT)
        _ensure_session()
    return _page


def _ensure_session():
    """打开抖音首页获取匿名 cookie。"""
    for attempt in range(3):
        try:
            _page.goto(BASE_URL, wait_until="load", timeout=15000)
            time.sleep(3)
            return
        except Exception:
            if attempt < 2:
                time.sleep(2)
            else:
                raise


def fetch_data(sec_uid: str) -> tuple[dict, dict]:
    """访问抖音用户主页，拦截 profile 和 post 两个 API 响应。"""
    page = _get_page()
    url = f"{BASE_URL}/user/{sec_uid}"

    user_data = {}
    posts_data = {}

    def _on_response(response):
        try:
            if "/aweme/v1/web/user/profile/other/" in response.url:
                j = response.json()
                if j:
                    user_data.update(j)
            elif "/aweme/v1/web/aweme/post/" in response.url:
                j = response.json()
                if j:
                    posts_data.update(j)
        except Exception:
            pass

    page.on("response", _on_response)
    try:
        page.goto(url, wait_until="load", timeout=PAGE_LOAD_TIMEOUT)
        for _ in range(15):
            if user_data and posts_data:
                break
            page.wait_for_timeout(1000)
    finally:
        page.remove_listener("response", _on_response)

    if not user_data:
        raise RuntimeError(f"Failed to fetch user profile for sec_uid: {sec_uid}")
    if not posts_data:
        raise RuntimeError(f"Failed to fetch posts for sec_uid: {sec_uid}")

    return user_data, posts_data
