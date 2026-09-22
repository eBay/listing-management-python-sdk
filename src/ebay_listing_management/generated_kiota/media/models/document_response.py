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
    from .document_metadata import DocumentMetadata
    from .document_status_enum import DocumentStatusEnum
    from .document_type_enum import DocumentTypeEnum
    from .language_enum import LanguageEnum

@dataclass
class DocumentResponse(AdditionalDataHolder, Parsable):
    """
    This type provides information returned about a created document ID, which may or may not have been uploaded.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The unique ID of the document.
    document_id: Optional[str] = None
    # This container provides the name, size, and type of the specified file.
    document_metadata: Optional[DocumentMetadata] = None
    # The status of the document resource.<br><br>Once a document has been uploaded using the <strong>uploadDocument</strong> method, the <strong>documentStatus</strong> will be <code>SUBMITTED</code>. The document will then either be accepted or rejected. Only documents with the status of <code>ACCEPTED</code> are available to be added to a listing.
    document_status: Optional[DocumentStatusEnum] = None
    # The type of the document uploaded. For example, <code>USER_GUIDE_OR_MANUAL</code>.
    document_type: Optional[DocumentTypeEnum] = None
    # This array shows the language(s) used in the document.
    languages: Optional[list[LanguageEnum]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DocumentResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DocumentResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DocumentResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .document_metadata import DocumentMetadata
        from .document_status_enum import DocumentStatusEnum
        from .document_type_enum import DocumentTypeEnum
        from .language_enum import LanguageEnum

        from .document_metadata import DocumentMetadata
        from .document_status_enum import DocumentStatusEnum
        from .document_type_enum import DocumentTypeEnum
        from .language_enum import LanguageEnum

        fields: dict[str, Callable[[Any], None]] = {
            "documentId": lambda n : setattr(self, 'document_id', n.get_str_value()),
            "documentMetadata": lambda n : setattr(self, 'document_metadata', n.get_object_value(DocumentMetadata)),
            "documentStatus": lambda n : setattr(self, 'document_status', n.get_enum_value(DocumentStatusEnum)),
            "documentType": lambda n : setattr(self, 'document_type', n.get_enum_value(DocumentTypeEnum)),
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
        writer.write_str_value("documentId", self.document_id)
        writer.write_object_value("documentMetadata", self.document_metadata)
        writer.write_enum_value("documentStatus", self.document_status)
        writer.write_enum_value("documentType", self.document_type)
        writer.write_collection_of_enum_values("languages", self.languages)
        writer.write_additional_data_value(self.additional_data)
    

