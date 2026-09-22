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
    from .inventory_filter_criteria import InventoryFilterCriteria

@dataclass
class CreateInventoryTaskRequest(AdditionalDataHolder, Parsable):
    """
    This type defines inventory-related download task request fields.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The feed type associated with the inventory task you are about to create. Presently, only one feed type is available:<br><ul><li><code>LMS_ACTIVE_INVENTORY_REPORT</code></li></ul>See <a href="/api-docs/sell/static/feed/lms-feeds-quick-reference.html#merchant-data-reports-download-feed-types" target="_blank">Report download feed types</a> for more information.
    feed_type: Optional[str] = None
    # This container allows a seller to create an ActiveInventoryReport for a single listing format.
    filter_criteria: Optional[InventoryFilterCriteria] = None
    # The version number of the inventory task to use for the <strong>feedType</strong>.<br><br><span class="tablenote"><strong>Note:</strong> This field <strong>must</strong> have a value of <code>1.0</code>.</span>
    schema_version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateInventoryTaskRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateInventoryTaskRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateInventoryTaskRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .inventory_filter_criteria import InventoryFilterCriteria

        from .inventory_filter_criteria import InventoryFilterCriteria

        fields: dict[str, Callable[[Any], None]] = {
            "feedType": lambda n : setattr(self, 'feed_type', n.get_str_value()),
            "filterCriteria": lambda n : setattr(self, 'filter_criteria', n.get_object_value(InventoryFilterCriteria)),
            "schemaVersion": lambda n : setattr(self, 'schema_version', n.get_str_value()),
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
        writer.write_str_value("feedType", self.feed_type)
        writer.write_object_value("filterCriteria", self.filter_criteria)
        writer.write_str_value("schemaVersion", self.schema_version)
        writer.write_additional_data_value(self.additional_data)
    

