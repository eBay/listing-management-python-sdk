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
    from .same_day_shipping_cut_off_times import SameDayShippingCutOffTimes

@dataclass
class FulfillmentCenterSpecifications(AdditionalDataHolder, Parsable):
    """
    This type is used to provide shipping specification details, such as the weekly cut-off schedule for order handling and cut-off override(s), for a fulfillment center location. 
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # <span class="tablenote"><b>Note:</b> This container only applies to listings with same-day handling.</span><br>This container specifies cut-off time(s) for order handling (and optionally cut-off overrides) at a fulfillment center location.<br><br>For example, if the cut-off time for order handling is <code>14:00</code>, any orders made after this time will be handled on the next available business day.<br><br><span class="tablenote"><b>Note:</b> Shipping cut-off times must be specified if one of the <b>locationTypes</b> of the inventory location is <code>FULFILLMENT_CENTER</code>.</span>
    same_day_shipping_cut_off_times: Optional[SameDayShippingCutOffTimes] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> FulfillmentCenterSpecifications:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: FulfillmentCenterSpecifications
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return FulfillmentCenterSpecifications()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .same_day_shipping_cut_off_times import SameDayShippingCutOffTimes

        from .same_day_shipping_cut_off_times import SameDayShippingCutOffTimes

        fields: dict[str, Callable[[Any], None]] = {
            "sameDayShippingCutOffTimes": lambda n : setattr(self, 'same_day_shipping_cut_off_times', n.get_object_value(SameDayShippingCutOffTimes)),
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
        writer.write_object_value("sameDayShippingCutOffTimes", self.same_day_shipping_cut_off_times)
        writer.write_additional_data_value(self.additional_data)
    

