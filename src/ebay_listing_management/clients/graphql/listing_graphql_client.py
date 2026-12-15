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
"""Typed GraphQL client wrapping ariadne-codegen output."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Optional, TypeVar, Union

import httpx

from ...configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...configuration.token_context import TokenContext, resolve_access_token
from ...exceptions.graphql_exception import GraphQLException
from ...generated.graphql_client import (
    BulkUpdateInventory,
    BulkUpdateInventoryInput,
    CreateListing,
    CreateListingInput,
    CreateSecondChanceListing,
    CreateSecondChanceListingInput,
    EndListing,
    EndListingInput,
    ListingGraphQLGeneratedClient,
    ListingPreviewsCreationTaskById,
    ListingPreviewsCreationTaskByIdInput,
    RelistListing,
    RelistListingInput,
    SellerActiveListingSearchInput,
    SellerEndedListingSearchInput,
    SellerListings,
    SellerListingSearch,
    SellerListingsInput,
    SellerScheduledListingSearchInput,
    StartListingPreviewsCreation,
    StartListingPreviewsCreationInput,
    UpdateListing,
    UpdateListingInput,
    UserSavedSearches,
    UserSavedSearchesInput,
    VideosByIds,
    VideosByIdsInput,
)
from ...generated.graphql_client.base_model import UNSET, UnsetType
from ...generated.graphql_client.exceptions import (
    GraphQLClientGraphQLMultiError,
    GraphQLClientHttpError,
)
from .dynamic_graphql_client import DynamicGraphQLClient
from .json_types import JSONValue

T = TypeVar("T")


class ListingGraphQLClient:
    def __init__(
        self,
        dynamic: DynamicGraphQLClient,
        config: ListingManagementConfiguration,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self._dynamic = dynamic
        self._config = config
        self._owns_http_client = http_client is None
        self._url = config.get_graphql_base_url()
        self._client = ListingGraphQLGeneratedClient(
            url=self._url,
            http_client=http_client  # type: ignore[arg-type]
            or httpx.AsyncClient(
                timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
                verify=True,
            ),
        )

    async def _run(
        self,
        call: Callable[[dict[str, str]], Awaitable[T]],
        *,
        access_token: Optional[str],
        request_options: Optional[RequestOptions],
    ) -> T:
        token = resolve_access_token(access_token, self._config.get_access_token())
        if not self._config.is_trusted_url(self._url):
            raise ValueError(
                "graphql_base_url is not trusted: it must use https, or http on a loopback host, "
                f"and its host must be in allowed_hosts: {self._url}"
            )
        headers = httpx.Headers(self._config.get_default_request_options().get_headers())
        if request_options is not None:
            headers.update(request_options.get_headers())
        headers["Authorization"] = f"Bearer {token}"
        try:
            if access_token is not None:
                with TokenContext.run_with(access_token):
                    return await call(dict(headers))
            return await call(dict(headers))
        except GraphQLClientGraphQLMultiError as exc:
            raise GraphQLException([str(err) for err in exc.errors]) from exc
        except GraphQLClientHttpError as exc:
            raise GraphQLException([f"GraphQL HTTP {exc.status_code}"]) from exc

    async def bulk_update_inventory(
        self,
        input: BulkUpdateInventoryInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> BulkUpdateInventory:
        return await self._run(
            lambda headers: self._client.bulk_update_inventory(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def create_listing(
        self,
        input: CreateListingInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateListing:
        return await self._run(
            lambda headers: self._client.create_listing(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def create_second_chance_listing(
        self,
        input: CreateSecondChanceListingInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateSecondChanceListing:
        return await self._run(
            lambda headers: self._client.create_second_chance_listing(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def end_listing(
        self,
        input: EndListingInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> EndListing:
        return await self._run(
            lambda headers: self._client.end_listing(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def listing_previews_creation_task_by_id(
        self,
        input: ListingPreviewsCreationTaskByIdInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ListingPreviewsCreationTaskById:
        return await self._run(
            lambda headers: self._client.listing_previews_creation_task_by_id(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def relist_listing(
        self,
        input: RelistListingInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> RelistListing:
        return await self._run(
            lambda headers: self._client.relist_listing(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def seller_listings(
        self,
        input: SellerListingsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SellerListings:
        return await self._run(
            lambda headers: self._client.seller_listings(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def seller_listing_search(
        self,
        active_listings_search_input: Union[Optional[SellerActiveListingSearchInput], UnsetType] = UNSET,
        ended_listings_search_input: Union[Optional[SellerEndedListingSearchInput], UnsetType] = UNSET,
        scheduled_listings_search_input: Union[Optional[SellerScheduledListingSearchInput], UnsetType] = UNSET,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SellerListingSearch:
        return await self._run(
            lambda headers: self._client.seller_listing_search(
                active_listings_search_input=active_listings_search_input,
                ended_listings_search_input=ended_listings_search_input,
                scheduled_listings_search_input=scheduled_listings_search_input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def start_listing_previews_creation(
        self,
        input: StartListingPreviewsCreationInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> StartListingPreviewsCreation:
        return await self._run(
            lambda headers: self._client.start_listing_previews_creation(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def update_listing(
        self,
        input: UpdateListingInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateListing:
        return await self._run(
            lambda headers: self._client.update_listing(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def user_saved_searches(
        self,
        input: Union[Optional[UserSavedSearchesInput], UnsetType] = UNSET,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> UserSavedSearches:
        return await self._run(
            lambda headers: self._client.user_saved_searches(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def videos_by_ids(
        self,
        input: Union[Optional[VideosByIdsInput], UnsetType] = UNSET,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> VideosByIds:
        return await self._run(
            lambda headers: self._client.videos_by_ids(
                input=input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def execute_raw_unsafe(
        self,
        query: str,
        variables: dict[str, JSONValue] | None = None,
        access_token: str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JSONValue:
        """Execute an arbitrary GraphQL query or mutation (escape hatch).

        WARNING — GraphQL injection risk. Never interpolate user-supplied input
        directly into the query string. Always pass dynamic values via
        variables so the server handles escaping. This method is
        intentionally unsafe and untyped; prefer the generated operations when
        they cover the query.
        """
        return await self._dynamic.execute(query, variables, access_token, request_options)

    async def aclose(self) -> None:
        if self._owns_http_client:
            await self._client.http_client.aclose()

