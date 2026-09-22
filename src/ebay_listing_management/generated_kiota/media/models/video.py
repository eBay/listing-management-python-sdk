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
    from .image import Image
    from .moderation import Moderation
    from .play import Play
    from .video_status_enum import VideoStatusEnum

@dataclass
class Video(AdditionalDataHolder, Parsable):
    """
    A response field that retrieves all the metadata for the video, including its <strong>title</strong>, <strong>classification</strong>, <strong>size</strong>, <strong>description</strong>, <strong>status</strong>, <strong>status message</strong> (if any), and <strong>expiration date</strong>.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The intended use for this video content. Currently, videos can only be added and associated with eBay listings, so the only supported value is <code>ITEM</code>. This array is always returned.
    classification: Optional[list[Classification]] = None
    # The description of the video. The video description is an optional field that can be set using the <a href=" /develop/api/sell/media_api#sell-media_api-video-createvideo">createVideo</a> method.
    description: Optional[str] = None
    # The date and time when an unused video will expire and be removed from the eBay Video Services server, in Coordinated Universal Time (UTC).<br><br>As long as a video is being used in an active listing, that video will remain on the server and be accessible. If a video is not being used on an active listing, its expiration date is automatically set to 30 days after the video's initial upload.
    expiration_date: Optional[str] = None
    # The video moderation information that is returned if a video is blocked by moderators.<br /><br /><span class="tablenote"><span style="color:#478415"><strong>Tip:</strong></span> See <a href="https://www.ebay.com/help/selling/listings/creating-managing-listings/add-video-to-listing?id=5272#section2" target="_blank">Video moderation and restrictions</a> in the eBay Seller Center for details about video moderation.</span><br /><br />If the video status is <code>BLOCKED</code>, ensure that the video complies with eBay's video formatting and content guidelines. Afterwards, begin the video creation and upload procedure anew using the <strong>createVideo</strong> and <strong>uploadVideo</strong> methods.
    moderation: Optional[Moderation] = None
    # The playlist created for the uploaded video, which provides the streaming video URLs to play the video. The supported streaming video protocols are DASH (Dynamic Adaptive Streaming over HTTP) and HLS (HTTP Live Streaming). The playlist will only be generated if a video is successfully uploaded with a status of <code>LIVE</code>.
    play_lists: Optional[list[Play]] = None
    # The size, in bytes, of the video content. This field is always returned.
    size: Optional[int] = None
    # The status of the current video resource.
    status: Optional[VideoStatusEnum] = None
    # The <strong>statusMessage</strong> field contains additional information on the status. For example, information on why processing might have failed or if the video was blocked.
    status_message: Optional[str] = None
    # The URL of the thumbnail image of the video. The thumbnail image's URL must be an eBayPictureURL (EPS URL).
    thumbnail: Optional[Image] = None
    # The title of the video. This field is always returned.
    title: Optional[str] = None
    # The unique ID of the video.
    video_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Video:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Video
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Video()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .classification import Classification
        from .image import Image
        from .moderation import Moderation
        from .play import Play
        from .video_status_enum import VideoStatusEnum

        from .classification import Classification
        from .image import Image
        from .moderation import Moderation
        from .play import Play
        from .video_status_enum import VideoStatusEnum

        fields: dict[str, Callable[[Any], None]] = {
            "classification": lambda n : setattr(self, 'classification', n.get_collection_of_enum_values(Classification)),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "expirationDate": lambda n : setattr(self, 'expiration_date', n.get_str_value()),
            "moderation": lambda n : setattr(self, 'moderation', n.get_object_value(Moderation)),
            "playLists": lambda n : setattr(self, 'play_lists', n.get_collection_of_object_values(Play)),
            "size": lambda n : setattr(self, 'size', n.get_int_value()),
            "status": lambda n : setattr(self, 'status', n.get_enum_value(VideoStatusEnum)),
            "statusMessage": lambda n : setattr(self, 'status_message', n.get_str_value()),
            "thumbnail": lambda n : setattr(self, 'thumbnail', n.get_object_value(Image)),
            "title": lambda n : setattr(self, 'title', n.get_str_value()),
            "videoId": lambda n : setattr(self, 'video_id', n.get_str_value()),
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
        writer.write_str_value("expirationDate", self.expiration_date)
        writer.write_object_value("moderation", self.moderation)
        writer.write_collection_of_object_values("playLists", self.play_lists)
        writer.write_int_value("size", self.size)
        writer.write_enum_value("status", self.status)
        writer.write_str_value("statusMessage", self.status_message)
        writer.write_object_value("thumbnail", self.thumbnail)
        writer.write_str_value("title", self.title)
        writer.write_str_value("videoId", self.video_id)
        writer.write_additional_data_value(self.additional_data)
    

