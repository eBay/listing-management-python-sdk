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
    from .error_detail_v3 import ErrorDetailV3
    from .inventory_item_with_sku_locale_group_keys import InventoryItemWithSkuLocaleGroupKeys

@dataclass
class GetInventoryItemResponse(AdditionalDataHolder, Parsable):
    """
    This type is used by the response of the <strong>bulkGetInventoryItem</strong> method to give the status of each inventory item record that the user tried to retrieve.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container will be returned if there were one or more errors associated with retrieving the inventory item record.
    errors: Optional[list[ErrorDetailV3]] = None
    # This container consists of detailed information on the inventory item specified in the <strong>sku</strong> field.
    inventory_item: Optional[InventoryItemWithSkuLocaleGroupKeys] = None
    # The seller-defined Stock-Keeping Unit (SKU) of the inventory item. The seller should have a unique SKU value for every product that they sell.
    sku: Optional[str] = None
    # The HTTP status code returned in this field indicates the success or failure of retrieving the inventory item record for the inventory item specified in the <strong>sku</strong> field. See the <strong>HTTP status codes</strong> table to see which each status code indicates.
    status_code: Optional[int] = None
    # This container will be returned if there were one or more warnings associated with retrieving the inventory item record.
    warnings: Optional[list[ErrorDetailV3]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetInventoryItemResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetInventoryItemResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetInventoryItemResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3
        from .inventory_item_with_sku_locale_group_keys import InventoryItemWithSkuLocaleGroupKeys

        from .error_detail_v3 import ErrorDetailV3
        from .inventory_item_with_sku_locale_group_keys import InventoryItemWithSkuLocaleGroupKeys

        fields: dict[str, Callable[[Any], None]] = {
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(ErrorDetailV3)),
            "inventoryItem": lambda n : setattr(self, 'inventory_item', n.get_object_value(InventoryItemWithSkuLocaleGroupKeys)),
            "sku": lambda n : setattr(self, 'sku', n.get_str_value()),
            "statusCode": lambda n : setattr(self, 'status_code', n.get_int_value()),
            "warnings": lambda n : setattr(self, 'warnings', n.get_collection_of_object_values(ErrorDetailV3)),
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
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_object_value("inventoryItem", self.inventory_item)
        writer.write_str_value("sku", self.sku)
        writer.write_int_value("statusCode", self.status_code)
        writer.write_collection_of_object_values("warnings", self.warnings)
        writer.write_additional_data_value(self.additional_data)
    

