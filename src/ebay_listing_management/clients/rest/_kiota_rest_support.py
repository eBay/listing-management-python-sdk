"""Shared helpers for the typed REST wrappers.

These wrappers call the generated Kiota clients directly (the request adapter
performs the HTTP and injects the bearer token via ``KiotaAuthProvider``). This
module only provides the small pieces the Java SDK's REST clients also share:
``mergedHeaders`` header composition, per-call ``TokenContext`` scoping, and
translation of Kiota ``APIError`` into ``ListingManagementException``.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import TypeVar, Union, overload

from kiota_abstractions.api_error import APIError
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.headers_collection import HeadersCollection

from ...configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...configuration.token_context import TokenContext
from ...exceptions.listing_management_exception import ListingManagementException

T = TypeVar("T")
Q = TypeVar("Q")


class KiotaRestClient:
    """Base for typed REST wrappers over the generated Kiota clients."""

    def __init__(self, config: ListingManagementConfiguration) -> None:
        self._config = config

    def _merged_headers(
        self,
        request_options: RequestOptions | None,
        extra_headers: dict[str, str] | None = None,
    ) -> dict[str, str]:
        # Config defaults first, then per-call overrides (per-call wins).
        # Mirrors the Java REST clients' ``mergedHeaders`` helper.
        headers = dict(self._config.get_default_request_options().get_headers())
        if request_options is not None:
            headers.update(request_options.get_headers())
        if extra_headers is not None:
            headers.update(extra_headers)
        return headers

    @overload
    def _request_configuration(
        self,
        request_options: RequestOptions | None = None,
        query_parameters: None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> RequestConfiguration[QueryParameters]: ...

    @overload
    def _request_configuration(
        self,
        request_options: RequestOptions | None,
        query_parameters: Q,
        extra_headers: dict[str, str] | None = None,
    ) -> RequestConfiguration[Q]: ...

    def _request_configuration(
        self,
        request_options: RequestOptions | None = None,
        query_parameters: Q | None = None,
        extra_headers: dict[str, str] | None = None,
    ) -> Union[RequestConfiguration[Q], RequestConfiguration[QueryParameters]]:
        """Preserve the generated query-parameter type when composing headers."""
        headers = HeadersCollection()
        for name, value in self._merged_headers(request_options, extra_headers).items():
            headers.try_add(name, value)
        if query_parameters is not None:
            return RequestConfiguration[Q](headers=headers, query_parameters=query_parameters)
        return RequestConfiguration[QueryParameters](headers=headers)

    async def _run(
        self,
        access_token: str | None,
        op: Callable[[], Awaitable[T]],
    ) -> T:
        # Scope the per-call token (read back by KiotaAuthProvider) and translate
        # Kiota transport errors into the SDK's exception type.
        try:
            if access_token is None:
                return await op()
            with TokenContext.run_with(access_token):
                return await op()
        except APIError as exc:
            raise ListingManagementException(str(exc), exc) from exc
