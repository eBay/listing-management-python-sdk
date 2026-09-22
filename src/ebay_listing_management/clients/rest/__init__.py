"""REST clients package."""

from __future__ import annotations

from .feed_client import FeedClient
from .inventory_client import InventoryClient
from .media_client import MediaClient
from .stores_client import StoresClient

__all__ = [
    "FeedClient",
    "InventoryClient",
    "MediaClient",
    "StoresClient",
]
