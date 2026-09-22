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
    from .document_type_enum import DocumentTypeEnum
    from .language_enum import LanguageEnum

@dataclass
class CreateDocumentFromUrlRequest(AdditionalDataHolder, Parsable):
    """
    This type contains the metadata used to create the document ID when creating a document using a URL.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The type of the document being created. For example, a <code>USER_GUIDE_OR_MANUAL</code> or a <code>SAFETY_DATA_SHEET</code>.
    document_type: Optional[DocumentTypeEnum] = None
    # The URL of the document being created.<br><br>The document referenced by the URL must be a .pdf, .png, .jpg, or .jpeg file, and must be no larger than 10 MB.
    document_url: Optional[str] = None
    # This array shows the language(s) used in the document.
    languages: Optional[list[LanguageEnum]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateDocumentFromUrlRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateDocumentFromUrlRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateDocumentFromUrlRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .document_type_enum import DocumentTypeEnum
        from .language_enum import LanguageEnum

        from .document_type_enum import DocumentTypeEnum
        from .language_enum import LanguageEnum

        fields: dict[str, Callable[[Any], None]] = {
            "documentType": lambda n : setattr(self, 'document_type', n.get_enum_value(DocumentTypeEnum)),
            "documentUrl": lambda n : setattr(self, 'document_url', n.get_str_value()),
            "languages": lambda n : setattr(self, 'languages', n.get_collection_of_enum_values(LanguageEnum)),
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
        writer.write_enum_value("documentType", self.document_type)
        writer.write_str_value("documentUrl", self.document_url)
        writer.write_collection_of_enum_values("languages", self.languages)
        writer.write_additional_data_value(self.additional_data)
    

