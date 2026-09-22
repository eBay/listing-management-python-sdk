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
    from ....models.error import Error

class WithDocument_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post_order/document/{document_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithDocument_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post_order/document/{document_id}", path_parameters)
    
    async def delete(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> None:
        """
        This method deletes a previously uploaded document by its document ID. Only documents in <strong>SUBMITTED</strong> state can be removed; documents in the <strong>PUBLISHED</strong> state cannot be deleted.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This method is currently restricted and requires a special <strong>OAuth scope</strong> not available to all users.</span></p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>After a document is uploaded (but not yet published), its status is <strong>SUBMITTED</strong>. When its identifier is associated with a post‑order entity through an eBay GraphQL mutation, the status changes to <strong>PUBLISHED</strong>. A post-order entity is part of eBay's order management for activities after purchase (such as returns).</span></p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important! </span></strong></span></span>All documents, whether submitted or published, expire and become inaccessible after their expiration date.</p></div> 
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: None
        """
        request_info = self.to_delete_request_information(
            request_configuration
        )
        from ....models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "401": Error,
            "404": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_no_response_content_async(request_info, error_mapping)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[bytes]:
        """
        This method downloads the  file associated with the specified document ID. Access depends on the document’s state:<ul><li>SUBMITTED: Only the document owner can download it </li><li>PUBLISHED: The document is no longer restricted to the owner and can be downloaded by authorized parties involved in the specific post‑order flow based on the <strong>documentUsageType</strong></li></ul><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This method is currently restricted and requires a special <strong>OAuth scope</strong> not available to all users.</span></p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>After a document is uploaded (but not yet published), its status is <strong>SUBMITTED</strong>. Once its identifier is linked to a post‑order entity through an eBay GraphQL mutation, the status changes to <strong>PUBLISHED</strong>. A post-order entity is part of eBay's order management for activities after purchase (such as returns).</span></p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important! </span></strong></span></span>The document must be in the <strong>SUBMITTED</strong>  or <strong>PUBLISHED</strong> state to be downloadable. All documents (published or submitted) expire and become inaccessible after their expiration date.</p></div>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: bytes
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ....models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "401": Error,
            "404": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        return await self.request_adapter.send_primitive_async(request_info, "bytes", error_mapping)
    
    def to_delete_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method deletes a previously uploaded document by its document ID. Only documents in <strong>SUBMITTED</strong> state can be removed; documents in the <strong>PUBLISHED</strong> state cannot be deleted.<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This method is currently restricted and requires a special <strong>OAuth scope</strong> not available to all users.</span></p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>After a document is uploaded (but not yet published), its status is <strong>SUBMITTED</strong>. When its identifier is associated with a post‑order entity through an eBay GraphQL mutation, the status changes to <strong>PUBLISHED</strong>. A post-order entity is part of eBay's order management for activities after purchase (such as returns).</span></p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important! </span></strong></span></span>All documents, whether submitted or published, expire and become inaccessible after their expiration date.</p></div> 
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.DELETE, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method downloads the  file associated with the specified document ID. Access depends on the document’s state:<ul><li>SUBMITTED: Only the document owner can download it </li><li>PUBLISHED: The document is no longer restricted to the owner and can be downloaded by authorized parties involved in the specific post‑order flow based on the <strong>documentUsageType</strong></li></ul><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This method is currently restricted and requires a special <strong>OAuth scope</strong> not available to all users.</span></p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>After a document is uploaded (but not yet published), its status is <strong>SUBMITTED</strong>. Once its identifier is linked to a post‑order entity through an eBay GraphQL mutation, the status changes to <strong>PUBLISHED</strong>. A post-order entity is part of eBay's order management for activities after purchase (such as returns).</span></p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important! </span></strong></span></span>The document must be in the <strong>SUBMITTED</strong>  or <strong>PUBLISHED</strong> state to be downloadable. All documents (published or submitted) expire and become inaccessible after their expiration date.</p></div>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/pdf, application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithDocument_ItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithDocument_ItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithDocument_ItemRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class WithDocument_ItemRequestBuilderDeleteRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class WithDocument_ItemRequestBuilderGetRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

