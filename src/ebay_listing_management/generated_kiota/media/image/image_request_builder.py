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
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_image_from_file.create_image_from_file_request_builder import Create_image_from_fileRequestBuilder
    from .create_image_from_url.create_image_from_url_request_builder import Create_image_from_urlRequestBuilder
    from .item.with_image_item_request_builder import WithImage_ItemRequestBuilder

class ImageRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /image
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ImageRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/image", path_parameters)
    
    def by_image_id(self,image_id: str) -> WithImage_ItemRequestBuilder:
        """
        Gets an item from the ebay_listing_management.generated_kiota.media.image.item collection
        param image_id: This path parameter is the unique identifier of a created image. Use the value returned in the location header of the method used to create the image (<strong>createImageFromFile</strong> or <strong>createImageFromUrl</strong>, as applicable).
        Returns: WithImage_ItemRequestBuilder
        """
        if image_id is None:
            raise TypeError("image_id cannot be null.")
        from .item.with_image_item_request_builder import WithImage_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["image_id"] = image_id
        return WithImage_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    @property
    def create_image_from_file(self) -> Create_image_from_fileRequestBuilder:
        """
        The create_image_from_file property
        """
        from .create_image_from_file.create_image_from_file_request_builder import Create_image_from_fileRequestBuilder

        return Create_image_from_fileRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def create_image_from_url(self) -> Create_image_from_urlRequestBuilder:
        """
        The create_image_from_url property
        """
        from .create_image_from_url.create_image_from_url_request_builder import Create_image_from_urlRequestBuilder

        return Create_image_from_urlRequestBuilder(self.request_adapter, self.path_parameters)
    

