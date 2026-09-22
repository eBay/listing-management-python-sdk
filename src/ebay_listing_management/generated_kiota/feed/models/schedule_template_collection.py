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
    from .schedule_template_response import ScheduleTemplateResponse

@dataclass
class ScheduleTemplateCollection(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for a paginated result set of schedule templates. The response consists of 0 or more sequenced <em> pages</em> where each page has 0 or more items.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The path to the call URI that produced the current page of results.
    href: Optional[str] = None
    # The value of the <strong>limit</strong> parameter submitted in the request, which is the maximum number of schedule templates to return per page, from the result set. A result set is the complete set of schedule templates returned by the method. <p> <span class="tablenote"><strong>Note:</strong> Though this parameter is not required to be submitted in the request, the parameter defaults to 10 if omitted.</span></p><p> <span class="tablenote"><strong>Note:</strong> If this is the last or only page of the result set, the page may contain fewer tasks than the <strong>limit</strong> value. To determine the number of pages in a result set, divide the total value (total number of tasks matching input criteria) by this limit value, and then round up to the next integer. For example, if the <strong>total</strong> value was <code>120</code> (120 total tasks) and the <strong>limit</strong> value was <code>50</code> (show 50 tasks per page), the total number of pages in the result set is three, so the seller would have to make three separate <strong>getScheduleTemplates</strong> calls to view all tasks matching the input criteria.</span></p>
    limit: Optional[int] = None
    # The path to the call URI for the next page of results. This value is returned if there is an additional page of results to return from the result set.
    next: Optional[str] = None
    # The number of results skipped in the result set before listing the first returned result. This value can be set in the request with the <strong>offset</strong> query parameter. <p class="tablenote"><strong>Note: </strong>The items in a paginated result set use a zero-based list where the first item in the list has an offset of <code>0</code>.</p>
    offset: Optional[int] = None
    # The path to the call URI for the previous page of results. This is returned if there is a previous page of results from the result set.
    prev: Optional[str] = None
    # An array of the schedule templates on this page. An empty array is returned if the filter criteria excludes all tasks.
    schedule_templates: Optional[list[ScheduleTemplateResponse]] = None
    # The total number of schedule templates that match the input criteria.
    total: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ScheduleTemplateCollection:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ScheduleTemplateCollection
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ScheduleTemplateCollection()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .schedule_template_response import ScheduleTemplateResponse

        from .schedule_template_response import ScheduleTemplateResponse

        fields: dict[str, Callable[[Any], None]] = {
            "href": lambda n : setattr(self, 'href', n.get_str_value()),
            "limit": lambda n : setattr(self, 'limit', n.get_int_value()),
            "next": lambda n : setattr(self, 'next', n.get_str_value()),
            "offset": lambda n : setattr(self, 'offset', n.get_int_value()),
            "prev": lambda n : setattr(self, 'prev', n.get_str_value()),
            "scheduleTemplates": lambda n : setattr(self, 'schedule_templates', n.get_collection_of_object_values(ScheduleTemplateResponse)),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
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
        writer.write_str_value("href", self.href)
        writer.write_int_value("limit", self.limit)
        writer.write_str_value("next", self.next)
        writer.write_int_value("offset", self.offset)
        writer.write_str_value("prev", self.prev)
        writer.write_collection_of_object_values("scheduleTemplates", self.schedule_templates)
        writer.write_int_value("total", self.total)
        writer.write_additional_data_value(self.additional_data)
    

