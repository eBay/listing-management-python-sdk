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
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_user_schedule_request import UpdateUserScheduleRequest

from .update_user_schedule_request import UpdateUserScheduleRequest

@dataclass
class CreateUserScheduleRequest(UpdateUserScheduleRequest, Parsable):
    """
    The type that defines the fields for the <a href="/develop/api/sell/feed_api#sell-feed_api-schedule-createschedule" target="_blank">createSchedule</a> method.
    """
    # The name of the feed type for the created schedule.<br><br> Use the <a href="/develop/api/sell/feed_api#sell-feed_api-schedule-getscheduletemplates" target="_blank">getScheduleTemplates</a> method to retrieve the feed type of a schedule template.<br><br><span class="tablenote"><strong>Note:</strong> Schedules are currently only available for <code>LMS_ORDER_REPORT</code>.</span>
    feed_type: Optional[str] = None
    # The preferred day of the month to trigger the schedule. This field can be used with <strong>preferredTriggerHour</strong> for monthly schedules. The last day of the month is used for numbers larger than the actual number of days in the month. <br /><br />This field is available as specified by the template (<strong>scheduleTemplateId</strong>). The template can specify this field as optional or required and optionally provides a default value.<br /><br /><strong>Minimum: </strong>1<br /><br /><strong>Maximum: </strong>31
    preferred_trigger_day_of_month: Optional[int] = None
    # The preferred day of the week to trigger the schedule. This field can be used with <strong>preferredTriggerHour</strong> for weekly schedules. <br /><br />This field is available as specified by the template (<strong>scheduleTemplateId</strong>). The template can specify this field as optional or required and optionally provides a default value.
    preferred_trigger_day_of_week: Optional[DayOfWeekEnum] = None
    # The preferred two-digit hour of the day to trigger the schedule. <br /><br />This field is available as specified by the template (<strong>scheduleTemplateId</strong>). The template can specify this field as optional or required and optionally provides a default value.<br /><br /><strong>Format:</strong> UTC <code>hhZ</code><br /><br />For example, the following represents 11:00 am UTC: <code>11Z</code>
    preferred_trigger_hour: Optional[str] = None
    # The timestamp on which the report generation (subscription) ends. After this date, the schedule status becomes <code>INACTIVE</code>. <br /><br />Use this field, if available, to end the schedule in the future. This value must be later than <strong>scheduleStartDate</strong> (if supplied). This field is available as specified by the template (<strong>scheduleTemplateId</strong>). The template can specify this field as optional or required and optionally provides a default value.<br /><br /><strong>Format:</strong> UTC <code>yyyy-MM-dd<strong>T</strong>HH<strong>Z</strong></code><br /><br />For example, the following represents UTC October 10, 2021 at 10:00 AM:<br /><code>2021-10-10T10Z</code>
    schedule_end_date: Optional[str] = None
    # The schedule name assigned by the user for the created schedule.
    schedule_name: Optional[str] = None
    # The timestamp to start generating the report. After this timestamp, the schedule status becomes active until either the <strong>scheduleEndDate</strong> occurs or the <strong>scheduleTemplateId</strong> becomes inactive. <br /><br />Use this field, if available, to start the schedule in the future but before the <strong>scheduleEndDate</strong> (if supplied). This field is available as specified by the template <strong>(scheduleTemplateId)</strong>. The template can specify this field as optional or required and optionally provides a default value.<br /><br /><strong>Format:</strong> UTC <code>yyyy-MM-dd<strong>T</strong>HH<strong>Z</strong></code><br /><br />For example, the following represents a schedule start date of UTC October 01, 2020 at 12:00 PM:<br /><code> 2020-01-01T12Z</code>
    schedule_start_date: Optional[str] = None
    # The unique identifier of the template to be used for this schedule. <br><br>Use the <a href="/develop/api/sell/feed_api#sell-feed_api-schedule-getscheduletemplates" target="_blank">getScheduleTemplates</a> method to retrieve the schedule template ID. This method requires a schedule template ID that is <code>ACTIVE</code>.<br><br><span class="tablenote"><strong>Note:</strong> Schedules are currently only available for <code>LMS_ORDER_REPORT</code>.</span>
    schedule_template_id: Optional[str] = None
    # The schema version of a schedule.
    schema_version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateUserScheduleRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateUserScheduleRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateUserScheduleRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_user_schedule_request import UpdateUserScheduleRequest

        from .update_user_schedule_request import UpdateUserScheduleRequest

        fields: dict[str, Callable[[Any], None]] = {
            "feedType": lambda n : setattr(self, 'feed_type', n.get_str_value()),
            "scheduleTemplateId": lambda n : setattr(self, 'schedule_template_id', n.get_str_value()),
        }
        super_fields = super().get_field_deserializers()
        fields.update(super_fields)
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        super().serialize(writer)
        writer.write_str_value("feedType", self.feed_type)
        writer.write_str_value("scheduleTemplateId", self.schedule_template_id)
    

