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
    from .store_task_status_enum import StoreTaskStatusEnum
    from .store_task_type_enum import StoreTaskTypeEnum

@dataclass
class StoreTaskType(AdditionalDataHolder, Parsable):
    """
    This type is used to provide details about the status of the Store Task.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique identifier of an eBay Store async task.
    id: Optional[str] = None
    # The value indicates the status description of the async task, especially in case of failures (reason of failure).It follows the Asynchronous Request Pattern in eBay REST Documentation. More detail please see : https://pages.github.corp.ebay.com/vat/ebay-rest-standards/docs/UniformInterface/ResourceManipulation/AsyncRequestPattern
    message: Optional[str] = None
    # The enumeration value indicates the status of processing for the eBay Store Async Task.It follows the Asynchronous Request Pattern in eBay REST Documentation. More detail please see : 
    status: Optional[StoreTaskStatusEnum] = None
    # The enumeration value indicates the task type.
    type: Optional[StoreTaskTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> StoreTaskType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: StoreTaskType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return StoreTaskType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .store_task_status_enum import StoreTaskStatusEnum
        from .store_task_type_enum import StoreTaskTypeEnum

        from .store_task_status_enum import StoreTaskStatusEnum
        from .store_task_type_enum import StoreTaskTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(StoreTaskStatusEnum)),
            "type": lambda n : setattr(self, 'type', n.get_enum_value(StoreTaskTypeEnum)),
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
        writer.write_str_value("id", self.id)
        writer.write_str_value("message", self.message)
        writer.write_enum_value("status", self.status)
        writer.write_enum_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

