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
    from .availability_with_all import AvailabilityWithAll
    from .condition_descriptor import ConditionDescriptor
    from .condition_enum import ConditionEnum
    from .locale_enum import LocaleEnum
    from .package_weight_and_size import PackageWeightAndSize
    from .product import Product

@dataclass
class InventoryItemWithSkuLocaleGroupid(AdditionalDataHolder, Parsable):
    """
    This type is used to provide details of a single inventory item.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container is used to specify the quantity of the inventory item that are available for purchase if the item will be shipped to the buyer, and the quantity of the inventory item that are available for In-Store Pickup at one or more of the merchant's physical stores.
    availability: Optional[AvailabilityWithAll] = None
    # This enumeration value indicates the condition of the item. Supported item condition values will vary by eBay site and category.<br><br>Since the condition of an inventory item must be specified before being published in an offer, this field is always returned in the 'Get' calls for SKUs that are part of a published offer. If a SKU is not part of a published offer, this field will only be returned if set for the inventory item.
    condition: Optional[ConditionEnum] = None
    # This string field is used by the seller to more clearly describe the condition of used items, or items that are not 'Brand New', 'New with tags', or 'New in box'. The ConditionDescription field is available for all categories. If the ConditionDescription field is used with an item in a new condition (Condition IDs 1000-1499), eBay will simply ignore this field if included, and eBay will return a warning message to the user. This field should only be used to further clarify the condition of the used item. It should not be used for branding, promotions, shipping, returns, payment or other information unrelated to the condition of the item. Make sure that the condition value, condition description, listing description, and the item's pictures do not contradict one another.<br><br><strong>Maximum length</strong>: 1000
    condition_description: Optional[str] = None
    # This container is used by the seller to provide additional information about the condition of an item in a structured format. Condition descriptors are name-value attributes that can be either closed set or open text.<br><br>For trading card coin listings in applicable categories, sellers must use either <code>LIKE_NEW</code> (2750) or <code>USED_VERY_GOOD</code> (4000) item condition to specify the item as <b>Graded</b> or <b>Ungraded</b>, respectively. Use of either of these conditions requires the seller to use this array to provide one or more applicable Condition Descriptor name-value pairs.<br><br>retrieve all condition descriptor numeric IDs for a category, use the <a href="/develop/api/sell/metadata_api#sell-metadata_api-marketplace-getitemconditionpolicies" target="_blank">getItemConditionPolicies</a> method of the Metadata API.
    condition_descriptors: Optional[list[ConditionDescriptor]] = None
    # This array is returned if the inventory item is associated with any inventory item group(s). The value(s) returned in this array are the unique identifier(s) of the inventory item group(s). This array is not returned if the inventory item is not associated with any inventory item groups.
    group_ids: Optional[list[str]] = None
    # This array is returned if the inventory item is associated with any inventory item group(s). The value(s) returned in this array are the unique identifier(s) of the inventory item's variation in a multiple-variation listing. This array is not returned if the inventory item is not associated with any inventory item groups.
    inventory_item_group_keys: Optional[list[str]] = None
    # This field returns the natural language that was provided in the field values of the request payload (i.e., en_AU, en_GB or de_DE).
    locale: Optional[LocaleEnum] = None
    # This container is used to specify the dimensions and weight of a shipping package.
    package_weight_and_size: Optional[PackageWeightAndSize] = None
    # This container is used in a <strong>createOrReplaceInventoryItem</strong> call to pass in a Global Trade Item Number (GTIN) or a Brand and Manufacturer Part Number (MPN) pair to identify a product to be matched with a product in the eBay catalog. If a match is found in the eBay product catalog, the inventory item is automatically populated with available product details such as a title, a subtitle, a product description, item specifics, and links to stock images for the product.
    product: Optional[Product] = None
    # The seller-defined Stock-Keeping Unit (SKU) of the inventory item. The seller should have a unique SKU value for every product that they sell.
    sku: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryItemWithSkuLocaleGroupid:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryItemWithSkuLocaleGroupid
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryItemWithSkuLocaleGroupid()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .availability_with_all import AvailabilityWithAll
        from .condition_descriptor import ConditionDescriptor
        from .condition_enum import ConditionEnum
        from .locale_enum import LocaleEnum
        from .package_weight_and_size import PackageWeightAndSize
        from .product import Product

        from .availability_with_all import AvailabilityWithAll
        from .condition_descriptor import ConditionDescriptor
        from .condition_enum import ConditionEnum
        from .locale_enum import LocaleEnum
        from .package_weight_and_size import PackageWeightAndSize
        from .product import Product

        fields: dict[str, Callable[[Any], None]] = {
            "availability": lambda n : setattr(self, 'availability', n.get_object_value(AvailabilityWithAll)),
            "condition": lambda n : setattr(self, 'condition', n.get_enum_value(ConditionEnum)),
            "conditionDescription": lambda n : setattr(self, 'condition_description', n.get_str_value()),
            "conditionDescriptors": lambda n : setattr(self, 'condition_descriptors', n.get_collection_of_object_values(ConditionDescriptor)),
            "groupIds": lambda n : setattr(self, 'group_ids', n.get_collection_of_primitive_values(str)),
            "inventoryItemGroupKeys": lambda n : setattr(self, 'inventory_item_group_keys', n.get_collection_of_primitive_values(str)),
            "locale": lambda n : setattr(self, 'locale', n.get_enum_value(LocaleEnum)),
            "packageWeightAndSize": lambda n : setattr(self, 'package_weight_and_size', n.get_object_value(PackageWeightAndSize)),
            "product": lambda n : setattr(self, 'product', n.get_object_value(Product)),
            "sku": lambda n : setattr(self, 'sku', n.get_str_value()),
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
        writer.write_object_value("availability", self.availability)
        writer.write_enum_value("condition", self.condition)
        writer.write_str_value("conditionDescription", self.condition_description)
        writer.write_collection_of_object_values("conditionDescriptors", self.condition_descriptors)
        writer.write_collection_of_primitive_values("groupIds", self.group_ids)
        writer.write_collection_of_primitive_values("inventoryItemGroupKeys", self.inventory_item_group_keys)
        writer.write_enum_value("locale", self.locale)
        writer.write_object_value("packageWeightAndSize", self.package_weight_and_size)
        writer.write_object_value("product", self.product)
        writer.write_str_value("sku", self.sku)
        writer.write_additional_data_value(self.additional_data)
    

