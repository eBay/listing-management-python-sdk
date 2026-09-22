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
    from .order_filter_criteria import OrderFilterCriteria

@dataclass
class CreateOrderTaskRequest(AdditionalDataHolder, Parsable):
    """
    The type that defines the fields for the <strong>createOrderTask</strong> request.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The feed type associated with the task. The only presently supported value is <code>LMS_ORDER_REPORT</code>.<br><br>See <a href="/api-docs/sell/static/feed/lms-feeds-quick-reference.html#merchant-data-reports-download-feed-types" target="_blank">Report download feed types</a> for more information.
    feed_type: Optional[str] = None
    # The container for the filter fields. This container is used to set the filter criteria for the order report. A seller can set date range filters and/or can retrieve orders in a specific state.
    filter_criteria: Optional[OrderFilterCriteria] = None
    # The schema version of the LMS OrderReport. For the <code>LMS_ORDER_REPORT</code> feed type, see the <a href="/devzone/merchant-data/CallRef/OrderReport.html#OrderReport" target="_blank">OrderReport</a> reference page to see the present schema version. The <strong>schemaVersion</strong> value is the version number shown at the top of the <strong>OrderReport</strong> page. <br /><br /><strong>Restriction: </strong> This value must be 1113 or higher. The OrderReport schema version is updated about every two weeks. All version numbers are odd numbers (even numbers are skipped). For example, the next release version after '1113' is '1115'.
    schema_version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateOrderTaskRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateOrderTaskRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateOrderTaskRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .order_filter_criteria import OrderFilterCriteria

        from .order_filter_criteria import OrderFilterCriteria

        fields: dict[str, Callable[[Any], None]] = {
            "feedType": lambda n : setattr(self, 'feed_type', n.get_str_value()),
            "filterCriteria": lambda n : setattr(self, 'filter_criteria', n.get_object_value(OrderFilterCriteria)),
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
        writer.write_str_value("feedType", self.feed_type)
        writer.write_object_value("filterCriteria", self.filter_criteria)
        writer.write_str_value("schemaVersion", self.schema_version)
        writer.write_additional_data_value(self.additional_data)
    

