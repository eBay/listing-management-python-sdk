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
    from .status_enum import StatusEnum
    from .store_type_enum import StoreTypeEnum

@dataclass
class InventoryLocationFull(AdditionalDataHolder, Parsable):
    """
    This type is used by the <strong>createInventoryLocation</strong> call to provide details on the inventory location, including the location's name, physical address, operating hours, special hours, phone number and other details of an inventory location.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to specify information about a fulfillment center's shipping specifications, such as the weekly cut-off time schedule for order handling and any cut-off time overrides.<br><br><span class="tablenote"><b>Note:</b> This container is required if one of the <b>locationTypes</b> of the inventory location is <code>FULFILLMENT_CENTER</code>, and is not applicable to other location types.</span>
    fulfillment_center_specifications: Optional[FulfillmentCenterSpecifications] = None
    # This required container is used to set the physical address and geographical coordinates of a warehouse, store, or fulfillment center inventory location. A warehouse location only requires the postal code and country OR city, province/state, and country, and does not require a full street address. However, the seller may still supply a full street address for a warehouse location. A complete address (<b>addressLine1</b>, <b>city</b>, <b>stateOrProvince</b>, <b>postalCode</b>, and <b>country</b>) is required for store and fulfillment center locations.<br><br><span class="tablenote"><b>Note:</b> For fulfillment center locations, the <b>addressLine1</b>, <b>stateOrProvince</b>, <b>country</b> and <b>postalCode</b> fields cannot be changed once they have been set, though they can be added through the <strong>updateInventoryLocation</strong> method if they were omitted during location creation.</span>
    location: Optional[LocationDetails] = None
    # This text field is used by the merchant to provide additional information about an inventory location. <br><br><b>Maximum length</b>: 256
    location_additional_information: Optional[str] = None
    # This text field is generally used by the merchant to provide special pickup instructions for a store inventory location. Although this field is optional, it is recommended that merchants provide this field to create a pleasant and easy pickup experience for In-Store Pickup and Click and Collect orders. If this field is not included in the call request payload, eBay will use the default pickup instructions contained in the merchant's profile (if available).
    location_instructions: Optional[str] = None
    # This container is used to define the function of the inventory location. Typically, an inventory location will serve as a store, warehouse, or fulfillment center, but in some cases, an inventory location may be more than one type.<br><br>For In-Store Pickup inventory, set <b>StoreTypeEnum</b> to <code>STORE</code>.<br><br>To utilize the Multi-warehouse program, set <b>StoreTypeEnum</b> to <code>FULFILLMENT_CENTER</code>.<br><br>If this container is omitted, the location type of the inventory location will default to <code>WAREHOUSE</code>. See <a href="/develop/api/sell/inventory_api#sell-inventory_api-location-getinventorylocation.storetypeenum">StoreTypeEnum</a> for the supported values.<br><br><b>Default</b>: <code>WAREHOUSE</code>
    location_types: Optional[list[StoreTypeEnum]] = None
    # This text field is used by the merchant to provide the Website address (URL) associated with the inventory location. <br><br><b>Maximum length</b>: 512
    location_web_url: Optional[str] = None
    # This field is used to indicate whether the inventory location will be enabled (inventory can be loaded to location) or disabled (inventory cannot be loaded to location). If this field is omitted, a successful <strong>createInventoryLocation</strong> call will automatically enable the location. A merchant may want to create a new location but leave it as disabled if the location is not yet ready for active inventory. Once the location is ready, the merchant can use the <strong>enableInventoryLocation</strong> call to enable a location that is in a disabled state.<br><br>See <a href="/develop/api/sell/inventory_api#sell-inventory_api-location-getinventorylocation.statusenum">StatusEnum</a> for the supported values.  <br><br><b>Default</b>: ENABLED
    merchant_location_status: Optional[StatusEnum] = None
    # The seller-defined name of the inventory location. This name should be a human-friendly name as it will be displayed in In-Store Pickup and Click and Collect listings. A name is not required for warehouse locations. For store locations, this field is not immediately required, but will be required before an offer enabled with the In-Store Pickup or Click and Collect capability can be published. So, if the seller omits this field in a <strong>createInventoryLocation</strong> call, it becomes required for an <strong>updateInventoryLocation</strong> call.<br><br><b>Maximum length</b>: 1000
    name: Optional[str] = None
    # This container is used to express the regular operating hours for a store location during each day of the week. A <strong>dayOfWeekEnum</strong> field and an <strong>intervals</strong> container will be needed for each day of the week that the store location is open.<br><br>Although not technically required, this container is highly recommended to be used to specify operating hours for a store location.
    operating_hours: Optional[list[OperatingHours]] = None
    # This field is used to specify the phone number for an inventory location.<br><br><b>Maximum length</b>: 36
    phone: Optional[str] = None
    # This container is used to express the special operating hours for a store inventory location on a specific date, such as a holiday. The special hours specified for the specific date will override the normal operating hours for that particular day of the week.
    special_hours: Optional[list[SpecialHours]] = None
    # This field specifies the time zone of the inventory location being created. This value should be in Olson format (for example <code>America/Vancouver</code>). For supported values, see <a href="https://howtodoinjava.com/java/date-time/supported-zone-ids-offsets/#3-java-supported-zone-ids-and-offsets" target="_blank">Java Supported Zone Ids and Offsets</a>.<br><br><span class="tablenote"><b>Note:</b> If specified, this time zone will be used for all hour related fields. If this field is not specified for a fulfillment center location, the time zone will be calculated from the provided address fields.</span>
    time_zone_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryLocationFull:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryLocationFull
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryLocationFull()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .fulfillment_center_specifications import FulfillmentCenterSpecifications
        from .location_details import LocationDetails
        from .operating_hours import OperatingHours
        from .special_hours import SpecialHours
        from .status_enum import StatusEnum
        from .store_type_enum import StoreTypeEnum

        from .fulfillment_center_specifications import FulfillmentCenterSpecifications
        from .location_details import LocationDetails
        from .operating_hours import OperatingHours
        from .special_hours import SpecialHours
        from .status_enum import StatusEnum
        from .store_type_enum import StoreTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "fulfillmentCenterSpecifications": lambda n : setattr(self, 'fulfillment_center_specifications', n.get_object_value(FulfillmentCenterSpecifications)),
            "location": lambda n : setattr(self, 'location', n.get_object_value(LocationDetails)),
            "locationAdditionalInformation": lambda n : setattr(self, 'location_additional_information', n.get_str_value()),
            "locationInstructions": lambda n : setattr(self, 'location_instructions', n.get_str_value()),
            "locationTypes": lambda n : setattr(self, 'location_types', n.get_collection_of_enum_values(StoreTypeEnum)),
            "locationWebUrl": lambda n : setattr(self, 'location_web_url', n.get_str_value()),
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
        writer.write_enum_value("merchantLocationStatus", self.merchant_location_status)
        writer.write_str_value("name", self.name)
        writer.write_collection_of_object_values("operatingHours", self.operating_hours)
        writer.write_str_value("phone", self.phone)
        writer.write_collection_of_object_values("specialHours", self.special_hours)
        writer.write_str_value("timeZoneId", self.time_zone_id)
        writer.write_additional_data_value(self.additional_data)
    

