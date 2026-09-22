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
    from .get_inventory_item import GetInventoryItem

@dataclass
class BulkGetInventoryItem(AdditionalDataHolder, Parsable):
    """
    This type is used by the base request of the <strong>bulkGetInventoryItem</strong> method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The seller passes in multiple SKU values under this container to retrieve multiple inventory item records. Up to 25 inventory item records can be retrieved at one time.
    requests: Optional[list[GetInventoryItem]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BulkGetInventoryItem:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BulkGetInventoryItem
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BulkGetInventoryItem()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_inventory_item import GetInventoryItem

        from .get_inventory_item import GetInventoryItem

        fields: dict[str, Callable[[Any], None]] = {
            "requests": lambda n : setattr(self, 'requests', n.get_collection_of_object_values(GetInventoryItem)),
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
        writer.write_collection_of_object_values("requests", self.requests)
        writer.write_additional_data_value(self.additional_data)
    

