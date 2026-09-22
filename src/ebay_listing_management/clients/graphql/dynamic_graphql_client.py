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
"""Dynamic GraphQL client — escape hatch, no compile-time typing."""

from __future__ import annotations

from typing import cast

import httpx

from ...configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...configuration.token_context import TokenContext
from ...exceptions.graphql_exception import GraphQLException
from ...exceptions.listing_management_exception import ListingManagementException
from .json_types import JSONValue


class DynamicGraphQLClient:
    def __init__(self, config: ListingManagementConfiguration) -> None:
        self._config = config

    async def execute(
        self,
        query: str,
        variables: dict[str, JSONValue] | None = None,
        access_token: str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JSONValue:
        token = access_token or TokenContext.get() or self._config.get_access_token()
        if not token:
            raise ListingManagementException(
                "No access token. Pass access_token or set "
                "ListingManagementConfiguration.access_token."
            )

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            **self._config.get_default_request_options().get_headers(),
        }
        if request_options is not None:
            headers.update(request_options.get_headers())

        async with httpx.AsyncClient(
            timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0)
        ) as client:
            response = await client.post(
                self._config.get_graphql_base_url(),
                json={"query": query, "variables": variables or {}},
                headers=headers,
            )

        if response.status_code < 200 or response.status_code >= 300:
            raise ListingManagementException(
                f"GraphQL HTTP {response.status_code}: {response.text}"
            )

        payload = cast(JSONValue, response.json())
        if not isinstance(payload, dict):
            raise GraphQLException(["Expected a GraphQL response object"])
        errors = payload.get("errors")
        if errors:
            if not isinstance(errors, list):
                raise GraphQLException(["Expected a GraphQL errors array"])
            messages: list[str] = []
            for error in errors:
                if not isinstance(error, dict) or not isinstance(error.get("message"), str):
                    raise GraphQLException(["Expected a GraphQL error message"])
                message = error["message"]
                if isinstance(message, str):
                    messages.append(message)
            raise GraphQLException(messages)
        return payload.get("data")
