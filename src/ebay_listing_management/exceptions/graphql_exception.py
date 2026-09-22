"""GraphQL exception.

Mirrors com.ebay.listingmanagement.exceptions.GraphQLException.
"""

from __future__ import annotations

from .listing_management_exception import ListingManagementException


class GraphQLException(ListingManagementException):
    """Thrown when a GraphQL request returns errors."""

    def __init__(self, errors: list[str]) -> None:
        super().__init__("GraphQL errors: " + ", ".join(errors))
        self.errors = errors
