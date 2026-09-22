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
    from .protocol_enum import ProtocolEnum

@dataclass
class Play(AdditionalDataHolder, Parsable):
    """
    The two streaming video URLs available for a successfully uploaded video with a status of <code>LIVE</code>. The supported streaming video protocols are DASH (Dynamic Adaptive Streaming over HTTP) and HLS (HTTP Live Streaming).
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The playable URL for this video.
    play_url: Optional[str] = None
    # The protocol for the video playlist. Supported protocols are DASH (Dynamic Adaptive Streaming over HTTP) and HLS (HTTP Live Streaming).
    protocol: Optional[ProtocolEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Play:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Play
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Play()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .protocol_enum import ProtocolEnum

        from .protocol_enum import ProtocolEnum

        fields: dict[str, Callable[[Any], None]] = {
            "playUrl": lambda n : setattr(self, 'play_url', n.get_str_value()),
            "protocol": lambda n : setattr(self, 'protocol', n.get_enum_value(ProtocolEnum)),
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
        writer.write_str_value("playUrl", self.play_url)
        writer.write_enum_value("protocol", self.protocol)
        writer.write_additional_data_value(self.additional_data)
    

