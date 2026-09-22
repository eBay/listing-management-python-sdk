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
    from .document import Document
    from .energy_efficiency_label import EnergyEfficiencyLabel
    from .hazmat import Hazmat
    from .manufacturer import Manufacturer
    from .product_safety import ProductSafety
    from .responsible_person import ResponsiblePerson

@dataclass
class Regulatory(AdditionalDataHolder, Parsable):
    """
    Type defining regulatory information that the seller is required to disclose.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container provides a collection of regulatory documents associated with the listing.<br><br>For information on removing one or more files from a listing using the <a href= "/develop/api/sell/inventory_api#sell-inventory_api-offer-updateoffer" target="_blank">updateOffer</a> method, see <a href= "/api-docs/sell/static/inventory/managing-document-media.html#revise" target="_blank">Remove documents from listings.</a> .<br><br><span class="tablenote"><b>Note:</b> As a part of General Product Safety Regulation (GPSR) requirements effective on December 13th, 2024, sellers operating in, or shipping to, EU-based countries or Northern Ireland  are conditionally required to provide regulatory document information in their eBay listings. For more information on GPSR, see <a href = "https://www.ebay.com/sellercenter/resources/general-product-safety-regulation " target="_blank">General Product Safety Regulation (GPSR)</a>.</span>
    documents: Optional[list[Document]] = None
    # This container provides information about the energy efficiency for certain durable goods.<br><br><span class="tablenote"><b>Note:</b> This container can be used to provide European energy efficiency (EEK) information for listings in the <b>Tyres</b> and <b>Appliance</b> categories for sellers in the EU and UK, and <b>Smartphones and Tablets</b> categories for sellers in the US, AU, CA, EU, and UK. If no EEK information is specified through this container, it may be retrieved through a third party vendor. For more information, see <a href="/api-docs/sell/static/inventory/energy-efficiency.html" target="_blank">Energy efficiency information</a>.</span><br><span class="tablenote"><b>Note:</b> Energy efficiency information is not required for all categories. Use the <a href= "/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getregulatorypolicies" target="_blank">getRegulatoryPolicies</a> method of the <b>Metadata API</b> to return metadata on the eBay categories that recommend or require energy efficiency-related fields.</span><br><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><b><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></b></span></span> When providing energy efficiency information on an appliance or smartphones and tablets listing, the energy efficiency <b>rating</b> and <b>range</b> of the item must be specified through the <a href= "develop/api/sell/inventory_api#sell-inventory_api-inventory_item-createorreplaceinventoryitem.product.aspects" target="_blank">aspects</a> field when creating the inventory item record. Use the <a href= "/develop/api/sell/taxonomy_api#sell-taxonomy_api-category_tree-getitemaspectsforcategory" target="_blank">getItemAspectsForCategory</a> method of the Taxonomy API to retrieve applicable rating and range values for a specified category.</p></div>
    energy_efficiency_label: Optional[EnergyEfficiencyLabel] = None
    # This container is used by the seller to provide hazardous material information for the listing.<br><br>The <b>statements</b> element is required to complete the Hazmat section of a listing.<br><br>The following elements are optional:<ul><li><b>pictograms</b></li><li><b>signalWord</b></li><li><b>component</b></li></ul><span class="tablenote"><b>Note:</b> Hazmat information is not required for all categories. Use the <a href= "/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getregulatorypolicies" target="_blank">getRegulatoryPolicies</a> method of the <b>Metadata API</b> to return metadata on the eBay categories that recommend or require Hazmat-related fields.</span>
    hazmat: Optional[Hazmat] = None
    # This container provides information about the manufacturer of the item.<br><br><span class="tablenote"><b>Note:</b> As a part of General Product Safety Regulation (GPSR) requirements effective on December 13th, 2024, sellers operating in, or shipping to, EU-based countries or Northern Ireland are conditionally required to provide regulatory manufacturer information in their eBay listings. Manufacturer information is not required for all categories. Use the <a href= "/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getregulatorypolicies" target="_blank">getRegulatoryPolicies</a> method of the <b>Metadata API</b> to return metadata on the eBay categories that recommend or require manufacturer-related fields. For more information on GPSR, see <a href= "https://www.ebay.com/sellercenter/resources/general-product-safety-regulation" target="_blank">General Product Safety Regulation (GPSR)</a>.</span>
    manufacturer: Optional[Manufacturer] = None
    # This container is used to provide product safety information for the listing. One of the following elements is required to complete the Product Safety section for a listing: <b>pictograms</b> or <b>statements</b>. The <b>component</b> element is optional.<br><br><span class="tablenote"><b>Note:</b> As a part of General Product Safety Regulation (GPSR) requirements effective on December 13th, 2024, sellers operating in, or shipping to, EU-based countries or Northern Ireland are conditionally required to provide regulatory product safety information in their eBay listings. Product safety information is not required for all categories. Use the <a href= "/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getregulatorypolicies" target="_blank">getRegulatoryPolicies</a> method of the <b>Metadata API</b> to return metadata on the eBay categories that recommend or require product safety-related fields. For more information on GPSR, see <a href = "https://www.ebay.com/sellercenter/resources/general-product-safety-regulation " target="_blank">General Product Safety Regulation (GPSR)</a>. </span>
    product_safety: Optional[ProductSafety] = None
    # This field represents the repair index for the listing.<br><br>The repair index identifies the manufacturer's repair score for a product (i.e., how easy is it to repair the product). This field is a floating point value between 0.0 (i.e., difficult to repair) and 10.0 (i.e., easily repaired).<br><br><span class="tablenote"><b>Note:</b> <code>0</code> should not be used as a default value, as it implies the product is not repairable.</span><br>The format for <b>repairScore</b> is limited to one decimal place. For example:<ul><li><code>7.9</code> and <code>0.0</code> are both valid scores</li><li><code>5.645</code> and <code>2.10</code> are both invalid scores</li></ul><br><span class="tablenote"><b>Note:</b> Repair score is not applicable to all categories. Use the <a href="/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getextendedproducerresponsibilitypolicies" target="_blank">getExtendedProducerResponsibilityPolicies</a> method of the <b>Metadata API</b> to see where repair score is applicable.</span>
    repair_score: Optional[float] = None
    # This container provides information about the EU-based Responsible Persons or entities associated with the listing.<br><br>A maximum of 5 EU Responsible Persons are supported.<br><br><span class="tablenote"><b>Note:</b> As a part of General Product Safety Regulation (GPSR) requirements effective on December 13th, 2024, sellers operating in, or shipping to, EU-based countries or Northern Ireland  are conditionally required to provide regulatory Responsible Persons information in their eBay listings. For more information on GPSR, see <a href = "https://www.ebay.com/sellercenter/resources/general-product-safety-regulation " target="_blank">General Product Safety Regulation (GPSR)</a>.</span>
    responsible_persons: Optional[list[ResponsiblePerson]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Regulatory:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Regulatory
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Regulatory()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .document import Document
        from .energy_efficiency_label import EnergyEfficiencyLabel
        from .hazmat import Hazmat
        from .manufacturer import Manufacturer
        from .product_safety import ProductSafety
        from .responsible_person import ResponsiblePerson

        from .document import Document
        from .energy_efficiency_label import EnergyEfficiencyLabel
        from .hazmat import Hazmat
        from .manufacturer import Manufacturer
        from .product_safety import ProductSafety
        from .responsible_person import ResponsiblePerson

        fields: dict[str, Callable[[Any], None]] = {
            "documents": lambda n : setattr(self, 'documents', n.get_collection_of_object_values(Document)),
            "energyEfficiencyLabel": lambda n : setattr(self, 'energy_efficiency_label', n.get_object_value(EnergyEfficiencyLabel)),
            "hazmat": lambda n : setattr(self, 'hazmat', n.get_object_value(Hazmat)),
            "manufacturer": lambda n : setattr(self, 'manufacturer', n.get_object_value(Manufacturer)),
            "productSafety": lambda n : setattr(self, 'product_safety', n.get_object_value(ProductSafety)),
            "repairScore": lambda n : setattr(self, 'repair_score', n.get_float_value()),
            "responsiblePersons": lambda n : setattr(self, 'responsible_persons', n.get_collection_of_object_values(ResponsiblePerson)),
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
        writer.write_collection_of_object_values("documents", self.documents)
        writer.write_object_value("energyEfficiencyLabel", self.energy_efficiency_label)
        writer.write_object_value("hazmat", self.hazmat)
        writer.write_object_value("manufacturer", self.manufacturer)
        writer.write_object_value("productSafety", self.product_safety)
        writer.write_float_value("repairScore", self.repair_score)
        writer.write_collection_of_object_values("responsiblePersons", self.responsible_persons)
        writer.write_additional_data_value(self.additional_data)
    

