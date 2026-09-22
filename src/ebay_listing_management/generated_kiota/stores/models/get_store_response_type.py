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
    from .store_logo_type import StoreLogoType

@dataclass
class GetStoreResponseType(AdditionalDataHolder, Parsable):
    """
    The base response type of the getStore call. This response consists of the data describinga seller's eBay store, and includes the eBay Store name, the description of the store, the URL to the eBay Store.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The seller-provided description of the eBay Store.<br><br> <b>Max length: </b>300
    description: Optional[str] = None
    # Indicates the time the store was last opened or reopened.
    last_opened_time: Optional[str] = None
    # This container provides information about a Store logo.
    logo: Optional[StoreLogoType] = None
    # The name of the eBay Store. The name is shown at the top of the Store page.<br><br> <b>Max length: </b>35
    name: Optional[str] = None
    # The complete URL of the user's Store. This field is only ever returned, and does not need to be explicitly set.
    url: Optional[str] = None
    # The URL path of the Store (58 characters maximum). Only if you are using Chinese characters in theName property do you need to use this field, such as if you are opening a Store on the Taiwan site.The reason for this is that the URL path is normally derived from the Store name, but it cannot be derivedfrom the name of the Store if it contains Chinese characters because URLs cannot contain Chinese characters.
    url_path: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetStoreResponseType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetStoreResponseType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetStoreResponseType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .store_logo_type import StoreLogoType

        from .store_logo_type import StoreLogoType

        fields: dict[str, Callable[[Any], None]] = {
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "lastOpenedTime": lambda n : setattr(self, 'last_opened_time', n.get_str_value()),
            "logo": lambda n : setattr(self, 'logo', n.get_object_value(StoreLogoType)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "url": lambda n : setattr(self, 'url', n.get_str_value()),
            "urlPath": lambda n : setattr(self, 'url_path', n.get_str_value()),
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
        writer.write_str_value("description", self.description)
        writer.write_str_value("lastOpenedTime", self.last_opened_time)
        writer.write_object_value("logo", self.logo)
        writer.write_str_value("name", self.name)
        writer.write_str_value("url", self.url)
        writer.write_str_value("urlPath", self.url_path)
        writer.write_additional_data_value(self.additional_data)
    

