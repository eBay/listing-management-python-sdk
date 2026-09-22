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
"""SDK configuration for Listing Management."""

from __future__ import annotations

from collections.abc import Iterable
from urllib.parse import urlparse

from .request_options import RequestOptions


class ListingManagementConfiguration:
    def __init__(
        self,
        feed_base_url: str | None = None,
        inventory_base_url: str | None = None,
        media_base_url: str | None = None,
        stores_base_url: str | None = None,
        graphql_base_url: str | None = None,
        allowed_hosts: Iterable[str] | None = None,
    ) -> None:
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
            "api.sandbox.ebay.com",
            "apim.ebay.com",
            "apim.sandbox.ebay.com",
            "apiz.ebay.com",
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
        try:
            parsed = urlparse(url)
            if not parsed.hostname or parsed.hostname not in self.get_allowed_hosts():
                raise ValueError(f"URL host not in allowed list: {url}")
        except ValueError:
            raise
        except Exception as error:
            raise ValueError(f"Invalid URL: {url}") from error
        return url

