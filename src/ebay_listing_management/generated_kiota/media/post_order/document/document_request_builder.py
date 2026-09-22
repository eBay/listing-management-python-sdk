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
    from .document_post_response import DocumentPostResponse
    from .item.with_document_item_request_builder import WithDocument_ItemRequestBuilder

class DocumentRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /post_order/document
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new DocumentRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/post_order/document", path_parameters)
    
    def by_document_id(self,document_id: str) -> WithDocument_ItemRequestBuilder:
        """
        Gets an item from the ebay_listing_management.generated_kiota.media.post_order.document.item collection
        param document_id: This path parameter is the unique identifier of the document associated with the file to be downloaded. This ID was returned in the <a href="/develop/guides-v2/using-ebay-restful-apis#responseheaders" target="_blank">Location response header</a> when calling the <strong><a href="/develop/api/sell/media_api#sell-media_api-post_order-uploadpostorderdocument">uploadPostOrderDocument</a></strong> method to upload the document.
        Returns: WithDocument_ItemRequestBuilder
        """
        if document_id is None:
            raise TypeError("document_id cannot be null.")
        from .item.with_document_item_request_builder import WithDocument_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["document_id"] = document_id
        return WithDocument_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[DocumentPostResponse]:
        """
        This method uploads a document for post‑order processes (for example, a seller providing a return shipping label).<p> Supported file types include .PDF, .JPEG/.JPG, .BMP, .GIF and .PNG, with a maximum file size of 5&nbsp;MB&nbsp;(5,242,880&nbsp;bytes).<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This method is currently restricted and requires a special <strong>OAuth scope</strong> not available to all users.</span></p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Animated and multi-page PNG files are not currently supported. For multi-page content, use PDF. The maximum number of pages allowed varies by the <strong>documentUsageType</strong>.</span></p><p>Send a multipart/form‑data request with:</p><ul><li><strong>file</strong>: the document file, set <code>key: file</code></li><li><strong>documentUsageType</strong>: for example, <code>RETURN_SHIPPING_LABEL</code></li><li><strong>entityType</strong>: for example, <code>RETURNS</code></li><li><strong>entityId</strong>: the unique identifier for the post-order entity</li></ul><p>A successful call returns the HTTP Status Code <strong>201 Created</strong> with the document ID in the <strong>Location header</strong> (no response body is returned). The document’s initial state is <strong>SUBMITTED</strong>. When its identifier is associated with a post-order entity through an eBay GraphQL mutation, the state changes to <strong>PUBLISHED</strong>. </p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>A post-order entity is part of eBay's order management for activities after purchase (such as returns).</span></p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important! </span></strong></span></span><br><ul><li>Capture and retain the <strong>documentId</strong> in the response's <a href="/develop/guides-v2/using-ebay-restful-apis#responseheaders" target="_blank">Location header</a>. It is required to use the other <strong>post_order</strong> methods and to associate the document with a post-order entity. The location response header contains the URI of the newly created document ID in the format:<br><code> https://apiz.ebay.com/commerce/media/v1_beta/post_order/document/{documentId}</code></li><li>All documents (published or submitted) expire and become inaccessible after their expiration date.</li><li>All <strong>POST</strong> methods in the <strong>Media API</strong>, including this method, are subject to short-duration, user-level rate limits: 50 requests per 5 seconds.</li></ul></p></div>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[DocumentPostResponse]
        """
        request_info = self.to_post_request_information(
            request_configuration
        )
        from ...models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "401": Error,
            "404": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .document_post_response import DocumentPostResponse

        return await self.request_adapter.send_async(request_info, DocumentPostResponse, error_mapping)
    
    def to_post_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method uploads a document for post‑order processes (for example, a seller providing a return shipping label).<p> Supported file types include .PDF, .JPEG/.JPG, .BMP, .GIF and .PNG, with a maximum file size of 5&nbsp;MB&nbsp;(5,242,880&nbsp;bytes).<p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>This method is currently restricted and requires a special <strong>OAuth scope</strong> not available to all users.</span></p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>Animated and multi-page PNG files are not currently supported. For multi-page content, use PDF. The maximum number of pages allowed varies by the <strong>documentUsageType</strong>.</span></p><p>Send a multipart/form‑data request with:</p><ul><li><strong>file</strong>: the document file, set <code>key: file</code></li><li><strong>documentUsageType</strong>: for example, <code>RETURN_SHIPPING_LABEL</code></li><li><strong>entityType</strong>: for example, <code>RETURNS</code></li><li><strong>entityId</strong>: the unique identifier for the post-order entity</li></ul><p>A successful call returns the HTTP Status Code <strong>201 Created</strong> with the document ID in the <strong>Location header</strong> (no response body is returned). The document’s initial state is <strong>SUBMITTED</strong>. When its identifier is associated with a post-order entity through an eBay GraphQL mutation, the state changes to <strong>PUBLISHED</strong>. </p><p><span class="tablenote"><span style="color:#004680"><strong>Note: </strong>A post-order entity is part of eBay's order management for activities after purchase (such as returns).</span></p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important! </span></strong></span></span><br><ul><li>Capture and retain the <strong>documentId</strong> in the response's <a href="/develop/guides-v2/using-ebay-restful-apis#responseheaders" target="_blank">Location header</a>. It is required to use the other <strong>post_order</strong> methods and to associate the document with a post-order entity. The location response header contains the URI of the newly created document ID in the format:<br><code> https://apiz.ebay.com/commerce/media/v1_beta/post_order/document/{documentId}</code></li><li>All documents (published or submitted) expire and become inaccessible after their expiration date.</li><li>All <strong>POST</strong> methods in the <strong>Media API</strong>, including this method, are subject to short-duration, user-level rate limits: 50 requests per 5 seconds.</li></ul></p></div>
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> DocumentRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: DocumentRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return DocumentRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class DocumentRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

