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
    from .classification import Classification

@dataclass
class CreateVideoRequest(AdditionalDataHolder, Parsable):
    """
    The request to create a video, which must contain the video's <strong>title</strong>, <strong>size</strong>, and <strong>classification</strong>. <strong>Description</strong> is an optional field when creating videos.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The intended use for this video content. Currently, videos can only be added and associated with eBay listings, so the only supported value is <code>ITEM</code>.
    classification: Optional[list[Classification]] = None
    # The description of the video.
    description: Optional[str] = None
    # The size, in bytes, of the video content. <br><br><strong>Max:</strong> 157,286,400 bytes
    size: Optional[int] = None
    # The title of the video.
    title: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateVideoRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateVideoRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateVideoRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .classification import Classification

        from .classification import Classification

        fields: dict[str, Callable[[Any], None]] = {
            "classification": lambda n : setattr(self, 'classification', n.get_collection_of_enum_values(Classification)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "size": lambda n : setattr(self, 'size', n.get_int_value()),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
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
        writer.write_collection_of_enum_values("classification", self.classification)
        writer.write_str_value("description", self.description)
        writer.write_int_value("size", self.size)
        writer.write_str_value("title", self.title)
        writer.write_additional_data_value(self.additional_data)
    

