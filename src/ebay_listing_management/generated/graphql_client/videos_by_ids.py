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

from typing import Annotated, Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import (
    VideoPlaylistProtocolEnum,
    VideoProcessingFailureCategoryEnum,
    VideoRejectReasonEnum,
    VideoStatusEnum,
)


class VideosByIds(BaseModel):
    videos_by_ids: Optional[
        Annotated[
            Union[
                "VideosByIdsVideosByIdsMaxVideoIdsAllowedExceeded",
                "VideosByIdsVideosByIdsVideoList",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="videosByIds")


class VideosByIdsVideosByIdsMaxVideoIdsAllowedExceeded(BaseModel):
    typename__: Literal["MaxVideoIdsAllowedExceeded"] = Field(alias="__typename")
    max_allowed: int = Field(alias="maxAllowed")


class VideosByIdsVideosByIdsVideoList(BaseModel):
    typename__: Literal["VideoList"] = Field(alias="__typename")
    video_list: list[
        Optional[
            Annotated[
                Union[
                    "VideosByIdsVideosByIdsVideoListVideoListReferenceArgumentsNotFound",
                    "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccess",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="videoList")


class VideosByIdsVideosByIdsVideoListVideoListReferenceArgumentsNotFound(BaseModel):
    typename__: Literal["ReferenceArgumentsNotFound"] = Field(alias="__typename")
    argument_names: list[str] = Field(alias="argumentNames")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccess(BaseModel):
    typename__: Literal["VideoByIdSuccess"] = Field(alias="__typename")
    video: "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideo"


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideo(BaseModel):
    video_id: str = Field(alias="videoId")
    description: Optional[str]
    expires_at: str = Field(alias="expiresAt")
    height: Optional[int]
    moderation: Optional[
        "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoModeration"
    ]
    playlists: Optional[
        list["VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoPlaylists"]
    ]
    processing_failure: Optional[
        Annotated[
            Union[
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoCorruptedError",
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoInternalProcessingError",
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoInvalidInputValidationError",
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoInvalidMediaStreamError",
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoModerationFailedError",
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoPlaylistGenerationError",
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoProcessingTimeoutError",
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoSystemResourceError",
                "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoThumbnailGenerationError",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="processingFailure")
    size: str
    status: VideoStatusEnum
    thumbnail: Optional[
        "VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoThumbnail"
    ]
    title: Optional[str]
    video_duration: Optional[str] = Field(alias="videoDuration")
    width: Optional[int]


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoModeration(
    BaseModel
):
    reject_reasons: list[VideoRejectReasonEnum] = Field(alias="rejectReasons")


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoPlaylists(BaseModel):
    play_url: str = Field(alias="playUrl")
    protocol: VideoPlaylistProtocolEnum


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoCorruptedError(
    BaseModel
):
    typename__: Literal["VideoCorruptedError"] = Field(alias="__typename")
    category: VideoProcessingFailureCategoryEnum
    message: str


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoInternalProcessingError(
    BaseModel
):
    typename__: Literal["VideoInternalProcessingError"] = Field(alias="__typename")
    category: VideoProcessingFailureCategoryEnum
    message: str


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoInvalidInputValidationError(
    BaseModel
):
    typename__: Literal["VideoInvalidInputValidationError"] = Field(alias="__typename")
    message: str
    category: VideoProcessingFailureCategoryEnum


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoInvalidMediaStreamError(
    BaseModel
):
    typename__: Literal["VideoInvalidMediaStreamError"] = Field(alias="__typename")
    category: VideoProcessingFailureCategoryEnum
    message: str


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoModerationFailedError(
    BaseModel
):
    typename__: Literal["VideoModerationFailedError"] = Field(alias="__typename")
    message: str
    category: VideoProcessingFailureCategoryEnum


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoPlaylistGenerationError(
    BaseModel
):
    typename__: Literal["VideoPlaylistGenerationError"] = Field(alias="__typename")
    category: VideoProcessingFailureCategoryEnum
    message: str


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoProcessingTimeoutError(
    BaseModel
):
    typename__: Literal["VideoProcessingTimeoutError"] = Field(alias="__typename")
    message: str
    category: VideoProcessingFailureCategoryEnum


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoSystemResourceError(
    BaseModel
):
    typename__: Literal["VideoSystemResourceError"] = Field(alias="__typename")
    category: VideoProcessingFailureCategoryEnum
    message: str


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoProcessingFailureVideoThumbnailGenerationError(
    BaseModel
):
    typename__: Literal["VideoThumbnailGenerationError"] = Field(alias="__typename")
    category: VideoProcessingFailureCategoryEnum
    message: str


class VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideoThumbnail(BaseModel):
    image_url: str = Field(alias="imageUrl")


VideosByIds.model_rebuild()
VideosByIdsVideosByIdsVideoList.model_rebuild()
VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccess.model_rebuild()
VideosByIdsVideosByIdsVideoListVideoListVideoByIdSuccessVideo.model_rebuild()
