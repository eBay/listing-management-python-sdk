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

@dataclass
class AddStoreCategoryRequestType(AdditionalDataHolder, Parsable):
    """
    The base request type of the <b>addStoreCategory</b> method.  It is used to provide the name and location for the new category.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The seller-specified name of the custom category.<br><br> <b>Max Length: </b>35
    category_name: Optional[str] = None
    # This field is used to specify the parent category to which the new category belongs. To specify the new category as a top-level category, set the value of this field to -999, or just omit this field, as the default value is -999.<br><br>The <a href="/develop/api/sell/stores_api#sell-stores_api-store-getstorecategories">getStoreCategories</a> method can be used to retrieve store category IDs.<br><br><b>Default: ROOT</b> category ID<b>(-999)</b> if it's null.
    destination_parent_category_id: Optional[str] = None
    # If the store category specified as the <b>destinationParentCategoryId</b> is a leaf category with active listings, those listings are moved to the store category identified through this <b>listingDestinationCategoryId</b> value. If this field is omitted, the new store category being added under the parent category inherits those listings.<br>The <a href="/develop/api/sell/stores_api#sell-stores_api-store-getstorecategories">getStoreCategories</a> method can be used to retrieve store category IDs.<br><br><b>Default:</b> Newly added category ID if it's null.
    listing_destination_category_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AddStoreCategoryRequestType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AddStoreCategoryRequestType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AddStoreCategoryRequestType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "categoryName": lambda n : setattr(self, 'category_name', n.get_str_value()),
            "destinationParentCategoryId": lambda n : setattr(self, 'destination_parent_category_id', n.get_str_value()),
            "listingDestinationCategoryId": lambda n : setattr(self, 'listing_destination_category_id', n.get_str_value()),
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
        writer.write_str_value("categoryName", self.category_name)
        writer.write_str_value("destinationParentCategoryId", self.destination_parent_category_id)
        writer.write_str_value("listingDestinationCategoryId", self.listing_destination_category_id)
        writer.write_additional_data_value(self.additional_data)
    

