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
    from .inventory_location_response import InventoryLocationResponse

@dataclass
class LocationResponse(AdditionalDataHolder, Parsable):
    """
    This type is used by the base response payload for the <strong>getInventoryLocations</strong> call.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The URI of the current page of results from the result set.
    href: Optional[str] = None
    # The number of items returned on a single page from the result set.
    limit: Optional[int] = None
    # An array of one or more of the merchant's inventory locations.
    locations: Optional[list[InventoryLocationResponse]] = None
    # The URI for the following page of results. This value is returned only if there is an additional page of results to display from the result set. <br><br><b>Maximum length</b>: 2048
    next: Optional[str] = None
    # The number of results skipped in the result set before listing the first returned result. This value is set in the request with the <b>offset</b> query parameter. <p class="tablenote"><strong>Note: </strong>The items in a paginated result set use a zero-based list where the first item in the list has an offset of <code>0</code>.</p>
    offset: Optional[int] = None
    # The URI for the preceding page of results. This value is returned only if there is a previous page of results to display from the result set. <br><br><b>Maximum length</b>: 2048
    prev: Optional[str] = None
    # The total number of items retrieved in the result set.<br><br>If no items are found, this field is returned with a value of <code>0</code>.
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LocationResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LocationResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LocationResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .inventory_location_response import InventoryLocationResponse

        from .inventory_location_response import InventoryLocationResponse

        fields: dict[str, Callable[[Any], None]] = {
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "locations": lambda n : setattr(self, 'locations', n.get_collection_of_object_values(InventoryLocationResponse)),
            "next": lambda n : setattr(self, 'next', n.get_str_value()),
            "offset": lambda n : setattr(self, 'offset', n.get_int_value()),
            "prev": lambda n : setattr(self, 'prev', n.get_str_value()),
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
        writer.write_int_value("limit", self.limit)
        writer.write_collection_of_object_values("locations", self.locations)
        writer.write_str_value("next", self.next)
        writer.write_int_value("offset", self.offset)
        writer.write_str_value("prev", self.prev)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

