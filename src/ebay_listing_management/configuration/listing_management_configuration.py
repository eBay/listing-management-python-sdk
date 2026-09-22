"""SDK configuration.

Mirrors com.ebay.listingmanagement.configuration.ListingManagementConfiguration.
"""

from __future__ import annotations

from collections.abc import Iterable
from urllib.parse import urlparse

from .request_options import RequestOptions


class ListingManagementConfiguration:
    """SDK configuration: access token, base URLs, default headers."""

    def __init__(
        self,
        feed_base_url: str | None = None,
        inventory_base_url: str | None = None,
        media_base_url: str | None = None,
        stores_base_url: str | None = None,
        graphql_base_url: str | None = None,
        allowed_hosts: Iterable[str] | None = None,
    ) -> None:
        """Initialize SDK configuration.
        
        Args:
            feed_base_url: Base URL for Feed API (default: https://api.ebay.com/sell/feed/v1)
            inventory_base_url: Base URL for Inventory API (default: https://api.ebay.com/sell/inventory/v1)
            media_base_url: Base URL for Media API (default: https://apim.ebay.com/commerce/media/v1_beta)
            stores_base_url: Base URL for Stores API (default: https://api.ebay.com/sell/stores/v1)
            graphql_base_url: Base URL for GraphQL API (default: https://api.ebay.com/graphql)
            
        Raises:
            ValueError: If any URL host is not in the allowed hosts list.
        """
        self.access_token: str | None = None
        self.default_request_options: RequestOptions = RequestOptions()
        self.allowed_hosts = set(allowed_hosts or ())

        self.feed_base_url = self._validate_host(feed_base_url or "https://api.ebay.com/sell/feed/v1")
        self.inventory_base_url = self._validate_host(inventory_base_url or "https://api.ebay.com/sell/inventory/v1")
        self.media_base_url = self._validate_host(media_base_url or "https://apim.ebay.com/commerce/media/v1_beta")
        self.stores_base_url = self._validate_host(stores_base_url or "https://api.ebay.com/sell/stores/v1")
        self.graphql_base_url = self._validate_host(graphql_base_url or "https://api.ebay.com/graphql")

    def set_access_token(self, token: str) -> None:
        self.access_token = token

    def get_access_token(self) -> str | None:
        return self.access_token

    def get_default_request_options(self) -> RequestOptions:
        return self.default_request_options

    def get_allowed_hosts(self) -> set[str]:
        return {
            "api.ebay.com",
            "apim.ebay.com",
            "apiz.ebay.com",
            "api.sandbox.ebay.com",
            "apim.sandbox.ebay.com",
            "apiz.sandbox.ebay.com",
            "graphqlapi.sandbox.ebay.com",
        } | self.allowed_hosts

    def get_feed_base_url(self) -> str:
        return self.feed_base_url

    def get_inventory_base_url(self) -> str:
        return self.inventory_base_url

    def get_media_base_url(self) -> str:
        return self.media_base_url

    def get_stores_base_url(self) -> str:
        return self.stores_base_url

    def get_graphql_base_url(self) -> str:
        return self.graphql_base_url

    def set_graphql_base_url(self, url: str) -> None:
        self.graphql_base_url = self._validate_host(url)

    def _validate_host(self, url: str) -> str:
        """Validate that the URL host is in the allowed list.
        
        Args:
            url: The URL to validate.
            
        Returns:
            The validated URL.
            
        Raises:
            ValueError: If URL host is not in allowed hosts or URL is invalid.
        """
        try:
            parsed = urlparse(url)
            if not parsed.hostname or parsed.hostname not in self.get_allowed_hosts():
                raise ValueError(f"URL host not in allowed list: {url}")
        except ValueError:
            raise
        except Exception as e:
            raise ValueError(f"Invalid URL: {url}") from e
        return url
