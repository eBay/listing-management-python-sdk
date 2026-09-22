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
    from .interval import Interval

@dataclass
class OperatingHours(AdditionalDataHolder, Parsable):
    """
    This type is used to express the regular operating hours of a merchant's store or fulfillment center during the days of the week.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A <strong>dayOfWeekEnum</strong> value is required for each day of the week that the store location has regular operating hours. <br><br>This field is returned if operating hours are defined for the store location.
    day_of_week_enum: Optional[DayOfWeekEnum] = None
    # This container is used to define the opening and closing times of a store location's working day (defined in the <strong>dayOfWeekEnum</strong> field). An <strong>intervals</strong> container is needed for each day of the week that the store location is open. If a store location closes for lunch (or any other period during the day) and then reopens, multiple <strong>open</strong> and <strong>close</strong> pairs are needed <br><br>This container is returned if operating hours are defined for the store location.
    intervals: Optional[list[Interval]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OperatingHours:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OperatingHours
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OperatingHours()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .day_of_week_enum import DayOfWeekEnum
        from .interval import Interval

        from .day_of_week_enum import DayOfWeekEnum
        from .interval import Interval

        fields: dict[str, Callable[[Any], None]] = {
            "dayOfWeekEnum": lambda n : setattr(self, 'day_of_week_enum', n.get_enum_value(DayOfWeekEnum)),
            "intervals": lambda n : setattr(self, 'intervals', n.get_collection_of_object_values(Interval)),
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
        writer.write_enum_value("dayOfWeekEnum", self.day_of_week_enum)
        writer.write_collection_of_object_values("intervals", self.intervals)
        writer.write_additional_data_value(self.additional_data)
    

