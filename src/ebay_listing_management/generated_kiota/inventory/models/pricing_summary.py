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
    from .minimum_advertised_price_handling_enum import MinimumAdvertisedPriceHandlingEnum
    from .sold_on_enum import SoldOnEnum

@dataclass
class PricingSummary(AdditionalDataHolder, Parsable):
    """
    This type is used to specify the listing price for the product and settings for the Minimum Advertised Price and Strikethrough Pricing features. The <strong>price</strong> field must be supplied before an offer is published, but a seller may create an offer without supplying a price initially. The Minimum Advertised Price feature is only available on the US site. Strikethrough Pricing is available on the US, eBay Motors, UK, Germany, Canada (English and French), France, Italy, and Spain sites.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field indicates the lowest price at which the seller is willing to sell an item through an auction listing. Note that setting a Reserve Price will incur a listing fee of $5 or 7.5% of the Reserve Price, whichever is greater. The minimum fee is $5.<br><br><span class="tablenote"><b>Important:</b> This fee is charged regardless of whether or not the item is sold.</span>
    auction_reserve_price: Optional[Amount] = None
    # This field indicates the minimum bidding price for the auction. The bidding starts at this price.<br><br><span class="tablenote"><b>Note:</b> If the <b>auctionReservePrice</b> is also specified, the value of <b>auctionStartPrice</b> must be lower than the value of <b>auctionReservePrice</b>.</span>
    auction_start_price: Optional[Amount] = None
    # This container is needed if the Minimum Advertised Price (MAP) feature will be used in the offer. Minimum Advertised Price (MAP) is an agreement between suppliers (or manufacturers (OEM)) and the retailers (sellers) stipulating the lowest price an item is allowed to be advertised at. Sellers can only offer prices below this price through the use of other discounts. The MAP feature is only available to eligible US sellers. This field will be ignored if the seller and or the listing is not eligible for the MAP feature.<br><br>This container will be returned by <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffer">getOffer</a> and <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffers">getOffers</a> if set for the offer.
    minimum_advertised_price: Optional[Amount] = None
    # This container is needed if the Strikethrough Pricing (STP) feature will be used in the offer. The dollar value passed into this field indicates the original retail price set by the manufacturer (OEM). eBay does not maintain or validate the value supplied here by the seller. The dollar value in this field should always be more than the dollar value in the <strong>price</strong> container. This field and the <strong>originallySoldForRetailPriceOn</strong> field are only applicable if the seller and listing are eligible to use the Strikethrough Pricing feature, a feature which is limited to the US (core site and Motors), UK, Germany, Canada (English and French versions), France, Italy, and Spain sites. Compare the <strong>originalRetailPrice</strong> and the dollar value in the <strong>price</strong> field to determine the amount of savings to the buyer. This Original Retail Price will have a strikethrough line through for a marketing affect.<br><br>This container will be returned by <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffer">getOffer</a> and <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffers">getOffers</a> if set for the offer.
    original_retail_price: Optional[Amount] = None
    # This field is needed if the Strikethrough Pricing (STP) feature will be used in the offer. This field indicates that the product was sold for the price in the <strong>originalRetailPrice</strong> field on an eBay site, or sold for that price by a third-party retailer. When using the <strong>createOffer</strong> or <strong>updateOffer</strong> calls, the seller will pass in a value of <code>ON_EBAY</code> to indicate that the product was sold for the <strong>originalRetailPrice</strong> on an eBay site, or the seller will pass in a value of <code>OFF_EBAY</code> to indicate that the product was sold for the <strong>originalRetailPrice</strong> through a third-party retailer. This field and the <strong>originalRetailPrice</strong> field are only applicable if the seller and listing are eligible to use the Strikethrough Pricing feature, a feature which is limited to the US (core site and Motors), UK, Germany, Canada (English and French versions), France, Italy, and Spain sites.<br><br>This field will be returned by <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffer">getOffer</a> and <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffers">getOffers</a> if set for the offer.
    originally_sold_for_retail_price_on: Optional[SoldOnEnum] = None
    # This is the listing price of the product. A listing price must be specified before publishing an offer, but it is possible to create an offer without a price.<br><br>For published offers, this container will always be returned, but for unpublished offers, this container will only be returned if set for the offer. <br><br><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span>Publish offer note: This container and its two child fields (<b>currency</b> and <b>value</b>) are required before an offer can be published to create an active listing.</p></span></div>
    price: Optional[Amount] = None
    # This field is needed if the Minimum Advertised Price (MAP) feature will be used in the offer. This field is only applicable if an eligible US seller is using the Minimum Advertised Price (MAP) feature and a <strong>minimumAdvertisedPrice</strong> has been specified. The value set in this field will determine whether the MAP price is shown to a prospective buyer prior to checkout through a pop-up window accessed from the View Item page, or if the MAP price is not shown until the checkout flow after the buyer has already committed to buying the item. To show the MAP price prior to checkout, the seller will set this value to <code>PRE_CHECKOUT</code>. To show the MAP price after the buyer already commits to buy the item, the seller will set this value to <code>DURING_CHECKOUT</code>. This field will be ignored if the seller and/or the listing is not eligible for the MAP feature.<br><br>This field will be returned by <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffer">getOffer</a> and <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffers">getOffers</a> if set for the offer.
    pricing_visibility: Optional[MinimumAdvertisedPriceHandlingEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PricingSummary:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PricingSummary
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PricingSummary()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .minimum_advertised_price_handling_enum import MinimumAdvertisedPriceHandlingEnum
        from .sold_on_enum import SoldOnEnum

        from .amount import Amount
        from .minimum_advertised_price_handling_enum import MinimumAdvertisedPriceHandlingEnum
        from .sold_on_enum import SoldOnEnum

        fields: dict[str, Callable[[Any], None]] = {
            "auctionReservePrice": lambda n : setattr(self, 'auction_reserve_price', n.get_object_value(Amount)),
            "auctionStartPrice": lambda n : setattr(self, 'auction_start_price', n.get_object_value(Amount)),
            "minimumAdvertisedPrice": lambda n : setattr(self, 'minimum_advertised_price', n.get_object_value(Amount)),
            "originalRetailPrice": lambda n : setattr(self, 'original_retail_price', n.get_object_value(Amount)),
            "originallySoldForRetailPriceOn": lambda n : setattr(self, 'originally_sold_for_retail_price_on', n.get_enum_value(SoldOnEnum)),
            "price": lambda n : setattr(self, 'price', n.get_object_value(Amount)),
            "pricingVisibility": lambda n : setattr(self, 'pricing_visibility', n.get_enum_value(MinimumAdvertisedPriceHandlingEnum)),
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
        writer.write_object_value("auctionReservePrice", self.auction_reserve_price)
        writer.write_object_value("auctionStartPrice", self.auction_start_price)
        writer.write_object_value("minimumAdvertisedPrice", self.minimum_advertised_price)
        writer.write_object_value("originalRetailPrice", self.original_retail_price)
        writer.write_enum_value("originallySoldForRetailPriceOn", self.originally_sold_for_retail_price_on)
        writer.write_object_value("price", self.price)
        writer.write_enum_value("pricingVisibility", self.pricing_visibility)
        writer.write_additional_data_value(self.additional_data)
    

