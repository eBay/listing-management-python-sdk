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
    from .customer_service_metric_type_enum import CustomerServiceMetricTypeEnum
    from .marketplace_id_enum import MarketplaceIdEnum
    from .shipping_region_type_enum import ShippingRegionTypeEnum

@dataclass
class CustomerServiceMetricsFilterCriteria(AdditionalDataHolder, Parsable):
    """
    A complex data type that filters data for report creation. See <strong>CustomerServiceMetricsFilterCriteria</strong> for fields and descriptions.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # An enumeration value that specifies the customer service metric that eBay tracks to measure seller performance.
    customer_service_metric_type: Optional[CustomerServiceMetricTypeEnum] = None
    # An enumeration value that specifies the eBay marketplace where the evaluation occurs.
    evaluation_marketplace_id: Optional[MarketplaceIdEnum] = None
    # A list of listing category IDs on which the service metric is measured. A seller can use one or more L1 (top-level) eBay categories to get metrics specific to those L1 categories. The Category IDs for each L1 category are required. Category ID values for L1 categories can be retrieved using the Taxonomy API.<p> <span class="tablenote"><strong>Note: </strong>Pass this attribute to narrow down your filter results for the <code>ITEM_NOT_AS_DESCRIBED</code> <strong>customerServiceMetricType</strong>.</span></p> <p>Supported categories include:</p><p><code>primary(L1) category Id</code></p>
    listing_categories: Optional[list[str]] = None
    # A list of shipping region enumeration values on which the service metric is measured. This comma delimited array allows the seller to customize the report to focus on domestic or international shipping. <p> <span class="tablenote"><strong>Note: </strong>Pass this attribute to narrow down your filter results for the <code>ITEM_NOT_RECEIVED</code> customerServiceMetricType.</span></p> <p>Supported categories include:</p><p><code>primary(L1) category Id</code></p>
    shipping_regions: Optional[list[ShippingRegionTypeEnum]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CustomerServiceMetricsFilterCriteria:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CustomerServiceMetricsFilterCriteria
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CustomerServiceMetricsFilterCriteria()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .customer_service_metric_type_enum import CustomerServiceMetricTypeEnum
        from .marketplace_id_enum import MarketplaceIdEnum
        from .shipping_region_type_enum import ShippingRegionTypeEnum

        from .customer_service_metric_type_enum import CustomerServiceMetricTypeEnum
        from .marketplace_id_enum import MarketplaceIdEnum
        from .shipping_region_type_enum import ShippingRegionTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "customerServiceMetricType": lambda n : setattr(self, 'customer_service_metric_type', n.get_enum_value(CustomerServiceMetricTypeEnum)),
            "evaluationMarketplaceId": lambda n : setattr(self, 'evaluation_marketplace_id', n.get_enum_value(MarketplaceIdEnum)),
            "listingCategories": lambda n : setattr(self, 'listing_categories', n.get_collection_of_primitive_values(str)),
            "shippingRegions": lambda n : setattr(self, 'shipping_regions', n.get_collection_of_enum_values(ShippingRegionTypeEnum)),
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
        writer.write_enum_value("customerServiceMetricType", self.customer_service_metric_type)
        writer.write_enum_value("evaluationMarketplaceId", self.evaluation_marketplace_id)
        writer.write_collection_of_primitive_values("listingCategories", self.listing_categories)
        writer.write_collection_of_enum_values("shippingRegions", self.shipping_regions)
        writer.write_additional_data_value(self.additional_data)
    

