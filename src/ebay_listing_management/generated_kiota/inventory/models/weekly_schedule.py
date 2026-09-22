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
class WeeklySchedule(AdditionalDataHolder, Parsable):
    """
    This type describes the weekly schedule for cut-off times.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field specifies the cut-off times (in 24-hour format) for the business day(s) specified in the <b>dayOfWeekEnum</b> array.<br><br>Cut-off times default to the time zone of the specified address if the <b>timeZoneId</b> is not provided.<br><br><span class="tablenote"><b>Note:</b> If cut-off hours are not specified for a particular day, the fulfillment center is considered to be on holiday for that day.</span><br><b>Format:</b> <code>00:00</code>
    cut_off_time: Optional[str] = None
    # This comma-separated array defines the days of week for which the specified <b>cutOffTime</b> is used.
    day_of_week_enum: Optional[list[DayOfWeekEnum]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> WeeklySchedule:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: WeeklySchedule
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return WeeklySchedule()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .day_of_week_enum import DayOfWeekEnum

        from .day_of_week_enum import DayOfWeekEnum

        fields: dict[str, Callable[[Any], None]] = {
            "cutOffTime": lambda n : setattr(self, 'cut_off_time', n.get_str_value()),
            "dayOfWeekEnum": lambda n : setattr(self, 'day_of_week_enum', n.get_collection_of_enum_values(DayOfWeekEnum)),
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
        writer.write_str_value("cutOffTime", self.cut_off_time)
        writer.write_collection_of_enum_values("dayOfWeekEnum", self.day_of_week_enum)
        writer.write_additional_data_value(self.additional_data)
    

