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
    from .day_of_week_enum import DayOfWeekEnum
    from .status_enum import StatusEnum
    from .status_reason_enum import StatusReasonEnum

@dataclass
class UserScheduleResponse(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for a paginated result set of available schedules. The response consists of 0 or more sequenced <em> pages</em> where each page has 0 or more items.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The creation date of the schedule in hours based on the 24&#8209;hour Coordinated Universal Time (UTC) clock.
    creation_date: Optional[str] = None
    # The <strong>feedType</strong> associated with the schedule.
    feed_type: Optional[str] = None
    # The date the schedule was last modified.
    last_modified_date: Optional[str] = None
    # The preferred day of the month to trigger the schedule. This field can be used with <strong>preferredTriggerHour</strong> for monthly schedules. The last day of the month is used for numbers larger than the number of days in the month.
    preferred_trigger_day_of_month: Optional[int] = None
    # The preferred day of the week to trigger the schedule. This field can be used with <strong>preferredTriggerHour</strong> for weekly schedules.
    preferred_trigger_day_of_week: Optional[DayOfWeekEnum] = None
    # The preferred two-digit hour of the day to trigger the schedule. <br /><br /><strong>Format:</strong> UTC <code>hhZ</code><br /><br />For example, the following represents 11:00 am UTC: <code>11Z</code>
    preferred_trigger_hour: Optional[str] = None
    # The timestamp on which the report generation (subscription) ends. After this date, the schedule status becomes <code>INACTIVE</code>.
    schedule_end_date: Optional[str] = None
    # The ID of the schedule. This ID is generated when the schedule was created by the <strong>createSchedule</strong> method.
    schedule_id: Optional[str] = None
    # The schedule name assigned by the user for the created schedule. Users assign this name for their reference.
    schedule_name: Optional[str] = None
    # The timestamp that indicates the start of the report generation.
    schedule_start_date: Optional[str] = None
    # The ID of the template used to create this schedule.
    schedule_template_id: Optional[str] = None
    # The schema version of the <strong>feedType</strong> for the schedule.
    schema_version: Optional[str] = None
    # The enumeration value that indicates the state of the schedule.
    status: Optional[StatusEnum] = None
    # The reason the schedule is inactive.
    status_reason: Optional[StatusReasonEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UserScheduleResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UserScheduleResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UserScheduleResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .day_of_week_enum import DayOfWeekEnum
        from .status_enum import StatusEnum
        from .status_reason_enum import StatusReasonEnum

        from .day_of_week_enum import DayOfWeekEnum
        from .status_enum import StatusEnum
        from .status_reason_enum import StatusReasonEnum

        fields: dict[str, Callable[[Any], None]] = {
            "creationDate": lambda n : setattr(self, 'creation_date', n.get_str_value()),
            "feedType": lambda n : setattr(self, 'feed_type', n.get_str_value()),
            "lastModifiedDate": lambda n : setattr(self, 'last_modified_date', n.get_str_value()),
            "preferredTriggerDayOfMonth": lambda n : setattr(self, 'preferred_trigger_day_of_month', n.get_int_value()),
            "preferredTriggerDayOfWeek": lambda n : setattr(self, 'preferred_trigger_day_of_week', n.get_enum_value(DayOfWeekEnum)),
            "preferredTriggerHour": lambda n : setattr(self, 'preferred_trigger_hour', n.get_str_value()),
            "scheduleEndDate": lambda n : setattr(self, 'schedule_end_date', n.get_str_value()),
            "scheduleId": lambda n : setattr(self, 'schedule_id', n.get_str_value()),
            "scheduleName": lambda n : setattr(self, 'schedule_name', n.get_str_value()),
            "scheduleStartDate": lambda n : setattr(self, 'schedule_start_date', n.get_str_value()),
            "scheduleTemplateId": lambda n : setattr(self, 'schedule_template_id', n.get_str_value()),
            "schemaVersion": lambda n : setattr(self, 'schema_version', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(StatusEnum)),
            "statusReason": lambda n : setattr(self, 'status_reason', n.get_enum_value(StatusReasonEnum)),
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
        writer.write_str_value("creationDate", self.creation_date)
        writer.write_str_value("feedType", self.feed_type)
        writer.write_str_value("lastModifiedDate", self.last_modified_date)
        writer.write_int_value("preferredTriggerDayOfMonth", self.preferred_trigger_day_of_month)
        writer.write_enum_value("preferredTriggerDayOfWeek", self.preferred_trigger_day_of_week)
        writer.write_str_value("preferredTriggerHour", self.preferred_trigger_hour)
        writer.write_str_value("scheduleEndDate", self.schedule_end_date)
        writer.write_str_value("scheduleId", self.schedule_id)
        writer.write_str_value("scheduleName", self.schedule_name)
        writer.write_str_value("scheduleStartDate", self.schedule_start_date)
        writer.write_str_value("scheduleTemplateId", self.schedule_template_id)
        writer.write_str_value("schemaVersion", self.schema_version)
        writer.write_enum_value("status", self.status)
        writer.write_enum_value("statusReason", self.status_reason)
        writer.write_additional_data_value(self.additional_data)
    

