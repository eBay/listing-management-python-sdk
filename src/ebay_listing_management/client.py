"""Main facade for the Listing Management SDK.

Mirrors com.ebay.listingmanagement.ListingManagementClient.
Provides unified access to Feed, Inventory, Media, Stores REST APIs and GraphQL.
"""

from __future__ import annotations

import os
from typing import TypeVar

import httpx
from kiota_abstractions.authentication.base_bearer_token_authentication_provider import (
    BaseBearerTokenAuthenticationProvider,
)
from kiota_http.httpx_request_adapter import HttpxRequestAdapter

from .clients.graphql.dynamic_graphql_client import DynamicGraphQLClient
from .clients.graphql.listing_graphql_client import ListingGraphQLClient
from .clients.rest.feed_client import FeedClient
from .clients.rest.inventory_client import InventoryClient
from .clients.rest.media_client import MediaClient
from .clients.rest.stores_client import StoresClient
from .configuration.kiota_auth_provider import KiotaAuthProvider
from .configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from .generated_kiota.feed.feed_api_client import FeedApiClient
from .generated_kiota.inventory.inventory_api_client import InventoryApiClient
from .generated_kiota.media.media_api_client import MediaApiClient
from .generated_kiota.stores.stores_api_client import StoresApiClient

# TypeVar for Kiota API client classes that accept a RequestAdapter
T = TypeVar("T", FeedApiClient, InventoryApiClient, MediaApiClient, StoresApiClient)


class ListingManagementClient:
    """Facade exposing feed, inventory, media, stores REST APIs and graphQL client.

    Mirrors com.ebay.listingmanagement.ListingManagementClient.
    
    Timeouts (matching Java implementation):
    - Connect timeout: 10 seconds
    - Read/Write timeout: 30 seconds

    Example:
        config = ListingManagementConfiguration()
        config.set_access_token("your-token")
        sdk = ListingManagementClient(config)
        items = await sdk.inventory.get_inventory_items(limit="10")
        await sdk.close()
    """

    def __init__(self, config: ListingManagementConfiguration | None = None) -> None:
        if config is None:
            config = ListingManagementConfiguration()
        self.configuration = config

        # Create shared HTTP client for REST APIs with timeout configuration.
        # Matches Java: connectTimeout(10, TimeUnit.SECONDS), readTimeout(30s), writeTimeout(30s)
        verify_tls = os.getenv("EBAY_QA_TLS_VERIFY", "true").lower() != "false"
        self._rest_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=verify_tls,
        )

        auth = BaseBearerTokenAuthenticationProvider(KiotaAuthProvider(config))
        self.feed = FeedClient(
            self._create_kiota_client(FeedApiClient, auth, config.get_feed_base_url()), config
        )
        self.inventory = InventoryClient(
            self._create_kiota_client(InventoryApiClient, auth, config.get_inventory_base_url()), config
        )
        self.media = MediaClient(
            self._create_kiota_client(MediaApiClient, auth, config.get_media_base_url()), config
        )
        self.stores = StoresClient(
            self._create_kiota_client(StoresApiClient, auth, config.get_stores_base_url()), config
        )

        # Create separate HTTP client for GraphQL (matches Java apolloHttpClient).
        # Will be passed to GraphQL client for lifecycle management.
        self._graphql_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=verify_tls,
        )

        dynamic = DynamicGraphQLClient(config)
        self.graphql: ListingGraphQLClient = ListingGraphQLClient(dynamic, config)

    def _create_kiota_client(
        self,
        client_type: type[T],
        auth: BaseBearerTokenAuthenticationProvider,
        base_url: str,
    ) -> T:
        """Create a Kiota API client with proper authentication and base URL.
        
        Uses the shared HTTP client to pool connections across REST endpoints.
        
        Args:
            client_type: The Kiota API client class (FeedApiClient, etc.)
            auth: Bearer token authentication provider
            base_url: Base URL for the API endpoint
            
        Returns:
            Instantiated and configured API client
        """
        adapter = HttpxRequestAdapter(auth, base_url=base_url, http_client=self._rest_http_client)
        adapter.base_url = base_url
        client = client_type(adapter)
        client.path_parameters["base_url"] = base_url
        return client
