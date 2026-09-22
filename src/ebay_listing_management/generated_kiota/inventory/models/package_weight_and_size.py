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
    from .dimension import Dimension
    from .package_type_enum import PackageTypeEnum
    from .weight import Weight

@dataclass
class PackageWeightAndSize(AdditionalDataHolder, Parsable):
    """
    This type is used to indicate the package type, weight, and dimensions of the shipping package. Package weight and dimensions are required when calculated shipping rates are used, and weight alone is required when flat-rate shipping is used, but with a weight surcharge. See the <a href="https://pages.ebay.com/help/pay/calculated-shipping.html " target="_blank">Calculated shipping</a> help page for more information on calculated shipping.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to indicate the length, width, and height of the shipping package that will be used to ship the inventory item. The dimensions of a shipping package are needed when calculated shipping is used.<br><br>This container will be returned if package dimensions are set for the inventory item.
    dimensions: Optional[Dimension] = None
    # This enumeration value indicates the type of shipping package used to ship the inventory item. The supported values for this field can be found in the <a href="/develop/api/sell/inventory_api#sell-inventory_api-inventory_item-bulkcreateorreplaceinventoryitem.packagetypeenum" target="_blank">PackageTypeEnum</a> type.<br><br>This field will be returned if the package type is set for the inventory item.<br><br><span class="tablenote"> <strong>Note:</strong> You can use the <a href="/Devzone/XML/docs/Reference/eBay/GeteBayDetails.html#Response.ShippingPackageDetails" target="_blank">GeteBayDetails</a> Trading API call to retrieve a list of supported package types for a specific marketplace.</span>
    package_type: Optional[PackageTypeEnum] = None
    # A value of <code>true</code> indicates that the package is irregular and cannot go through the stamping machine at the shipping service office. This field applies to calculated shipping only. Irregular packages require special or fragile handling.
    shipping_irregular: Optional[bool] = None
    # This container is used to specify the weight of the shipping package that will be used to ship the inventory item. The weight of a shipping package are needed when calculated shipping is used, or if flat-rate shipping rates are used, but with a weight surcharge.<br><br>This field will be returned if package weight is set for the inventory item.
    weight: Optional[Weight] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PackageWeightAndSize:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PackageWeightAndSize
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PackageWeightAndSize()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .dimension import Dimension
        from .package_type_enum import PackageTypeEnum
        from .weight import Weight

        from .dimension import Dimension
        from .package_type_enum import PackageTypeEnum
        from .weight import Weight

        fields: dict[str, Callable[[Any], None]] = {
            "dimensions": lambda n : setattr(self, 'dimensions', n.get_object_value(Dimension)),
            "packageType": lambda n : setattr(self, 'package_type', n.get_enum_value(PackageTypeEnum)),
            "shippingIrregular": lambda n : setattr(self, 'shipping_irregular', n.get_bool_value()),
            "weight": lambda n : setattr(self, 'weight', n.get_object_value(Weight)),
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
        writer.write_object_value("dimensions", self.dimensions)
        writer.write_enum_value("packageType", self.package_type)
        writer.write_bool_value("shippingIrregular", self.shipping_irregular)
        writer.write_object_value("weight", self.weight)
        writer.write_additional_data_value(self.additional_data)
    

