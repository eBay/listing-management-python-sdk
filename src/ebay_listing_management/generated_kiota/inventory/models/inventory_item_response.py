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
    from .error_detail_v3 import ErrorDetailV3
    from .locale_enum import LocaleEnum

@dataclass
class InventoryItemResponse(AdditionalDataHolder, Parsable):
    """
    This type is used by the response of the <strong>bulkCreateOrReplaceInventoryItem</strong> method to indicate the success or failure of creating and/or updating each inventory item record. The <strong>sku</strong> value in this type identifies each inventory item record.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container will be returned if there were one or more errors associated with the creation or update to the inventory item record.
    errors: Optional[list[ErrorDetailV3]] = None
    # This field returns the natural language that was provided in the field values of the request payload (i.e., en_AU, en_GB or de_DE).
    locale: Optional[LocaleEnum] = None
    # The seller-defined Stock-Keeping Unit (SKU) of the inventory item. The seller should have a unique SKU value for every product that they sell.
    sku: Optional[str] = None
    # The HTTP status code returned in this field indicates the success or failure of creating or updating the inventory item record for the inventory item indicated in the <strong>sku</strong> field. See the <strong>HTTP status codes</strong> table to see which each status code indicates.
    status_code: Optional[int] = None
    # This container will be returned if there were one or more warnings associated with the creation or update to the inventory item record.
    warnings: Optional[list[ErrorDetailV3]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryItemResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryItemResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryItemResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3
        from .locale_enum import LocaleEnum

        from .error_detail_v3 import ErrorDetailV3
        from .locale_enum import LocaleEnum

        fields: dict[str, Callable[[Any], None]] = {
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(ErrorDetailV3)),
            "locale": lambda n : setattr(self, 'locale', n.get_enum_value(LocaleEnum)),
            "sku": lambda n : setattr(self, 'sku', n.get_str_value()),
            "statusCode": lambda n : setattr(self, 'status_code', n.get_int_value()),
            "warnings": lambda n : setattr(self, 'warnings', n.get_collection_of_object_values(ErrorDetailV3)),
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
        writer.write_collection_of_object_values("errors", self.errors)
        writer.write_enum_value("locale", self.locale)
        writer.write_str_value("sku", self.sku)
        writer.write_int_value("statusCode", self.status_code)
        writer.write_collection_of_object_values("warnings", self.warnings)
        writer.write_additional_data_value(self.additional_data)
    

