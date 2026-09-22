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
"""Typed Stores REST wrapper.

One method per operationId, delegating to the generated Kiota
`StoresApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.stores.stores_api_client import StoresApiClient
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.stores.models.add_store_category_request_type import (
        AddStoreCategoryRequestType,
    )
    from ...generated_kiota.stores.models.delete_store_category_request_type import (
        DeleteStoreCategoryRequestType,
    )
    from ...generated_kiota.stores.models.get_store_categories_response_type import (
        GetStoreCategoriesResponseType,
    )
    from ...generated_kiota.stores.models.get_store_response_type import (
        GetStoreResponseType,
    )
    from ...generated_kiota.stores.models.get_store_task_response_type import (
        GetStoreTaskResponseType,
    )
    from ...generated_kiota.stores.models.get_store_tasks_response_type import (
        GetStoreTasksResponseType,
    )
    from ...generated_kiota.stores.models.move_store_category_request_type import (
        MoveStoreCategoryRequestType,
    )
    from ...generated_kiota.stores.models.rename_store_category_request_type import (
        RenameStoreCategoryRequestType,
    )

class StoresClient(KiotaRestClient):
    def __init__(self, kiota: StoresApiClient, config: ListingManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_store_categories(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetStoreCategoriesResponseType"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.store.categories.get(request_configuration=config),
        )

    async def add_store_category(
        self,
        body: "AddStoreCategoryRequestType",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.store.categories.post(body, request_configuration=config),
        )
        return None

    async def rename_store_category(
        self,
        category_id: str,
        body: "RenameStoreCategoryRequestType",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.store.categories.by_category_id(category_id).put(body, request_configuration=config),
        )
        return None

    async def delete_store_category(
        self,
        category_id: str,
        body: "DeleteStoreCategoryRequestType",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.store.categories.by_category_id(category_id).delete(body, request_configuration=config),
        )
        return None

    async def get_store(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetStoreResponseType"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.store.get(request_configuration=config),
        )

    async def get_store_task(
        self,
        task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetStoreTaskResponseType"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.store.tasks.by_task_id(task_id).get(request_configuration=config),
        )

    async def get_store_tasks(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["GetStoreTasksResponseType"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.store.tasks.get(request_configuration=config),
        )

    async def move_store_category(
        self,
        body: "MoveStoreCategoryRequestType",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.store.categories.move_category.post(body, request_configuration=config),
        )
        return None

