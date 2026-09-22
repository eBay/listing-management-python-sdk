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
"""Typed Media REST wrapper.

One method per operationId, delegating to the generated Kiota
`MediaApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional, cast

from kiota_abstractions.multipart_body import MultipartBody

from ...configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.media.media_api_client import MediaApiClient
from ...generated_kiota.media.models.document_response import DocumentResponse
from ...generated_kiota.media.models.image_response import ImageResponse
from ._kiota_rest_support import (
    KiotaClientTransport,
    KiotaRequestInformation,
    KiotaRestClient,
)

if TYPE_CHECKING:
    from ...generated_kiota.media.models.create_document_from_url_request import (
        CreateDocumentFromUrlRequest,
    )
    from ...generated_kiota.media.models.create_document_request import (
        CreateDocumentRequest,
    )
    from ...generated_kiota.media.models.create_document_response import (
        CreateDocumentResponse,
    )
    from ...generated_kiota.media.models.create_image_from_url_request import (
        CreateImageFromUrlRequest,
    )
    from ...generated_kiota.media.models.create_video_request import CreateVideoRequest
    from ...generated_kiota.media.models.video import Video

class MediaClient(KiotaRestClient):
    def __init__(self, kiota: MediaApiClient, config: ListingManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def create_image_from_file(
        self,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ImageResponse"]:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.image.create_image_from_file.to_post_request_information(config))
        adapter = transport.request_adapter
        multipart_body: MultipartBody[bytes] = MultipartBody()
        multipart_body.add_or_replace_part("image", "application/octet-stream", body)
        request.set_content_from_parsable(adapter, "multipart/form-data", multipart_body)
        return await self._run(
            access_token,
            lambda: adapter.send_async(request, ImageResponse, None),
        )

    async def create_image_from_url(
        self,
        body: "CreateImageFromUrlRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ImageResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.image.create_image_from_url.post(body, request_configuration=config),
        )

    async def get_image(
        self,
        image_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ImageResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.image.by_image_id(image_id).get(request_configuration=config),
        )

    async def create_video(
        self,
        body: "CreateVideoRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.video.post(body, request_configuration=config),
        )
        return None

    async def get_video(
        self,
        video_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Video"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.video.by_video_id(video_id).get(request_configuration=config),
        )

    async def upload_video(
        self,
        video_id: str,
        body: bytes,
        *,
        content_length: Optional[str] = None,
        content_range: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        extra_headers: dict[str, str] = {}
        if content_length is not None:
            extra_headers["Content-Length"] = content_length
        if content_range is not None:
            extra_headers["Content-Range"] = content_range
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.video.by_video_id(video_id).upload.to_post_request_information(config))
        adapter = transport.request_adapter
        request.set_stream_content(body)
        return await self._run(
            access_token,
            lambda: adapter.send_primitive_async(request, "bytes", None),
        )

    async def create_document(
        self,
        body: "CreateDocumentRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CreateDocumentResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.document.post(body, request_configuration=config),
        )

    async def create_document_from_url(
        self,
        body: "CreateDocumentFromUrlRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CreateDocumentResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.document.create_document_from_url.post(body, request_configuration=config),
        )

    async def get_document(
        self,
        document_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["DocumentResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.document.by_document_id(document_id).get(request_configuration=config),
        )

    async def upload_document(
        self,
        document_id: str,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["DocumentResponse"]:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.document.by_document_id(document_id).upload.to_post_request_information(config))
        adapter = transport.request_adapter
        multipart_body: MultipartBody[bytes] = MultipartBody()
        multipart_body.add_or_replace_part("file", "application/octet-stream", body)
        request.set_content_from_parsable(adapter, "multipart/form-data", multipart_body)
        return await self._run(
            access_token,
            lambda: adapter.send_async(request, DocumentResponse, None),
        )

    async def download_post_order_document(
        self,
        document_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.document.by_document_id(document_id).get(request_configuration=config),
        )

    async def remove_post_order_document(
        self,
        document_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.document.by_document_id(document_id).delete(request_configuration=config),
        )
        return None

    async def upload_post_order_document(
        self,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.post_order.document.to_post_request_information(config))
        adapter = transport.request_adapter
        multipart_body: MultipartBody[bytes] = MultipartBody()
        multipart_body.add_or_replace_part("file", "application/octet-stream", body)
        request.set_content_from_parsable(adapter, "multipart/form-data", multipart_body)
        await self._run(
            access_token,
            lambda: adapter.send_no_content_async(request, None),
        )
        return None

