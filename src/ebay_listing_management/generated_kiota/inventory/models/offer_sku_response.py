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
    from .format_type_enum import FormatTypeEnum
    from .marketplace_enum import MarketplaceEnum

@dataclass
class OfferSkuResponse(AdditionalDataHolder, Parsable):
    """
    This type is used by the <strong>bulkCreateOffer</strong> response to show the status of each offer that the seller attempted to create with the <strong>bulkCreateOffer</strong> method. For each offer that is created successfully, the returned <strong>statusCode</strong> value should be <code>200</code>, and a unique <strong>offerId</strong> should be created for each offer. If any issues occur with the creation of any offers, <strong>errors</strong> and/or <strong>warnings</strong> containers will be returned.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container will be returned at the offer level, and will contain one or more errors if any occurred with the attempted creation of the corresponding offer.
    errors: Optional[list[ErrorDetailV3]] = None
    # This enumeration value indicates the listing format of the offer.
    format: Optional[FormatTypeEnum] = None
    # This enumeration value is the unique identifier of the eBay marketplace for which the offer will be made available. This enumeration value should be the same for all offers since the <strong>bulkCreateOffer</strong> method can only be used to create offers for one eBay marketplace at a time.
    marketplace_id: Optional[MarketplaceEnum] = None
    # The unique identifier of the newly-created offer. This identifier should be automatically created by eBay if the creation of the offer was successful. It is not returned if the creation of the offer was not successful. In which case, the user may want to scan the corresponding <strong>errors</strong> and/or <strong>warnings</strong> container to see what the issue may be.
    offer_id: Optional[str] = None
    # The seller-defined Stock-Keeping Unit (SKU) of the inventory item. The <strong>sku</strong> value is required for each product offer that the seller is trying to create, and it is always returned to identified the product that is associated with the offer.
    sku: Optional[str] = None
    # The integer value returned in this field is the http status code. If an offer is created successfully, the value returned in this field should be <code>200</code>. A user can view the <strong>HTTP status codes</strong> section for information on other status codes that may be returned with the <strong>bulkCreateOffer</strong> method.
    status_code: Optional[int] = None
    # This container will be returned at the offer level, and will contain one or more warnings if any occurred with the attempted creation of the corresponding offer. Note that it is possible that an offer can be created successfully even if one or more warnings are triggered.
    warnings: Optional[list[ErrorDetailV3]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OfferSkuResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OfferSkuResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OfferSkuResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_detail_v3 import ErrorDetailV3
        from .format_type_enum import FormatTypeEnum
        from .marketplace_enum import MarketplaceEnum

        from .error_detail_v3 import ErrorDetailV3
        from .format_type_enum import FormatTypeEnum
        from .marketplace_enum import MarketplaceEnum

        fields: dict[str, Callable[[Any], None]] = {
            "errors": lambda n : setattr(self, 'errors', n.get_collection_of_object_values(ErrorDetailV3)),
            "format": lambda n : setattr(self, 'format', n.get_enum_value(FormatTypeEnum)),
            "marketplaceId": lambda n : setattr(self, 'marketplace_id', n.get_enum_value(MarketplaceEnum)),
            "offerId": lambda n : setattr(self, 'offer_id', n.get_str_value()),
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
        writer.write_enum_value("format", self.format)
        writer.write_enum_value("marketplaceId", self.marketplace_id)
        writer.write_str_value("offerId", self.offer_id)
        writer.write_str_value("sku", self.sku)
        writer.write_int_value("statusCode", self.status_code)
        writer.write_collection_of_object_values("warnings", self.warnings)
        writer.write_additional_data_value(self.additional_data)
    

