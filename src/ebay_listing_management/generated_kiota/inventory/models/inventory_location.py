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
    from .location_details import LocationDetails
    from .operating_hours import OperatingHours
    from .special_hours import SpecialHours
    from .store_type_enum import StoreTypeEnum

@dataclass
class InventoryLocation(AdditionalDataHolder, Parsable):
    """
    This type is used by the <strong>updateInventoryLocation</strong> call to update operating hours, special hours, phone number, and other minor details of an inventory location.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to update information about a fulfillment center's shipping specifications, such as the weekly cut-off time schedule for order handling and any cut-off overrides.
    fulfillment_center_specifications: Optional[FulfillmentCenterSpecifications] = None
    # This container is used to add any addition physical address and geographical coordinate information for a warehouse, store, or fulfillment center inventory location.<br><br><span class="tablenote"><b>Note:</b> For warehouse and store inventory locations, address fields can be updated any number of times. For fulfilment center locations, address fields cannot be updated. However, if any address fields were omitted during the <b>createInventoryLocation</b> call, they can be added through this method.</span><br><span class="tablenote"><b>Note:</b> When updating a warehouse location to a fulfillment center, sellers can update any of the address fields a single time during the same call used to make this update. After this, they can no longer be updated.</span> 
    location: Optional[LocationDetails] = None
    # This text field is used by the merchant to provide/update additional information about an inventory location. Whatever text is passed in this field will replace the current text string defined for this field. If the text will not change, the same text should be passed in once again. <br><br><b>Maximum length</b>: 256
    location_additional_information: Optional[str] = None
    # This text field is generally used by the merchant to provide/update special pickup instructions for a store inventory location. Although this field is optional, it is recommended that merchants provide this field to create a pleasant and easy pickup experience for In-Store Pickup and Click and Collect orders. If this field is not included in the call request payload, eBay will use the default pickup instructions contained in the merchant's profile (if available). Whatever text is passed in this field will replace the current text string defined for this field. If the text will not change, the same text should be passed in once again. <br><br><b>Maximum length</b>: 1000
    location_instructions: Optional[str] = None
    # This container is used to update the location type(s) associated with an inventory location.
    location_types: Optional[list[StoreTypeEnum]] = None
    # This text field is used by the merchant to provide/update the Website address (URL) associated with the inventory location. The URL that is passed in this field will replace any other URL that may be defined for this field. <br><br><b>Maximum length</b>: 512
    location_web_url: Optional[str] = None
    # This text field is used by the merchant to update the name of the inventory location. This name should be a human-friendly name as it will be in In-Store Pickup and Click and Collect listings. A name is not required for warehouse locations. For store locations, this field is not immediately required, but will be required before an offer enabled with the In-Store Pickup or Click and Collect capability can be published. So, if the seller omitted this field in the <strong>createInventoryLocation</strong> call, it is required for an <strong>updateInventoryLocation</strong> call. The name that is passed in this field will replace any other name that may be defined for this field.
    name: Optional[str] = None
    # This container is used to provide/update the regular operating hours for a store location during the days of the week. A <strong>dayOfWeekEnum</strong> field and an <strong>intervals</strong> container will be needed for each day of the week that the location is open. Note that if operating hours are already set for a location for a specific day of the week, whatever is set through an <strong>updateInventoryLocation</strong> call will override those existing hours.
    operating_hours: Optional[list[OperatingHours]] = None
    # This text field is used by the merchant to provide/update the phone number for the inventory location. The phone number that is passed in this field will replace any other phone number that may be defined for this field. <br><br><b>Maximum length</b>: 36
    phone: Optional[str] = None
    # This container is used to provide/update the special operating hours for a store location on a specific date, such as a holiday. The special hours specified for the specific date will override the normal operating hours for that particular day of the week. If special hours have already been set up for an inventory location, specifying special hours through an <strong>updateInventoryLocation</strong> call will only add to the list, unless the date(s) used are the same special date(s) already set up, in which case, the special hours set up through the <strong>updateInventoryLocation</strong> call will override the existing special hours.
    special_hours: Optional[list[SpecialHours]] = None
    # This field is used to provide/update the time zone of the inventory location being created. This value should be in Olson format (for example <code>America/Vancouver</code>). For supported values, see <a href="https://howtodoinjava.com/java/date-time/supported-zone-ids-offsets/#3-java-supported-zone-ids-and-offsets" target="_blank">Java Supported Zone Ids and Offsets</a>.<br><br><span class="tablenote"><b>Note:</b> If specified, this time zone will be used for all hour related fields. If this field is not specified, the time zone will be calculated from the provided address fields.</span>
    time_zone_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryLocation:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryLocation
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryLocation()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .fulfillment_center_specifications import FulfillmentCenterSpecifications
        from .location_details import LocationDetails
        from .operating_hours import OperatingHours
        from .special_hours import SpecialHours
        from .store_type_enum import StoreTypeEnum

        from .fulfillment_center_specifications import FulfillmentCenterSpecifications
        from .location_details import LocationDetails
        from .operating_hours import OperatingHours
        from .special_hours import SpecialHours
        from .store_type_enum import StoreTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "fulfillmentCenterSpecifications": lambda n : setattr(self, 'fulfillment_center_specifications', n.get_object_value(FulfillmentCenterSpecifications)),
            "location": lambda n : setattr(self, 'location', n.get_object_value(LocationDetails)),
            "locationAdditionalInformation": lambda n : setattr(self, 'location_additional_information', n.get_str_value()),
            "locationInstructions": lambda n : setattr(self, 'location_instructions', n.get_str_value()),
            "locationTypes": lambda n : setattr(self, 'location_types', n.get_collection_of_enum_values(StoreTypeEnum)),
            "locationWebUrl": lambda n : setattr(self, 'location_web_url', n.get_str_value()),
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
        writer.write_str_value("name", self.name)
        writer.write_collection_of_object_values("operatingHours", self.operating_hours)
        writer.write_str_value("phone", self.phone)
        writer.write_collection_of_object_values("specialHours", self.special_hours)
        writer.write_str_value("timeZoneId", self.time_zone_id)
        writer.write_additional_data_value(self.additional_data)
    

