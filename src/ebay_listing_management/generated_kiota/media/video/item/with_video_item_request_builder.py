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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ...models.error import Error
    from ...models.video import Video
    from .upload.upload_request_builder import UploadRequestBuilder

class WithVideo_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /video/{video_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithVideo_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/video/{video_id}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Video]:
        """
        This method retrieves a video's metadata and content given a specified <strong>video ID</strong>. The method returns the <strong>title</strong>, <strong>size</strong>, <strong>classification</strong>, <strong>description</strong>, <strong>video ID</strong>, <strong>playList</strong>, <strong>status</strong>, <strong>status message</strong> (if any), <strong>expiration  date</strong>, and <strong>thumbnail</strong> image of the retrieved video. <p>The video's <strong>title</strong>, <strong>size</strong>, <strong>classification</strong>, and <strong>description</strong> are set using the <a href="/develop/api/sell/media_api#sell-media_api-video-createvideo" >createVideo</a> method.</p> <p>The video's <strong>playList</strong> contains two URLs that link to instances of the streaming video based on the supported protocol.</p><p>The <strong>status</strong> field contains the current status of the video. After a video upload is successfully completed, the video's <strong>status</strong> will show as <code>PROCESSING</code> until the video reaches one of the terminal states of <code>LIVE</code>, <code>BLOCKED</code> or <code>PROCESSING_FAILED</code>.<p> If a video's processing fails, it could be because the file is corrupted, is too large, or its size doesn't match what was provided in the metadata. Refer to the error messages to determine the cause of the video's failure to upload.</p> <p> The <strong>status message</strong> will indicate why a video was blocked from uploading.</p><p>If a video is not being used on an active listing, its <strong>expiration date</strong> is automatically set to 30 days after the video's initial upload.<p>The video's <strong>thumbnail</strong> image is automatically generated when the video is created.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Video]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "403": Error,
            "404": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.video import Video

        return await self.request_adapter.send_async(request_info, Video, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves a video's metadata and content given a specified <strong>video ID</strong>. The method returns the <strong>title</strong>, <strong>size</strong>, <strong>classification</strong>, <strong>description</strong>, <strong>video ID</strong>, <strong>playList</strong>, <strong>status</strong>, <strong>status message</strong> (if any), <strong>expiration  date</strong>, and <strong>thumbnail</strong> image of the retrieved video. <p>The video's <strong>title</strong>, <strong>size</strong>, <strong>classification</strong>, and <strong>description</strong> are set using the <a href="/develop/api/sell/media_api#sell-media_api-video-createvideo" >createVideo</a> method.</p> <p>The video's <strong>playList</strong> contains two URLs that link to instances of the streaming video based on the supported protocol.</p><p>The <strong>status</strong> field contains the current status of the video. After a video upload is successfully completed, the video's <strong>status</strong> will show as <code>PROCESSING</code> until the video reaches one of the terminal states of <code>LIVE</code>, <code>BLOCKED</code> or <code>PROCESSING_FAILED</code>.<p> If a video's processing fails, it could be because the file is corrupted, is too large, or its size doesn't match what was provided in the metadata. Refer to the error messages to determine the cause of the video's failure to upload.</p> <p> The <strong>status message</strong> will indicate why a video was blocked from uploading.</p><p>If a video is not being used on an active listing, its <strong>expiration date</strong> is automatically set to 30 days after the video's initial upload.<p>The video's <strong>thumbnail</strong> image is automatically generated when the video is created.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithVideo_ItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithVideo_ItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithVideo_ItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def upload(self) -> UploadRequestBuilder:
        """
        The upload property
        """
        from .upload.upload_request_builder import UploadRequestBuilder

        return UploadRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithVideo_ItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

