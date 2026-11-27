from __future__ import annotations

from dataclasses import dataclass
import datetime as dt
from urllib.parse import urlparse


@dataclass
class FetchedItem:
    title: str
    link: str
    summary: str | None = None
    image_url: str | None = None
    published_at: dt.datetime | None = None


def is_http_url(url: str | None) -> bool:
    """http(s)のURLかどうか。javascript: などのスキームを持つリンクを弾くために使う。"""
    if not url:
        return False
    return urlparse(url.strip()).scheme.lower() in ("http", "https")
