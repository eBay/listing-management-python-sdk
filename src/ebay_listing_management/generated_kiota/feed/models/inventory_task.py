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
    from .feed_status_enum import FeedStatusEnum
    from .inventory_filter_criteria import InventoryFilterCriteria
    from .upload_summary import UploadSummary

@dataclass
class InventoryTask(AdditionalDataHolder, Parsable):
    """
    This container is used to return information about a specific inventory task.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The timestamp when the task <strong>status</strong> went into the <code>COMPLETED</code>, <code>COMPLETED_WITH_ERROR</code>, or <code>PARTIALLY_PROCESSED</code> state. This field is only returned if the status is one of the three completed values.
    completion_date: Optional[str] = None
    # The date the task was created.
    creation_date: Optional[str] = None
    # The path to the call URI used to retrieve the task. This field points to the <strong>getInventoryTask</strong> URI.
    detail_href: Optional[str] = None
    # The feed type associated with the inventory task.
    feed_type: Optional[str] = None
    # This container is used to set the filter criteria for the ActiveInventoryReport. A seller can retrieve listings for a specified format.
    filter_criteria: Optional[InventoryFilterCriteria] = None
    # The schema version number associated with the task.
    schema_version: Optional[str] = None
    # The status of the task. Users must wait until status is complete before moving on to the next step (such as uploading/downloading a file).
    status: Optional[FeedStatusEnum] = None
    # The ID of the task. This ID is generated when the task was created by the <strong>createInventoryTask</strong> method.
    task_id: Optional[str] = None
    # This container provides summary information on an upload feed (not applicable for download feed types).
    upload_summary: Optional[UploadSummary] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> InventoryTask:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: InventoryTask
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return InventoryTask()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .feed_status_enum import FeedStatusEnum
        from .inventory_filter_criteria import InventoryFilterCriteria
        from .upload_summary import UploadSummary

        from .feed_status_enum import FeedStatusEnum
        from .inventory_filter_criteria import InventoryFilterCriteria
        from .upload_summary import UploadSummary

        fields: dict[str, Callable[[Any], None]] = {
            "completionDate": lambda n : setattr(self, 'completion_date', n.get_str_value()),
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "detailHref": lambda n : setattr(self, 'detail_href', n.get_str_value()),
            "feedType": lambda n : setattr(self, 'feed_type', n.get_str_value()),
            "filterCriteria": lambda n : setattr(self, 'filter_criteria', n.get_object_value(InventoryFilterCriteria)),
            "schemaVersion": lambda n : setattr(self, 'schema_version', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(FeedStatusEnum)),
            "taskId": lambda n : setattr(self, 'task_id', n.get_str_value()),
            "uploadSummary": lambda n : setattr(self, 'upload_summary', n.get_object_value(UploadSummary)),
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
        writer.write_str_value("completionDate", self.completion_date)
        writer.write_str_value("creationDate", self.creation_date)
        writer.write_str_value("detailHref", self.detail_href)
        writer.write_str_value("feedType", self.feed_type)
        writer.write_object_value("filterCriteria", self.filter_criteria)
        writer.write_str_value("schemaVersion", self.schema_version)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("taskId", self.task_id)
        writer.write_object_value("uploadSummary", self.upload_summary)
        writer.write_additional_data_value(self.additional_data)
    

