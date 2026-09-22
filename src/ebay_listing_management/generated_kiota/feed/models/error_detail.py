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
    from .error_parameter import ErrorParameter

@dataclass
class ErrorDetail(AdditionalDataHolder, Parsable):
    """
    An instance of an error or warning as defined by the COS/ETS error handling standard.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The error's type, with allowed values APPLICATION, BUSINESS, or REQUEST
    category: Optional[str] = None
    # The domain your service/application is in
    domain: Optional[str] = None
    # uniquely identifying the error within its Domain.
    error_id: Optional[int] = None
    # Identifies specific request elements associated with the error, if any. inputRefId's response is format specific. For XML, use XPath notation. For JSON, use JSONPath notation.
    input_ref_ids: Optional[list[str]] = None
    # An expanded version of message that SHOULD be limited to about 100-200 characters.
    long_message: Optional[str] = None
    # A device agnostic message that is end user and app developer friendly. It should explain what the error or warning is, and how it can be fixed (in a general sense). The value MUST be limited to 50 or fewer characters. If applicable, it must also be localized in the end user's requested locale. Refer to Section 6, Error Message Content and Localization.
    message: Optional[str] = None
    # Identifies specific response elements associated with the error, if any. Path format is the same as inputRefId.
    output_ref_ids: Optional[list[str]] = None
    # Used to specify information relevant to the end user/client.
    parameters: Optional[list[ErrorParameter]] = None
    # Name of the subsystem or subdivision of the domain
    subdomain: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ErrorDetail:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ErrorDetail
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ErrorDetail()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .error_parameter import ErrorParameter

        from .error_parameter import ErrorParameter

        fields: dict[str, Callable[[Any], None]] = {
            "category": lambda n : setattr(self, 'category', n.get_str_value()),
            "domain": lambda n : setattr(self, 'domain', n.get_str_value()),
            "errorId": lambda n : setattr(self, 'error_id', n.get_int_value()),
            "inputRefIds": lambda n : setattr(self, 'input_ref_ids', n.get_collection_of_primitive_values(str)),
            "longMessage": lambda n : setattr(self, 'long_message', n.get_str_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "outputRefIds": lambda n : setattr(self, 'output_ref_ids', n.get_collection_of_primitive_values(str)),
            "parameters": lambda n : setattr(self, 'parameters', n.get_collection_of_object_values(ErrorParameter)),
            "subdomain": lambda n : setattr(self, 'subdomain', n.get_str_value()),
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
        writer.write_str_value("category", self.category)
        writer.write_str_value("domain", self.domain)
        writer.write_int_value("errorId", self.error_id)
        writer.write_collection_of_primitive_values("inputRefIds", self.input_ref_ids)
        writer.write_str_value("longMessage", self.long_message)
        writer.write_str_value("message", self.message)
        writer.write_collection_of_primitive_values("outputRefIds", self.output_ref_ids)
        writer.write_collection_of_object_values("parameters", self.parameters)
        writer.write_str_value("subdomain", self.subdomain)
        writer.write_additional_data_value(self.additional_data)
    

