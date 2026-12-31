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

@dataclass
class StoreCategoryType(AdditionalDataHolder, Parsable):
    """
    This type is used to express details about a customized eBay Store category.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of an eBay Store's custom category. eBay auto-generates this identifier when a seller establishes a custom store category. This category ID should not be confused with an eBay category ID.
    category_id: Optional[str] = None
    # The seller-specified name of the custom category.
    category_name: Optional[str] = None
    # This array is returned to show second and third-level store categories. eBay Stores support up to three category levels.
    children_categories: Optional[list[StoreCategoryType]] = None
    # The level indicates the category level of the category tree.<br><span class="tablenote"><strong>Note:</strong> Three levels of store categories are supported. All categories belonging to the same parent should have the same level.</span>
    level: Optional[int] = None
    # The order in which the custom store category appears in the list of store categories when the eBay store is visited.
    order: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> StoreCategoryType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: StoreCategoryType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return StoreCategoryType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "categoryId": lambda n : setattr(self, 'category_id', n.get_str_value()),
            "categoryName": lambda n : setattr(self, 'category_name', n.get_str_value()),
            "childrenCategories": lambda n : setattr(self, 'children_categories', n.get_collection_of_object_values(StoreCategoryType)),
            "level": lambda n : setattr(self, 'level', n.get_int_value()),
            "order": lambda n : setattr(self, 'order', n.get_int_value()),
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
        writer.write_str_value("categoryId", self.category_id)
        writer.write_str_value("categoryName", self.category_name)
        writer.write_collection_of_object_values("childrenCategories", self.children_categories)
        writer.write_int_value("level", self.level)
        writer.write_int_value("order", self.order)
        writer.write_additional_data_value(self.additional_data)
    

