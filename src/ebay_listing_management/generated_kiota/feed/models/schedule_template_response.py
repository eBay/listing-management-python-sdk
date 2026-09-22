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
    from .frequency_enum import FrequencyEnum
    from .status_enum import StatusEnum
    from .supported_configuration import SupportedConfiguration

@dataclass
class ScheduleTemplateResponse(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for a paginated result set of available schedule templates. The response consists of 0 or more sequenced <em> pages</em> where each page has 0 or more items.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The feed type of the schedule template. <p> <span class="tablenote"><strong>Note:</strong> When calling <strong>createSchedule</strong> and <strong>updateSchedule</strong> methods, you must match the feed type specified by the schedule template (this <strong>feedType</strong>).</span></p>
    feed_type: Optional[str] = None
    # This field specifies how often the schedule is generated. If set to <code>HALF_HOUR</code> or <code>ONE_HOUR</code>, you cannot set a <strong>preferredTriggerHour</strong> using <strong>createSchedule</strong> or <strong>updateSchedule</strong>.
    frequency: Optional[FrequencyEnum] = None
    # The template name provided by the template.
    name: Optional[str] = None
    # The ID of the template. Use this ID to create a schedule based on the properties of this schedule template.
    schedule_template_id: Optional[str] = None
    # The present status of the template. You cannot create or modify a schedule using a template with an <code>INACTIVE</code> status. 
    status: Optional[StatusEnum] = None
    # An array of the configuration supported by this template.
    supported_configurations: Optional[list[SupportedConfiguration]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ScheduleTemplateResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ScheduleTemplateResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ScheduleTemplateResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .frequency_enum import FrequencyEnum
        from .status_enum import StatusEnum
        from .supported_configuration import SupportedConfiguration

        from .frequency_enum import FrequencyEnum
        from .status_enum import StatusEnum
        from .supported_configuration import SupportedConfiguration

        fields: dict[str, Callable[[Any], None]] = {
            "feedType": lambda n : setattr(self, 'feed_type', n.get_str_value()),
            "frequency": lambda n : setattr(self, 'frequency', n.get_enum_value(FrequencyEnum)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "scheduleTemplateId": lambda n : setattr(self, 'schedule_template_id', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(StatusEnum)),
            "supportedConfigurations": lambda n : setattr(self, 'supported_configurations', n.get_collection_of_object_values(SupportedConfiguration)),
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
        writer.write_enum_value("frequency", self.frequency)
        writer.write_str_value("name", self.name)
        writer.write_str_value("scheduleTemplateId", self.schedule_template_id)
        writer.write_enum_value("status", self.status)
        writer.write_collection_of_object_values("supportedConfigurations", self.supported_configurations)
        writer.write_additional_data_value(self.additional_data)
    

