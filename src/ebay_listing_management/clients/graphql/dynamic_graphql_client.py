"""Dynamic GraphQL client — escape hatch, no compile-time typing.

Mirrors com.ebay.listingmanagement.clients.graphql.DynamicGraphQLClient.
"""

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
        token = (
            access_token
            or TokenContext.get()
            or self._config.get_access_token()
        )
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

        async with httpx.AsyncClient() as client:
            response = await client.post(
                self._config.get_graphql_base_url(),
                json={"query": query, "variables": variables or {}},
                headers=headers,
            )

        if response.status_code < 200 or response.status_code >= 300:
            raise ListingManagementException(
                f"GraphQL HTTP {response.status_code}: {response.text}"
            )

        # HTTPX's JSON decoder only produces JSON values; narrow its untyped
        # boundary once, then validate the GraphQL envelope before using it.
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
