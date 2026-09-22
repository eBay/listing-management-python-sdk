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
    from .pickup_at_location_availability import PickupAtLocationAvailability
    from .ship_to_location_availability_with_all import ShipToLocationAvailabilityWithAll

@dataclass
class AvailabilityWithAll(AdditionalDataHolder, Parsable):
    """
    This type is used to specify the quantity of the inventory items that are available for purchase if the items will be shipped to the buyer, and the quantity of the inventory items that are available for In-Store Pickup at one or more of the merchant's physical stores.<br><br>In-Store Pickup is only available to large merchants selling on the US, UK, Germany, and Australia sites.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container consists of an array of one or more of the merchant's physical stores where the inventory item is available for in-store pickup.<br><br>The store ID, the quantity available, and the fulfillment time (how soon the item will be ready for pickup after the order occurs) are all returned in this container.
    pickup_at_location_availability: Optional[list[PickupAtLocationAvailability]] = None
    # This container specifies the quantity of the inventory items that are available for a standard purchase, where the item is shipped to the buyer.
    ship_to_location_availability: Optional[ShipToLocationAvailabilityWithAll] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AvailabilityWithAll:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AvailabilityWithAll
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AvailabilityWithAll()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .pickup_at_location_availability import PickupAtLocationAvailability
        from .ship_to_location_availability_with_all import ShipToLocationAvailabilityWithAll

        from .pickup_at_location_availability import PickupAtLocationAvailability
        from .ship_to_location_availability_with_all import ShipToLocationAvailabilityWithAll

        fields: dict[str, Callable[[Any], None]] = {
            "pickupAtLocationAvailability": lambda n : setattr(self, 'pickup_at_location_availability', n.get_collection_of_object_values(PickupAtLocationAvailability)),
            "shipToLocationAvailability": lambda n : setattr(self, 'ship_to_location_availability', n.get_object_value(ShipToLocationAvailabilityWithAll)),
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
        writer.write_collection_of_object_values("pickupAtLocationAvailability", self.pickup_at_location_availability)
        writer.write_object_value("shipToLocationAvailability", self.ship_to_location_availability)
        writer.write_additional_data_value(self.additional_data)
    

