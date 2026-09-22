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

from __future__ import annotations
from collections.abc import Callable
from kiota_abstractions.api_client_builder import enable_backing_store_for_serialization_writer_factory, register_default_deserializer, register_default_serializer
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.serialization import ParseNodeFactoryRegistry, SerializationWriterFactoryRegistry
from kiota_serialization_form.form_parse_node_factory import FormParseNodeFactory
from kiota_serialization_form.form_serialization_writer_factory import FormSerializationWriterFactory
from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer_factory import JsonSerializationWriterFactory
from kiota_serialization_multipart.multipart_serialization_writer_factory import MultipartSerializationWriterFactory
from kiota_serialization_text.text_parse_node_factory import TextParseNodeFactory
from kiota_serialization_text.text_serialization_writer_factory import TextSerializationWriterFactory
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .bulk_create_offer.bulk_create_offer_request_builder import Bulk_create_offerRequestBuilder
    from .bulk_create_or_replace_inventory_item.bulk_create_or_replace_inventory_item_request_builder import Bulk_create_or_replace_inventory_itemRequestBuilder
    from .bulk_get_inventory_item.bulk_get_inventory_item_request_builder import Bulk_get_inventory_itemRequestBuilder
    from .bulk_migrate_listing.bulk_migrate_listing_request_builder import Bulk_migrate_listingRequestBuilder
    from .bulk_publish_offer.bulk_publish_offer_request_builder import Bulk_publish_offerRequestBuilder
    from .bulk_update_price_quantity.bulk_update_price_quantity_request_builder import Bulk_update_price_quantityRequestBuilder
    from .inventory_item.inventory_item_request_builder import Inventory_itemRequestBuilder
    from .inventory_item_group.inventory_item_group_request_builder import Inventory_item_groupRequestBuilder
    from .listing.listing_request_builder import ListingRequestBuilder
    from .location.location_request_builder import LocationRequestBuilder
    from .offer.offer_request_builder import OfferRequestBuilder

class InventoryApiClient(BaseRequestBuilder):
    """
    The main entry point of the SDK, exposes the configuration and the fluent API.
    """
    def __init__(self,request_adapter: RequestAdapter) -> None:
        """
        Instantiates a new InventoryApiClient and sets the default values.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        if request_adapter is None:
            raise TypeError("request_adapter cannot be null.")
        super().__init__(request_adapter, "{+baseurl}", None)
        register_default_serializer(JsonSerializationWriterFactory)
        register_default_serializer(TextSerializationWriterFactory)
        register_default_serializer(FormSerializationWriterFactory)
        register_default_serializer(MultipartSerializationWriterFactory)
        register_default_deserializer(JsonParseNodeFactory)
        register_default_deserializer(TextParseNodeFactory)
        register_default_deserializer(FormParseNodeFactory)
        if not self.request_adapter.base_url:
            self.request_adapter.base_url = "https://api.ebay.com{basePath}"
        self.path_parameters["base_url"] = self.request_adapter.base_url
    
    @property
    def bulk_create_offer(self) -> Bulk_create_offerRequestBuilder:
        """
        The bulk_create_offer property
        """
        from .bulk_create_offer.bulk_create_offer_request_builder import Bulk_create_offerRequestBuilder

        return Bulk_create_offerRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_create_or_replace_inventory_item(self) -> Bulk_create_or_replace_inventory_itemRequestBuilder:
        """
        The bulk_create_or_replace_inventory_item property
        """
        from .bulk_create_or_replace_inventory_item.bulk_create_or_replace_inventory_item_request_builder import Bulk_create_or_replace_inventory_itemRequestBuilder

        return Bulk_create_or_replace_inventory_itemRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_get_inventory_item(self) -> Bulk_get_inventory_itemRequestBuilder:
        """
        The bulk_get_inventory_item property
        """
        from .bulk_get_inventory_item.bulk_get_inventory_item_request_builder import Bulk_get_inventory_itemRequestBuilder

        return Bulk_get_inventory_itemRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_migrate_listing(self) -> Bulk_migrate_listingRequestBuilder:
        """
        The bulk_migrate_listing property
        """
        from .bulk_migrate_listing.bulk_migrate_listing_request_builder import Bulk_migrate_listingRequestBuilder

        return Bulk_migrate_listingRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_publish_offer(self) -> Bulk_publish_offerRequestBuilder:
        """
        The bulk_publish_offer property
        """
        from .bulk_publish_offer.bulk_publish_offer_request_builder import Bulk_publish_offerRequestBuilder

        return Bulk_publish_offerRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def bulk_update_price_quantity(self) -> Bulk_update_price_quantityRequestBuilder:
        """
        The bulk_update_price_quantity property
        """
        from .bulk_update_price_quantity.bulk_update_price_quantity_request_builder import Bulk_update_price_quantityRequestBuilder

        return Bulk_update_price_quantityRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def inventory_item(self) -> Inventory_itemRequestBuilder:
        """
        The inventory_item property
        """
        from .inventory_item.inventory_item_request_builder import Inventory_itemRequestBuilder

        return Inventory_itemRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def inventory_item_group(self) -> Inventory_item_groupRequestBuilder:
        """
        The inventory_item_group property
        """
        from .inventory_item_group.inventory_item_group_request_builder import Inventory_item_groupRequestBuilder

        return Inventory_item_groupRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def listing(self) -> ListingRequestBuilder:
        """
        The listing property
        """
        from .listing.listing_request_builder import ListingRequestBuilder

        return ListingRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def location(self) -> LocationRequestBuilder:
        """
        The location property
        """
        from .location.location_request_builder import LocationRequestBuilder

        return LocationRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def offer(self) -> OfferRequestBuilder:
        """
        The offer property
        """
        from .offer.offer_request_builder import OfferRequestBuilder

        return OfferRequestBuilder(self.request_adapter, self.path_parameters)
    

