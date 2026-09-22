"""Typed Media REST wrapper.

One method per operationId, delegating to the generated Kiota ``MediaApiClient``.
Mirrors com.ebay.listingmanagement.clients.rest.MediaClient.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, Optional, Protocol, cast

from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.serialization.parsable import Parsable
from kiota_abstractions.serialization.parsable_factory import ParsableFactory

from ...configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.media.media_api_client import MediaApiClient
from ...generated_kiota.media.models.error import Error
from ._kiota_rest_support import KiotaRestClient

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
    from ...generated_kiota.media.models.document_response import DocumentResponse
    from ...generated_kiota.media.models.image_response import ImageResponse
    from ...generated_kiota.media.models.video import Video
    from ...generated_kiota.media.post_order.document.document_post_response import (
        DocumentPostResponse,
    )


class _BinaryRequestAdapter(Protocol):
    """Describe Kiota's bytes response and fully parameterize its error factories."""

    async def send_primitive(
        self,
        request_info: RequestInformation,
        response_type: Literal["bytes"],
        error_map: Optional[dict[str, type[ParsableFactory[Parsable]]]],
    ) -> Optional[bytes]: ...


class _MediaTransport(Protocol):
    @property
    def request_adapter(self) -> _BinaryRequestAdapter: ...


class MediaClient(KiotaRestClient):
    def __init__(self, kiota: MediaApiClient, config: ListingManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    # --- images --------------------------------------------------------------

    async def create_image_from_file(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ImageResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.image.create_image_from_file.post(request_configuration=config),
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

    # --- videos --------------------------------------------------------------

    async def create_video(
        self,
        body: "CreateVideoRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        return await self._run(access_token, lambda: self._kiota.video.post(body, request_configuration=config))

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
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        config = self._request_configuration(request_options)
        # The OpenAPI document omits this operation's binary request body.
        # Keep Kiota's URL/header building and adapter, attaching the bytes here.
        request = self._kiota.video.by_video_id(video_id).upload.to_post_request_information(config)
        request.set_stream_content(body)
        # Kiota leaves adapter generics unparameterized; this view ties the
        # literal response type "bytes" to the corresponding Python result.
        transport = cast(_MediaTransport, self._kiota)
        return await self._run(
            access_token,
            lambda: transport.request_adapter.send_primitive_async(
                request, "bytes", {"4XX": Error, "5XX": Error},
            ),
        )

    # --- documents -----------------------------------------------------------

    async def create_document(
        self,
        body: "CreateDocumentRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CreateDocumentResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(access_token, lambda: self._kiota.document.post(body, request_configuration=config))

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
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["DocumentResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.document.by_document_id(document_id).upload.post(request_configuration=config),
        )

    # --- post-order documents ------------------------------------------------

    async def download_post_order_document(
        self,
        document_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        """Download a post-order document by its ID.

        Args:
            document_id: Unique identifier of the document to download.
            access_token: Optional override access token for this request.
            request_options: Optional request customization (headers, etc.).
        """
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
        """Delete a post-order document by its ID.

        Only documents in SUBMITTED state can be removed.

        Args:
            document_id: Unique identifier of the document to delete.
            access_token: Optional override access token for this request.
            request_options: Optional request customization (headers, etc.).
        """
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.document.by_document_id(document_id).delete(request_configuration=config),
        )

    async def upload_post_order_document(
        self,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["DocumentPostResponse"]:
        """Upload a document for post-order processes.

        Args:
            body: The document file content as bytes.
            access_token: Optional override access token for this request.
            request_options: Optional request customization (headers, etc.).
        """
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.document.post(request_configuration=config),
        )
