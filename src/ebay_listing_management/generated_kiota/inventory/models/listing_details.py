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
    from .listing_status_enum import ListingStatusEnum

@dataclass
class ListingDetails(AdditionalDataHolder, Parsable):
    """
    This type is used by the <strong>listing</strong> container in the <strong>getOffer</strong> and <strong>getOffers</strong> calls to provide the eBay listing ID, the listing status, and quantity sold for the offer. The <strong>listing</strong> container is only returned for published offers, and is not returned for unpublished offers.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of the eBay listing that is associated with the published offer. 
    listing_id: Optional[str] = None
    # Indicates if a listing is on hold due to an eBay policy violation.<br><br>If a listing is put on hold, users are unable to view the listing details, the listing is hidden from search, and all attempted purchases, offers, and bids for the listing are blocked. eBay, however, gives sellers the opportunity to address violations and get listings fully reinstated. A listing will be ended if a seller does not address a violation, or if the violation can not be rectified.<br><br>If a listing is fixable, the seller should be able to view the listing details and this boolean will be returned as true.<br><br>Once a listing is fixed, this boolean will no longer be returned.
    listing_on_hold: Optional[bool] = None
    # The enumeration value returned in this field indicates the status of the listing that is associated with the published offer.
    listing_status: Optional[ListingStatusEnum] = None
    # This integer value indicates the quantity of the product that has been sold for the published offer.
    sold_quantity: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ListingDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ListingDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ListingDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .listing_status_enum import ListingStatusEnum

        from .listing_status_enum import ListingStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "listingId": lambda n : setattr(self, 'listing_id', n.get_str_value()),
            "listingOnHold": lambda n : setattr(self, 'listing_on_hold', n.get_bool_value()),
            "listingStatus": lambda n : setattr(self, 'listing_status', n.get_enum_value(ListingStatusEnum)),
            "soldQuantity": lambda n : setattr(self, 'sold_quantity', n.get_int_value()),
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
        writer.write_str_value("listingId", self.listing_id)
        writer.write_bool_value("listingOnHold", self.listing_on_hold)
        writer.write_enum_value("listingStatus", self.listing_status)
        writer.write_int_value("soldQuantity", self.sold_quantity)
        writer.write_additional_data_value(self.additional_data)
    

