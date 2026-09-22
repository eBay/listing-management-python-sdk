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
    from .fulfillment_center_specifications import FulfillmentCenterSpecifications
    from .location import Location
    from .operating_hours import OperatingHours
    from .special_hours import SpecialHours
    from .status_enum import StatusEnum
    from .store_type_enum import StoreTypeEnum

@dataclass
class InventoryLocationResponse(AdditionalDataHolder, Parsable):
    """
    This type is used by the base response of the <strong>getInventoryLocation</strong> and <strong>getInventoryLocations</strong> calls. These responses provide details about inventory location(s) defined for the merchant's account.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container provides information about a fulfillment center's shipping specifications, such as the weekly cut-off time schedule for order handling and any cut-off time overrides.<br><br><span class="tablenote"><b>Note:</b> This field is only returned for fulfillment center locations.</span>
    fulfillment_center_specifications: Optional[FulfillmentCenterSpecifications] = None
    # This container provides location details of an inventory location. The <strong>address</strong> container will always be returned, but it will not always have a complete street address. Except in the case of a store or fulfillment center location, a full address is not a requirement when setting up an inventory location. The <strong>geoCoordinates</strong> container will only be returned if the merchant provided geographical coordinates. The <strong>locationId</strong> field is always returned, but this value is only used internally by eBay.
    location: Optional[Location] = None
    # This text field provides additional information about an inventory location. This field is returned if it is set for the location.
    location_additional_information: Optional[str] = None
    # This text field is used by the merchant to provide special pickup instructions for the store location. This field can help create a pleasant and easy pickup experience for In-Store Pickup and Click and Collect orders. If this field was not set up through a <strong>createInventoryLocation</strong> or a <strong>updateInventoryLocation</strong> call, eBay will use the default pickup instructions contained in the merchant's profile.
    location_instructions: Optional[str] = None
    # This container defines the function of the inventory location. Typically, a location will serve as a store, warehouse, or fulfillment center, but in some cases, an inventory location may be more than one type.
    location_types: Optional[list[StoreTypeEnum]] = None
    # This text field shows the  Website address (URL) associated with the inventory location. This field is returned if defined for the location.
    location_web_url: Optional[str] = None
    # The unique identifier of the inventory location. This identifier is set up by the merchant when the location is first created with the <strong>createInventoryLocation</strong> call.
    merchant_location_key: Optional[str] = None
    # This field indicates whether the inventory location is enabled (inventory can be loaded to location) or disabled (inventory cannot be loaded to location). The merchant can use the <strong>enableInventoryLocation</strong> call to enable a location in disabled status, or the <strong>disableInventoryLocation</strong> call to disable a location in enabled status.
    merchant_location_status: Optional[StatusEnum] = None
    # The name of the inventory location. This name should be a human-friendly name as it will be displayed in In-Store Pickup and Click and Collect listings. For store inventory locations, this field is not required for the <strong>createInventoryLocation</strong> call, but a store inventory location must have a defined <strong>name</strong> value before an In-Store Pickup and Click and Collect enabled offer is published. So, if the seller omits this field in the <strong>createInventoryLocation</strong> call, it will have to be added later through a <strong>updateInventoryLocation</strong> call.
    name: Optional[str] = None
    # This container shows the regular operating hours for a store location during the days of the week. A <strong>dayOfWeekEnum</strong> field and an <strong>intervals</strong> container is shown for each day of the week that the location is open.
    operating_hours: Optional[list[OperatingHours]] = None
    # The phone number for an inventory location. This field will typically only be returned for store locations.
    phone: Optional[str] = None
    # This container shows the special operating hours for a store or fulfillment center location on a specific date or dates.
    special_hours: Optional[list[SpecialHours]] = None
    # This field specifies the time zone of the inventory location being created. This value should be in Olson format (for example <code>America/Vancouver</code>). For supported values, see <a href="https://howtodoinjava.com/java/date-time/supported-zone-ids-offsets/#3-java-supported-zone-ids-and-offsets" target="_blank">Java Supported Zone Ids and Offsets</a>.
    time_zone_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryLocationResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryLocationResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryLocationResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .fulfillment_center_specifications import FulfillmentCenterSpecifications
        from .location import Location
        from .operating_hours import OperatingHours
        from .special_hours import SpecialHours
        from .status_enum import StatusEnum
        from .store_type_enum import StoreTypeEnum

        from .fulfillment_center_specifications import FulfillmentCenterSpecifications
        from .location import Location
        from .operating_hours import OperatingHours
        from .special_hours import SpecialHours
        from .status_enum import StatusEnum
        from .store_type_enum import StoreTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "fulfillmentCenterSpecifications": lambda n : setattr(self, 'fulfillment_center_specifications', n.get_object_value(FulfillmentCenterSpecifications)),
            "location": lambda n : setattr(self, 'location', n.get_object_value(Location)),
            "locationAdditionalInformation": lambda n : setattr(self, 'location_additional_information', n.get_str_value()),
            "locationInstructions": lambda n : setattr(self, 'location_instructions', n.get_str_value()),
            "locationTypes": lambda n : setattr(self, 'location_types', n.get_collection_of_enum_values(StoreTypeEnum)),
            "locationWebUrl": lambda n : setattr(self, 'location_web_url', n.get_str_value()),
            "merchantLocationKey": lambda n : setattr(self, 'merchant_location_key', n.get_str_value()),
            "merchantLocationStatus": lambda n : setattr(self, 'merchant_location_status', n.get_enum_value(StatusEnum)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "operatingHours": lambda n : setattr(self, 'operating_hours', n.get_collection_of_object_values(OperatingHours)),
            "phone": lambda n : setattr(self, 'phone', n.get_str_value()),
            "specialHours": lambda n : setattr(self, 'special_hours', n.get_collection_of_object_values(SpecialHours)),
            "timeZoneId": lambda n : setattr(self, 'time_zone_id', n.get_str_value()),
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
        writer.write_object_value("fulfillmentCenterSpecifications", self.fulfillment_center_specifications)
        writer.write_object_value("location", self.location)
        writer.write_str_value("locationAdditionalInformation", self.location_additional_information)
        writer.write_str_value("locationInstructions", self.location_instructions)
        writer.write_collection_of_enum_values("locationTypes", self.location_types)
        writer.write_str_value("locationWebUrl", self.location_web_url)
        writer.write_str_value("merchantLocationKey", self.merchant_location_key)
        writer.write_enum_value("merchantLocationStatus", self.merchant_location_status)
        writer.write_str_value("name", self.name)
        writer.write_collection_of_object_values("operatingHours", self.operating_hours)
        writer.write_str_value("phone", self.phone)
        writer.write_collection_of_object_values("specialHours", self.special_hours)
        writer.write_str_value("timeZoneId", self.time_zone_id)
        writer.write_additional_data_value(self.additional_data)
    

