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
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .inventory_item_with_sku_locale_groupid import InventoryItemWithSkuLocaleGroupid

@dataclass
class InventoryItems(AdditionalDataHolder, Parsable):
    """
    This type is used by the base response payload of <strong>getInventoryItems</strong> call. 
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This is the URL to the current page of inventory items.
    href: Optional[str] = None
    # This container is an array of one or more inventory items, with detailed information on each inventory item.
    inventory_items: Optional[list[InventoryItemWithSkuLocaleGroupid]] = None
    # This integer value is the number of inventory items that will be displayed on each results page.
    limit: Optional[int] = None
    # This is the URL to the next page of inventory items. This field will only be returned if there are additional inventory items to view.
    next: Optional[str] = None
    # This is the URL to the previous page of inventory items. This field will only be returned if there are previous inventory items to view.
    prev: Optional[str] = None
    # This integer value indicates the total number of pages of results that are available. This number will depend on the total number of inventory items available for viewing, and on the <strong>limit</strong> value.
    size: Optional[int] = None
    # This integer value is the total number of inventory items that exist for the seller's account. Based on this number and on the <strong>limit</strong> value, the seller may have to toggle through multiple pages to view all inventory items.
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryItems:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryItems
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryItems()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .inventory_item_with_sku_locale_groupid import InventoryItemWithSkuLocaleGroupid

        from .inventory_item_with_sku_locale_groupid import InventoryItemWithSkuLocaleGroupid

        fields: dict[str, Callable[[Any], None]] = {
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
            "inventoryItems": lambda n : setattr(self, 'inventory_items', n.get_collection_of_object_values(InventoryItemWithSkuLocaleGroupid)),
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "next": lambda n : setattr(self, 'next', n.get_str_value()),
            "prev": lambda n : setattr(self, 'prev', n.get_str_value()),
            "size": lambda n : setattr(self, 'size', n.get_int_value()),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("href", self.href)
        writer.write_collection_of_object_values("inventoryItems", self.inventory_items)
        writer.write_int_value("limit", self.limit)
        writer.write_str_value("next", self.next)
        writer.write_str_value("prev", self.prev)
        writer.write_int_value("size", self.size)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

