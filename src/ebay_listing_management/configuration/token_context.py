"""Ambient per-call token carrier using ContextVar.

Python equivalent of Java's ThreadLocal. Preserves value across async boundaries.
Mirrors com.ebay.listingmanagement.configuration.TokenContext.
"""

from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
from typing import Generator


class TokenContext:
    """Static access to a per-call token via ContextVar."""

    CURRENT: ContextVar[str | None] = ContextVar("listing_mgmt_access_token", default=None)

    @staticmethod
    @contextmanager
    def run_with(access_token: str | None) -> Generator[None, None, None]:
        """Context manager that sets CURRENT for the block, then restores it."""
        token = TokenContext.CURRENT.set(access_token)
        try:
            yield
        finally:
            TokenContext.CURRENT.reset(token)

    @staticmethod
    def get() -> str | None:
        return TokenContext.CURRENT.get()
