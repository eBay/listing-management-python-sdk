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
    from .availability_distribution import AvailabilityDistribution

@dataclass
class ShipToLocationAvailability(AdditionalDataHolder, Parsable):
    """
    This type is used to specify the total 'ship-to-home' quantity of the inventory item that will be available for purchase through one or more published offers.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to set the available quantity of the inventory item at one or more warehouse locations.<br><br>This container will be returned if available quantity is set for one or more inventory locations.
    availability_distributions: Optional[list[AvailabilityDistribution]] = None
    # This container is used to set the total 'ship-to-home' quantity of the inventory item that will be available for purchase through one or more published offers.<br><br>This field represents the total quantity of the item that is available for sale across all marketplaces. To update the available quantity allocated to a specific marketplace, use the <a href="/develop/api/sell/inventory_api#sell-inventory_api-inventory_item-bulkupdatepricequantity.offerpricequantity.availablequantity"><b>availableQuantity</b></a> field in the <b>offer</b> container associated with that marketplace.<br><br><span class="tablenote"> <strong>Note:</strong> To ensure that the available quantity allocated to a specific marketplace doesn't exceed the total available stock, the quantity specified on a listing will be the minimum value between this field and the <a href="/develop/api/sell/inventory_api#sell-inventory_api-inventory_item-bulkupdatepricequantity.offerpricequantity.availablequantity"><b>availableQuantity</b></a> field.</span><br>If an existing inventory item is being updated, and the 'ship-to-home' quantity already exists for the inventory item record, this field should be included again, even if the value is not changing, or the available quantity data will be lost.<br><br><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> This field is not immediately required, but 'ship-to-home' quantity must be set before an offer of the inventory item can be published.</p></div>
    quantity: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShipToLocationAvailability:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShipToLocationAvailability
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShipToLocationAvailability()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .availability_distribution import AvailabilityDistribution

        from .availability_distribution import AvailabilityDistribution

        fields: dict[str, Callable[[Any], None]] = {
            "availabilityDistributions": lambda n : setattr(self, 'availability_distributions', n.get_collection_of_object_values(AvailabilityDistribution)),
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
        writer.write_collection_of_object_values("availabilityDistributions", self.availability_distributions)
        writer.write_int_value("quantity", self.quantity)
        writer.write_additional_data_value(self.additional_data)
    

