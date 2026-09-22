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
class ExtendedProducerResponsibility(AdditionalDataHolder, Parsable):
    """
    This type provides IDs for the producer or importer related to the new item, packaging, added documentation, or an eco-participation fee. In some markets, such as in France, this may be the importer of the item.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This is the fee paid for new items to the eco-organization (for example, "eco-organisme" in France). It is a contribution to the financing of the elimination of the item responsibly.<br><br><span class="tablenote"><b>Note:</b> <code>0</code> should not be used as a default value.</span></br><b>Minimum:</b> 0.0
    eco_participation_fee: Optional[Amount] = None
    # <span class="tablenote"><b>Note:</b> <b>THIS FIELD IS DEPRECATED AND NO LONGER SUPPORTED.</b> For sellers selling on the eBay France Marketplace, Extended Producer Responsibility ID fields are no longer set at the listing level. Instead, sellers must provide these IDs for each applicable category in their My eBay accounts. The URL will be based on the seller's home/registration site, and will use this pattern: https://accountsettings./epr-fr. Sellers based in the US will use <a href="https://accountsettings.ebay.com/epr-fr" target="_blank">https://accountsettings.ebay.com/epr-fr</a>, sellers based in France will use <a href="https://accountsettings.ebay.fr/epr-fr" target="_blank">https://accountsettings.ebay.fr/epr-fr</a>, and so on.</span>
    producer_product_id: Optional[str] = None
    # <span class="tablenote"><b>Note:</b> <b>THIS FIELD IS DEPRECATED AND NO LONGER SUPPORTED.</b> For sellers selling on the eBay France Marketplace, Extended Producer Responsibility ID fields are no longer set at the listing level. Instead, sellers must provide these IDs for each applicable category in their My eBay accounts. The URL will be based on the seller's home/registration site, and will use this pattern: https://accountsettings./epr-fr. Sellers based in the US will use <a href="https://accountsettings.ebay.com/epr-fr" target="_blank">https://accountsettings.ebay.com/epr-fr</a>, sellers based in France will use <a href="https://accountsettings.ebay.fr/epr-fr" target="_blank">https://accountsettings.ebay.fr/epr-fr</a>, and so on.</span>
    product_documentation_id: Optional[str] = None
    # <span class="tablenote"><b>Note:</b> <b>THIS FIELD IS DEPRECATED AND NO LONGER SUPPORTED.</b> For sellers selling on the eBay France Marketplace, Extended Producer Responsibility ID fields are no longer set at the listing level. Instead, sellers must provide these IDs for each applicable category in their My eBay accounts. The URL will be based on the seller's home/registration site, and will use this pattern: https://accountsettings./epr-fr. Sellers based in the US will use <a href="https://accountsettings.ebay.com/epr-fr" target="_blank">https://accountsettings.ebay.com/epr-fr</a>, sellers based in France will use <a href="https://accountsettings.ebay.fr/epr-fr" target="_blank">https://accountsettings.ebay.fr/epr-fr</a>, and so on.</span>
    product_package_id: Optional[str] = None
    # <span class="tablenote"><b>Note:</b> <b>THIS FIELD IS DEPRECATED AND NO LONGER SUPPORTED.</b> For sellers selling on the eBay France Marketplace, Extended Producer Responsibility ID fields are no longer set at the listing level. Instead, sellers must provide these IDs for each applicable category in their My eBay accounts. The URL will be based on the seller's home/registration site, and will use this pattern: https://accountsettings./epr-fr. Sellers based in the US will use <a href="https://accountsettings.ebay.com/epr-fr" target="_blank">https://accountsettings.ebay.com/epr-fr</a>, sellers based in France will use <a href="https://accountsettings.ebay.fr/epr-fr" target="_blank">https://accountsettings.ebay.fr/epr-fr</a>, and so on.</span>
    shipment_package_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ExtendedProducerResponsibility:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ExtendedProducerResponsibility
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ExtendedProducerResponsibility()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount

        from .amount import Amount

        fields: dict[str, Callable[[Any], None]] = {
            "ecoParticipationFee": lambda n : setattr(self, 'eco_participation_fee', n.get_object_value(Amount)),
            "producerProductId": lambda n : setattr(self, 'producer_product_id', n.get_str_value()),
            "productDocumentationId": lambda n : setattr(self, 'product_documentation_id', n.get_str_value()),
            "productPackageId": lambda n : setattr(self, 'product_package_id', n.get_str_value()),
            "shipmentPackageId": lambda n : setattr(self, 'shipment_package_id', n.get_str_value()),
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
        writer.write_object_value("ecoParticipationFee", self.eco_participation_fee)
        writer.write_str_value("producerProductId", self.producer_product_id)
        writer.write_str_value("productDocumentationId", self.product_documentation_id)
        writer.write_str_value("productPackageId", self.product_package_id)
        writer.write_str_value("shipmentPackageId", self.shipment_package_id)
        writer.write_additional_data_value(self.additional_data)
    

