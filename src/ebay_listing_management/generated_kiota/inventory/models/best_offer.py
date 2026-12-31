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
    from .amount import Amount

@dataclass
class BestOffer(AdditionalDataHolder, Parsable):
    """
    This type is used by the <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-createoffer.listingpolicies.bestofferterms" target="_blank">bestOfferTerms</a> container, which is used if the seller would like to support the Best Offer feature on their listing.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This is the price at which Best Offers are automatically accepted. If a buyer submits a Best Offer that is equal to or above this value, the offer is automatically accepted on behalf of the seller. This field is only applicable if the <strong>bestOfferEnabled</strong> value is set to <code>true</code>.<br><br>The price set here must be lower than the current 'Buy it Now' price. This field is only returned by <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffer">getOffer</a> and <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffers">getOffers</a> if set.
    auto_accept_price: Optional[Amount] = None
    # This is the price at which Best Offers are automatically declined. If a buyer submits a Best Offer that is equal to or below this value, the offer is automatically declined on behalf of the seller. This field is only applicable if the <strong>bestOfferEnabled</strong> value is set to <code>true</code>.<br><br>The price set here must be lower than the current 'Buy it Now' price and the price set in the <strong>autoAcceptPrice</strong> field (if used). This field is only returned by <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffer">getOffer</a> and <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffers">getOffers</a> if set.
    auto_decline_price: Optional[Amount] = None
    # This field indicates whether or not the Best Offer feature is enabled for the listing. A seller can enable the Best Offer feature for a listing as long as the category supports the Best Offer feature.<br><br>The seller includes this field and sets its value to <code>true</code> to enable the Best Offer feature.<br><br><span class="tablenote"><b>Note:</b> Best Offer is not available for multi-variation listings.</span>
    best_offer_enabled: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BestOffer:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BestOffer
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BestOffer()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "autoAcceptPrice": lambda n : setattr(self, 'auto_accept_price', n.get_object_value(Amount)),
            "autoDeclinePrice": lambda n : setattr(self, 'auto_decline_price', n.get_object_value(Amount)),
            "bestOfferEnabled": lambda n : setattr(self, 'best_offer_enabled', n.get_bool_value()),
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
        writer.write_object_value("autoAcceptPrice", self.auto_accept_price)
        writer.write_object_value("autoDeclinePrice", self.auto_decline_price)
        writer.write_bool_value("bestOfferEnabled", self.best_offer_enabled)
        writer.write_additional_data_value(self.additional_data)
    

