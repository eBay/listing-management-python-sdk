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
    from .time_duration import TimeDuration

@dataclass
class AvailabilityDistribution(AdditionalDataHolder, Parsable):
    """
    This type is used to set the available quantity of the inventory item at one or more warehouse locations.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to indicate the expected fulfillment time if the inventory item is shipped from the warehouse location identified in the corresponding <strong>merchantLocationKey</strong> field. The fulfillment time is the estimated number of business days after purchase that the buyer can expect the item to be delivered.<br><br>This field is optional, and is used by eBay to provide the estimated delivery date to buyers. This field is returned by <a href="/develop/api/sell/inventory_api#sell-inventory_api-inventory_item-getinventoryitem">getInventoryItem</a> and <a href="/develop/api/sell/inventory_api#sell-inventory_api-inventory_item-getinventoryitems">getInventoryItems</a> if set for the inventory item.
    fulfillment_time: Optional[TimeDuration] = None
    # The unique identifier of an inventory location where quantity is available for the inventory item. This field is conditionally required to identify the inventory location that has quantity of the inventory item.<br><br>Use the <a href="/develop/api/sell/inventory_api#sell-inventory_api-location-getinventorylocations" target="_blank">getInventoryLocations</a> method to retrieve merchant location keys.
    merchant_location_key: Optional[str] = None
    # The integer value passed into this field indicates the quantity of the inventory item that is available at this inventory location. This field is conditionally required.
    quantity: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AvailabilityDistribution:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AvailabilityDistribution
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AvailabilityDistribution()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .time_duration import TimeDuration

        from .time_duration import TimeDuration

        fields: dict[str, Callable[[Any], None]] = {
            "fulfillmentTime": lambda n : setattr(self, 'fulfillment_time', n.get_object_value(TimeDuration)),
            "merchantLocationKey": lambda n : setattr(self, 'merchant_location_key', n.get_str_value()),
            "quantity": lambda n : setattr(self, 'quantity', n.get_int_value()),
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
        writer.write_object_value("fulfillmentTime", self.fulfillment_time)
        writer.write_str_value("merchantLocationKey", self.merchant_location_key)
        writer.write_int_value("quantity", self.quantity)
        writer.write_additional_data_value(self.additional_data)
    

