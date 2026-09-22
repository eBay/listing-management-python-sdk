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
    from .overrides import Overrides
    from .weekly_schedule import WeeklySchedule

@dataclass
class SameDayShippingCutOffTimes(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>createInventoryLocation</b> call to specify cut-off time(s) for an inventory location, as well as any overrides for these times.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container can be used to override the existing cut-off time(s), specified in the <b>weeklySchedule</b> container, for a specific date or date range.
    overrides: Optional[list[Overrides]] = None
    # This container is used to specify the weekly schedule for shipping and handling cut-off times. A cut-off time is required for each business day that the fulfillment center operates. Any orders made after the specified <b>cutOffTime</b> on the specified day(s) of the week will be handled on the next day.
    weekly_schedule: Optional[list[WeeklySchedule]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SameDayShippingCutOffTimes:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SameDayShippingCutOffTimes
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SameDayShippingCutOffTimes()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .overrides import Overrides
        from .weekly_schedule import WeeklySchedule

        from .overrides import Overrides
        from .weekly_schedule import WeeklySchedule

        fields: dict[str, Callable[[Any], None]] = {
            "overrides": lambda n : setattr(self, 'overrides', n.get_collection_of_object_values(Overrides)),
            "weeklySchedule": lambda n : setattr(self, 'weekly_schedule', n.get_collection_of_object_values(WeeklySchedule)),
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
        writer.write_collection_of_object_values("overrides", self.overrides)
        writer.write_collection_of_object_values("weeklySchedule", self.weekly_schedule)
        writer.write_additional_data_value(self.additional_data)
    

