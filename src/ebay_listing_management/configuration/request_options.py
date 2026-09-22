"""Per-call request options for custom headers.

Mirrors com.ebay.listingmanagement.configuration.RequestOptions.
Headers set here override defaults from ListingManagementConfiguration.
"""

from __future__ import annotations


class RequestOptions:
    """Per-call header bag."""

    def __init__(self) -> None:
        self._headers: dict[str, str] = {}

    def get_headers(self) -> dict[str, str]:
        return self._headers

    def add_header(self, name: str, value: str) -> None:
        self._headers[name] = value

    def remove_header(self, name: str) -> None:
        self._headers.pop(name, None)

    def clear_headers(self) -> None:
        self._headers.clear()
