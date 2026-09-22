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
    from .location_availability_details import LocationAvailabilityDetails

@dataclass
class LocationMapping(AdditionalDataHolder, Parsable):
    """
    This type provides an array of locations that are associated with a SKU within a listing.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This array represents a collection of fulfillment center locations mapped to a SKU.<br><br><span class="tablenote"><b>Note:</b> Only the first 50 locations mapped to a SKU will be considered when calculating estimated delivery dates. Sellers can set up more than 50 locations using this method, but only the first 50 locations will be considered for calculating the estimates.</span>
    locations: Optional[list[LocationAvailabilityDetails]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LocationMapping:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LocationMapping
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LocationMapping()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .location_availability_details import LocationAvailabilityDetails

        from .location_availability_details import LocationAvailabilityDetails

        fields: dict[str, Callable[[Any], None]] = {
            "locations": lambda n : setattr(self, 'locations', n.get_collection_of_object_values(LocationAvailabilityDetails)),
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
        writer.write_collection_of_object_values("locations", self.locations)
        writer.write_additional_data_value(self.additional_data)
    

