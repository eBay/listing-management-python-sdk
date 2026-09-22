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

@dataclass
class ImageResponse(AdditionalDataHolder, Parsable):
    """
    A type that provides an image's details including its URL and expiration.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The date and time when an unused EPS image will expire and be removed from the EPS server, in Coordinated Universal Time (UTC). As long as an EPS image is being used in an active listing, that image will remain on the EPS server and be accessible.
    expiration_date: Optional[str] = None
    # The EPS URL to access the uploaded image. This URL will be used in listing calls to add the image to a listing.
    image_url: Optional[str] = None
    # The EPS URL to access the maximum dimension version of the uploaded image.
    max_dimension_image_url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ImageResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ImageResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ImageResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "expirationDate": lambda n : setattr(self, 'expiration_date', n.get_str_value()),
            "imageUrl": lambda n : setattr(self, 'image_url', n.get_str_value()),
            "maxDimensionImageUrl": lambda n : setattr(self, 'max_dimension_image_url', n.get_str_value()),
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
        writer.write_str_value("expirationDate", self.expiration_date)
        writer.write_str_value("imageUrl", self.image_url)
        writer.write_str_value("maxDimensionImageUrl", self.max_dimension_image_url)
        writer.write_additional_data_value(self.additional_data)
    

