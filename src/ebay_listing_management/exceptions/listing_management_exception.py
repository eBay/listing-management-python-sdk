"""Base exception for Listing Management SDK errors.

Mirrors com.ebay.listingmanagement.exceptions.ListingManagementException.
"""

from __future__ import annotations


class ListingManagementException(Exception):
    """Base exception for all Listing Management SDK errors."""

    def __init__(self, message: str, cause: Exception | None = None) -> None:
        super().__init__(message)
        self.cause = cause
