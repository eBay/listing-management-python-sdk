# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Main facade for the Listing Management SDK."""

from __future__ import annotations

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

T = TypeVar("T", FeedApiClient, InventoryApiClient, MediaApiClient, StoresApiClient)


class ListingManagementClient:
    def __init__(self, config: ListingManagementConfiguration | None = None) -> None:
        if config is None:
            config = ListingManagementConfiguration()
        self.configuration = config

        self._rest_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=True,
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
        dynamic = DynamicGraphQLClient(config)
        self._graphql_http_client: httpx.AsyncClient = httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            verify=True,
        )
        self.graphql: ListingGraphQLClient = ListingGraphQLClient(
            dynamic,
            config,
            http_client=self._graphql_http_client,
        )

    def _create_kiota_client(
        self,
        client_type: type[T],
        auth: BaseBearerTokenAuthenticationProvider,
        base_url: str,
    ) -> T:
        adapter = HttpxRequestAdapter(auth, base_url=base_url, http_client=self._rest_http_client)
        adapter.base_url = base_url
        client = client_type(adapter)
        client.path_parameters["base_url"] = base_url
        return client


    async def aclose(self) -> None:
        await self._rest_http_client.aclose()
        await self._graphql_http_client.aclose()

    async def close(self) -> None:
        await self.aclose()

