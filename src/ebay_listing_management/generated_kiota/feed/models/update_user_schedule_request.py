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

@dataclass
class UpdateUserScheduleRequest(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for a schedule update to a schedule generated with the Feed API.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The preferred day of the month to trigger the schedule. This field can be used with <strong>preferredTriggerHour</strong> for monthly schedules. The last day of the month is used for numbers larger than the actual number of days in the month. <br /><br />This field is available as specified by the template (<strong>scheduleTemplateId</strong>). The template can specify this field as optional or required and optionally provides a default value. <br /><br /><strong>Minimum: </strong>1<br /><br /><strong>Maximum: </strong>31
    preferred_trigger_day_of_month: Optional[int] = None
    # The preferred day of the week to trigger the schedule. This field can be used with <strong>preferredTriggerHour</strong> for weekly schedules. <br /><br />This field is available as specified by the template (<strong>scheduleTemplateId</strong>). The template can specify this field as optional or required and optionally provides a default value.
    preferred_trigger_day_of_week: Optional[DayOfWeekEnum] = None
    # The preferred two-digit hour of the day to trigger the schedule.<br /><br />This field is available as specified by the template (<strong>scheduleTemplateId</strong>). The template can specify this field as optional or required and optionally provides a default value. <br /><br /><strong>Format:</strong> UTC <code>hhZ</code><br /><br />For example, the following represents 11:00 am UTC: <code>11Z</code><br /><br /><strong>Minimum: </strong><code>00Z</code><br /><br /><strong>Maximum:</strong> <code>23Z</code>
    preferred_trigger_hour: Optional[str] = None
    # The timestamp on which the schedule (report generation) ends. After this date, the schedule status becomes <code>INACTIVE</code>. <br /><br />Use this field, if available, to end the schedule in the future. This value must be later than <strong>scheduleStartDate</strong> (if supplied). This field is available as specified by the template (<strong>scheduleTemplateId</strong>). The template can specify this field as optional or required and optionally provides a default value.<br /><br /><strong>Format:</strong> UTC <code>yyyy-MM-dd<strong>T</strong>HH<strong>Z</strong></code><br /><br />For example, the following represents UTC October 10, 2021 at 10:00 AM:<br /><code> 2021-10-10T10Z</code>
    schedule_end_date: Optional[str] = None
    # The schedule name assigned by the user for the created schedule.
    schedule_name: Optional[str] = None
    # The timestamp to start generating the report. After this timestamp, the schedule status becomes active until either the <strong>scheduleEndDate</strong> occurs or the <strong>scheduleTemplateId</strong> becomes inactive. <br /><br />Use this field, if available, to start the schedule in the future but before the <strong>scheduleEndDate</strong> (if supplied). This field is available as specified by the template <strong>(scheduleTemplateId)</strong>.  The template can specify this field as optional or required and optionally provides a default value.<br /><br /><strong>Format:</strong> UTC <code>yyyy-MM-dd<strong>T</strong>HH<strong>Z</strong></code><br /><br />For example, the following represents a schedule start date of UTC October 01, 2020 at 12:00 PM:<br /><code> 2020-01-01T12Z</code>
    schedule_start_date: Optional[str] = None
    # The schema version of a schedule.
    schema_version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateUserScheduleRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateUserScheduleRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateUserScheduleRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .day_of_week_enum import DayOfWeekEnum

        from .day_of_week_enum import DayOfWeekEnum

        fields: dict[str, Callable[[Any], None]] = {
            "preferredTriggerDayOfMonth": lambda n : setattr(self, 'preferred_trigger_day_of_month', n.get_int_value()),
            "preferredTriggerDayOfWeek": lambda n : setattr(self, 'preferred_trigger_day_of_week', n.get_enum_value(DayOfWeekEnum)),
            "preferredTriggerHour": lambda n : setattr(self, 'preferred_trigger_hour', n.get_str_value()),
            "scheduleEndDate": lambda n : setattr(self, 'schedule_end_date', n.get_str_value()),
            "scheduleName": lambda n : setattr(self, 'schedule_name', n.get_str_value()),
            "scheduleStartDate": lambda n : setattr(self, 'schedule_start_date', n.get_str_value()),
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
        writer.write_int_value("preferredTriggerDayOfMonth", self.preferred_trigger_day_of_month)
        writer.write_enum_value("preferredTriggerDayOfWeek", self.preferred_trigger_day_of_week)
        writer.write_str_value("preferredTriggerHour", self.preferred_trigger_hour)
        writer.write_str_value("scheduleEndDate", self.schedule_end_date)
        writer.write_str_value("scheduleName", self.schedule_name)
        writer.write_str_value("scheduleStartDate", self.schedule_start_date)
        writer.write_str_value("schemaVersion", self.schema_version)
        writer.write_additional_data_value(self.additional_data)
    

