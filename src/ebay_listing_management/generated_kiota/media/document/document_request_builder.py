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
    from ..models.create_document_request import CreateDocumentRequest
    from ..models.create_document_response import CreateDocumentResponse
    from ..models.error import Error
    from .create_document_from_url.create_document_from_url_request_builder import Create_document_from_urlRequestBuilder
    from .item.with_document_item_request_builder import WithDocument_ItemRequestBuilder

class DocumentRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /document
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new DocumentRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/document", path_parameters)
    
    def by_document_id(self,document_id: str) -> WithDocument_ItemRequestBuilder:
        """
        Gets an item from the ebay_listing_management.generated_kiota.media.document.item collection
        param document_id: The unique identifier of the document for which status and metadata is being retrieved.<br><br>This value is returned in the response of the <a href="/develop/api/sell/media_api#method-document-createdocument">createDocument</a> or <a href="/develop/api/sell/media_api#method-document-createdocumentfromurl">createDocumentFromUrl</a> method used to create the document.
        Returns: WithDocument_ItemRequestBuilder
        """
        if document_id is None:
            raise TypeError("document_id cannot be null.")
        from .item.with_document_item_request_builder import WithDocument_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["document_id"] = document_id
        return WithDocument_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,body: CreateDocumentRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreateDocumentResponse]:
        """
        This method stages a document to be uploaded, and requires the type of document to be uploaded, and the language(s) that the document contains. A successful call returns a <strong>documentId</strong> value that is then used as a path parameter in an <a href=" /develop/api/sell/media_api#sell-media_api-document-uploaddocument" >uploadDocument</a> call.<p>When a document is successfully created, the method returns the HTTP Status Code <code>201 Created.</code> The method returns <strong>documentId</strong> in the response payload, which you can use to retrieve the document resource. This ID is also returned in the <strong>location</strong> header, for convenience.</p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span> Make sure to capture the document ID value returned in the response payload. This value is required to use the other methods in the <strong>document</strong> resource, and also needed to associate a document to a listing using the Trading and Inventory APIs.</p></div><br><p>To upload a created document, use the document ID returned from this method's response with the <a href=" /develop/api/sell/media_api#sell-media_api-document-uploaddocument" >uploadDocument</a> method. See <a href="/api-docs/sell/static/inventory/managing-document-media.html" target="_blank">Managing documents</a> for information on creating, uploading, and adding documents to listings.</p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span>All POST methods in the Media API, including this method, are subject to short-duration rate limits at the user level: 50 requests per 5 seconds.</p></div> 
        param body: This type contains the metadata used to create the document ID.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreateDocumentResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.create_document_response import CreateDocumentResponse

        return await self.request_adapter.send_async(request_info, CreateDocumentResponse, error_mapping)
    
    def to_post_request_information(self,body: CreateDocumentRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        This method stages a document to be uploaded, and requires the type of document to be uploaded, and the language(s) that the document contains. A successful call returns a <strong>documentId</strong> value that is then used as a path parameter in an <a href=" /develop/api/sell/media_api#sell-media_api-document-uploaddocument" >uploadDocument</a> call.<p>When a document is successfully created, the method returns the HTTP Status Code <code>201 Created.</code> The method returns <strong>documentId</strong> in the response payload, which you can use to retrieve the document resource. This ID is also returned in the <strong>location</strong> header, for convenience.</p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span> Make sure to capture the document ID value returned in the response payload. This value is required to use the other methods in the <strong>document</strong> resource, and also needed to associate a document to a listing using the Trading and Inventory APIs.</p></div><br><p>To upload a created document, use the document ID returned from this method's response with the <a href=" /develop/api/sell/media_api#sell-media_api-document-uploaddocument" >uploadDocument</a> method. See <a href="/api-docs/sell/static/inventory/managing-document-media.html" target="_blank">Managing documents</a> for information on creating, uploading, and adding documents to listings.</p><div class="msgbox_important"><p class="msgbox_importantInDiv" data-mc-autonum="&lt;b&gt;&lt;span style=&quot;color: #dd1e31;&quot; class=&quot;mcFormatColor&quot;&gt;Important! &lt;/span&gt;&lt;/b&gt;"><span class="autonumber"><span><strong><span style="color: #dd1e31;" class="mcFormatColor">Important!</span></strong></span></span>All POST methods in the Media API, including this method, are subject to short-duration rate limits at the user level: 50 requests per 5 seconds.</p></div> 
        param body: This type contains the metadata used to create the document ID.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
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
    
    @property
    def create_document_from_url(self) -> Create_document_from_urlRequestBuilder:
        """
        The create_document_from_url property
        """
        from .create_document_from_url.create_document_from_url_request_builder import Create_document_from_urlRequestBuilder

        return Create_document_from_urlRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class DocumentRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

