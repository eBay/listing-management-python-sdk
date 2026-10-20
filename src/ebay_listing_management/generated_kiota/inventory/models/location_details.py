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
    from .address import Address
    from .geo_coordinates import GeoCoordinates

@dataclass
class LocationDetails(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>createInventoryLocation</b> call to provide an full or partial address of an inventory location.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This required container sets the physical address of an inventory location. Except in the case of a fulfillment center location, a full address is not a requirement when setting up a location. For warehouse locations, the fields required in this container are either of the following sets:<ul><li><b>city</b>, <b>stateOrProvince</b>, and <b>country</b></li><li><b>postalCode</b> and <b>country</b></li></ul>
    address: Optional[Address] = None
    # This container is used to set the Global Positioning System (GPS) latitude and longitude coordinates for the inventory location. Geo-coordinates are used for FULFILLMENT_CENTER locations for delivery route-planning purposes (shorter distance to buyer generally means faster delivery). They are optional for WAREHOUSE locations.
    geo_coordinates: Optional[GeoCoordinates] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LocationDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LocationDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LocationDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .address import Address
        from .geo_coordinates import GeoCoordinates

        from .address import Address
        from .geo_coordinates import GeoCoordinates

        fields: dict[str, Callable[[Any], None]] = {
            "address": lambda n : setattr(self, 'address', n.get_object_value(Address)),
            "geoCoordinates": lambda n : setattr(self, 'geo_coordinates', n.get_object_value(GeoCoordinates)),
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
        writer.write_object_value("address", self.address)
        writer.write_object_value("geoCoordinates", self.geo_coordinates)
        writer.write_additional_data_value(self.additional_data)
    

