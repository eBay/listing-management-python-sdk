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
"""Typed Inventory REST wrapper.

One method per operationId, delegating to the generated Kiota
`InventoryApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.inventory.inventory_api_client import InventoryApiClient
from ...generated_kiota.inventory.inventory_item.inventory_item_request_builder import (
    Inventory_itemRequestBuilder,
)
from ...generated_kiota.inventory.location.location_request_builder import (
    LocationRequestBuilder,
)
from ...generated_kiota.inventory.offer.offer_request_builder import OfferRequestBuilder
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.inventory.models.base_response import BaseResponse
    from ...generated_kiota.inventory.models.bulk_ebay_offer_details_with_keys import (
        BulkEbayOfferDetailsWithKeys,
    )
    from ...generated_kiota.inventory.models.bulk_get_inventory_item import (
        BulkGetInventoryItem,
    )
    from ...generated_kiota.inventory.models.bulk_get_inventory_item_response import (
        BulkGetInventoryItemResponse,
    )
    from ...generated_kiota.inventory.models.bulk_inventory_item import (
        BulkInventoryItem,
    )
    from ...generated_kiota.inventory.models.bulk_inventory_item_response import (
        BulkInventoryItemResponse,
    )
    from ...generated_kiota.inventory.models.bulk_migrate_listing import (
        BulkMigrateListing,
    )
    from ...generated_kiota.inventory.models.bulk_migrate_listing_response import (
        BulkMigrateListingResponse,
    )
    from ...generated_kiota.inventory.models.bulk_offer import BulkOffer
    from ...generated_kiota.inventory.models.bulk_offer_response import (
        BulkOfferResponse,
    )
    from ...generated_kiota.inventory.models.bulk_price_quantity import (
        BulkPriceQuantity,
    )
    from ...generated_kiota.inventory.models.bulk_price_quantity_response import (
        BulkPriceQuantityResponse,
    )
    from ...generated_kiota.inventory.models.bulk_publish_response import (
        BulkPublishResponse,
    )
    from ...generated_kiota.inventory.models.compatibility import Compatibility
    from ...generated_kiota.inventory.models.ebay_offer_details_with_all import (
        EbayOfferDetailsWithAll,
    )
    from ...generated_kiota.inventory.models.ebay_offer_details_with_id import (
        EbayOfferDetailsWithId,
    )
    from ...generated_kiota.inventory.models.ebay_offer_details_with_keys import (
        EbayOfferDetailsWithKeys,
    )
    from ...generated_kiota.inventory.models.fees_summary_response import (
        FeesSummaryResponse,
    )
    from ...generated_kiota.inventory.models.inventory_item import InventoryItem
    from ...generated_kiota.inventory.models.inventory_item_group import (
        InventoryItemGroup,
    )
    from ...generated_kiota.inventory.models.inventory_item_with_sku_locale_groupid import (
        InventoryItemWithSkuLocaleGroupid,
    )
    from ...generated_kiota.inventory.models.inventory_items import InventoryItems
    from ...generated_kiota.inventory.models.inventory_location import InventoryLocation
    from ...generated_kiota.inventory.models.inventory_location_full import (
        InventoryLocationFull,
    )
    from ...generated_kiota.inventory.models.inventory_location_response import (
        InventoryLocationResponse,
    )
    from ...generated_kiota.inventory.models.location_mapping import LocationMapping
    from ...generated_kiota.inventory.models.location_response import LocationResponse
    from ...generated_kiota.inventory.models.offer_keys_with_id import OfferKeysWithId
    from ...generated_kiota.inventory.models.offer_response import OfferResponse
    from ...generated_kiota.inventory.models.offers import Offers
    from ...generated_kiota.inventory.models.publish_by_inventory_item_group_request import (
        PublishByInventoryItemGroupRequest,
    )
    from ...generated_kiota.inventory.models.publish_response import PublishResponse
    from ...generated_kiota.inventory.models.withdraw_by_inventory_item_group_request import (
        WithdrawByInventoryItemGroupRequest,
    )
    from ...generated_kiota.inventory.models.withdraw_response import WithdrawResponse

class InventoryClient(KiotaRestClient):
    def __init__(self, kiota: InventoryApiClient, config: ListingManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def bulk_create_or_replace_inventory_item(
        self,
        body: "BulkInventoryItem",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkInventoryItemResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_create_or_replace_inventory_item.post(body, request_configuration=config),
        )

    async def bulk_get_inventory_item(
        self,
        body: "BulkGetInventoryItem",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkGetInventoryItemResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_get_inventory_item.post(body, request_configuration=config),
        )

    async def bulk_update_price_quantity(
        self,
        body: "BulkPriceQuantity",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkPriceQuantityResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_update_price_quantity.post(body, request_configuration=config),
        )

    async def get_inventory_item(
        self,
        sku: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["InventoryItemWithSkuLocaleGroupid"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.inventory_item.by_sku(sku).get(request_configuration=config),
        )

    async def create_or_replace_inventory_item(
        self,
        sku: str,
        body: "InventoryItem",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BaseResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.inventory_item.by_sku(sku).put(body, request_configuration=config),
        )

    async def delete_inventory_item(
        self,
        sku: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.inventory_item.by_sku(sku).delete(request_configuration=config),
        )
        return None

    async def get_inventory_items(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["InventoryItems"]:
        query_parameters = Inventory_itemRequestBuilder.Inventory_itemRequestBuilderGetQueryParameters(limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.inventory_item.get(request_configuration=config),
        )

    async def get_product_compatibility(
        self,
        sku: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Compatibility"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.inventory_item.by_sku(sku).product_compatibility.get(request_configuration=config),
        )

    async def create_or_replace_product_compatibility(
        self,
        sku: str,
        body: "Compatibility",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BaseResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.inventory_item.by_sku(sku).product_compatibility.put(body, request_configuration=config),
        )

    async def delete_product_compatibility(
        self,
        sku: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.inventory_item.by_sku(sku).product_compatibility.delete(request_configuration=config),
        )
        return None

    async def get_inventory_item_group(
        self,
        inventory_item_group_key: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["InventoryItemGroup"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.inventory_item_group.by_inventory_item_group_key(inventory_item_group_key).get(request_configuration=config),
        )

    async def create_or_replace_inventory_item_group(
        self,
        inventory_item_group_key: str,
        body: "InventoryItemGroup",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BaseResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.inventory_item_group.by_inventory_item_group_key(inventory_item_group_key).put(body, request_configuration=config),
        )

    async def delete_inventory_item_group(
        self,
        inventory_item_group_key: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.inventory_item_group.by_inventory_item_group_key(inventory_item_group_key).delete(request_configuration=config),
        )
        return None

    async def bulk_migrate_listing(
        self,
        body: "BulkMigrateListing",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkMigrateListingResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_migrate_listing.post(body, request_configuration=config),
        )

    async def get_sku_location_mapping(
        self,
        listing_id: str,
        sku: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["LocationMapping"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.listing.by_listing_id(listing_id).sku.by_sku(sku).locations.get(request_configuration=config),
        )

    async def create_or_replace_sku_location_mapping(
        self,
        listing_id: str,
        sku: str,
        body: "LocationMapping",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.listing.by_listing_id(listing_id).sku.by_sku(sku).locations.put(body, request_configuration=config),
        )
        return None

    async def delete_sku_location_mapping(
        self,
        listing_id: str,
        sku: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.listing.by_listing_id(listing_id).sku.by_sku(sku).locations.delete(request_configuration=config),
        )
        return None

    async def bulk_create_offer(
        self,
        body: "BulkEbayOfferDetailsWithKeys",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkOfferResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_create_offer.post(body, request_configuration=config),
        )

    async def bulk_publish_offer(
        self,
        body: "BulkOffer",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["BulkPublishResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.bulk_publish_offer.post(body, request_configuration=config),
        )

    async def get_offers(
        self,
        *,
        format: Optional[str] = None,
        limit: Optional[str] = None,
        marketplace_id: Optional[str] = None,
        offset: Optional[str] = None,
        sku: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Offers"]:
        query_parameters = OfferRequestBuilder.OfferRequestBuilderGetQueryParameters(format=format, limit=limit, marketplace_id=marketplace_id, offset=offset, sku=sku)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.offer.get(request_configuration=config),
        )

    async def create_offer(
        self,
        body: "EbayOfferDetailsWithKeys",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["OfferResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.offer.post(body, request_configuration=config),
        )

    async def get_offer(
        self,
        offer_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["EbayOfferDetailsWithAll"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.offer.by_offer_id(offer_id).get(request_configuration=config),
        )

    async def update_offer(
        self,
        offer_id: str,
        body: "EbayOfferDetailsWithId",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["OfferResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.offer.by_offer_id(offer_id).put(body, request_configuration=config),
        )

    async def delete_offer(
        self,
        offer_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.offer.by_offer_id(offer_id).delete(request_configuration=config),
        )
        return None

    async def get_listing_fees(
        self,
        body: "OfferKeysWithId",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["FeesSummaryResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.offer.get_listing_fees.post(body, request_configuration=config),
        )

    async def publish_offer(
        self,
        offer_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PublishResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.offer.by_offer_id(offer_id).publish.post(request_configuration=config),
        )

    async def publish_offer_by_inventory_item_group(
        self,
        body: "PublishByInventoryItemGroupRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PublishResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.offer.publish_by_inventory_item_group.post(body, request_configuration=config),
        )

    async def withdraw_offer(
        self,
        offer_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["WithdrawResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.offer.by_offer_id(offer_id).withdraw.post(request_configuration=config),
        )

    async def withdraw_offer_by_inventory_item_group(
        self,
        body: "WithdrawByInventoryItemGroupRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.offer.withdraw_by_inventory_item_group.post(body, request_configuration=config),
        )
        return None

    async def get_inventory_location(
        self,
        merchant_location_key: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["InventoryLocationResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.location.by_merchant_location_key(merchant_location_key).get(request_configuration=config),
        )

    async def create_inventory_location(
        self,
        merchant_location_key: str,
        body: "InventoryLocationFull",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.location.by_merchant_location_key(merchant_location_key).post(body, request_configuration=config),
        )
        return None

    async def delete_inventory_location(
        self,
        merchant_location_key: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.location.by_merchant_location_key(merchant_location_key).delete(request_configuration=config),
        )
        return None

    async def disable_inventory_location(
        self,
        merchant_location_key: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.location.by_merchant_location_key(merchant_location_key).disable.post(request_configuration=config),
        )
        return None

    async def enable_inventory_location(
        self,
        merchant_location_key: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.location.by_merchant_location_key(merchant_location_key).enable.post(request_configuration=config),
        )
        return None

    async def get_inventory_locations(
        self,
        *,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["LocationResponse"]:
        query_parameters = LocationRequestBuilder.LocationRequestBuilderGetQueryParameters(limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.location.get(request_configuration=config),
        )

    async def update_inventory_location(
        self,
        merchant_location_key: str,
        body: "InventoryLocation",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.location.by_merchant_location_key(merchant_location_key).update_location_details.post(body, request_configuration=config),
        )
        return None

