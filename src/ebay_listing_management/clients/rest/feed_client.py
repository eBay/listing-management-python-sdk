"""Typed Feed REST wrapper.

One method per operationId, delegating to the generated Kiota ``FeedApiClient``.
Mirrors com.ebay.listingmanagement.clients.rest.FeedClient.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional, Protocol, cast

from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.multipart_body import MultipartBody

from ...configuration.listing_management_configuration import (
    ListingManagementConfiguration,
)
from ...configuration.request_options import RequestOptions
from ...generated_kiota.feed.customer_service_metric_task.customer_service_metric_task_request_builder import (
    Customer_service_metric_taskRequestBuilder,
)
from ...generated_kiota.feed.feed_api_client import FeedApiClient
from ...generated_kiota.feed.inventory_task.inventory_task_request_builder import (
    Inventory_taskRequestBuilder,
)
from ...generated_kiota.feed.order_task.order_task_request_builder import (
    Order_taskRequestBuilder,
)
from ...generated_kiota.feed.schedule.schedule_request_builder import (
    ScheduleRequestBuilder,
)
from ...generated_kiota.feed.schedule_template.schedule_template_request_builder import (
    Schedule_templateRequestBuilder,
)
from ...generated_kiota.feed.task.task_request_builder import TaskRequestBuilder
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.feed.models.create_inventory_task_request import (
        CreateInventoryTaskRequest,
    )
    from ...generated_kiota.feed.models.create_order_task_request import (
        CreateOrderTaskRequest,
    )
    from ...generated_kiota.feed.models.create_service_metrics_task_request import (
        CreateServiceMetricsTaskRequest,
    )
    from ...generated_kiota.feed.models.create_task_request import CreateTaskRequest
    from ...generated_kiota.feed.models.create_user_schedule_request import (
        CreateUserScheduleRequest,
    )
    from ...generated_kiota.feed.models.customer_service_metric_task_collection import (
        CustomerServiceMetricTaskCollection,
    )
    from ...generated_kiota.feed.models.inventory_task import InventoryTask
    from ...generated_kiota.feed.models.inventory_task_collection import (
        InventoryTaskCollection,
    )
    from ...generated_kiota.feed.models.order_task import OrderTask
    from ...generated_kiota.feed.models.order_task_collection import OrderTaskCollection
    from ...generated_kiota.feed.models.schedule_template_collection import (
        ScheduleTemplateCollection,
    )
    from ...generated_kiota.feed.models.schedule_template_response import (
        ScheduleTemplateResponse,
    )
    from ...generated_kiota.feed.models.service_metrics_task import ServiceMetricsTask
    from ...generated_kiota.feed.models.task import Task
    from ...generated_kiota.feed.models.task_collection import TaskCollection
    from ...generated_kiota.feed.models.update_user_schedule_request import (
        UpdateUserScheduleRequest,
    )
    from ...generated_kiota.feed.models.user_schedule_collection import (
        UserScheduleCollection,
    )
    from ...generated_kiota.feed.models.user_schedule_response import (
        UserScheduleResponse,
    )
    from ...generated_kiota.feed.schedule.schedule_post_response import (
        SchedulePostResponse,
    )
    from ...generated_kiota.feed.task.item.upload_file.upload_file_post_response import (
        Upload_filePostResponse,
    )


class _MultipartUpload(Protocol):
    """Supply the type argument omitted by Kiota's MultipartBody annotation."""

    async def post(
        self,
        body: MultipartBody[bytes],
        request_configuration: Optional[RequestConfiguration[QueryParameters]] = None,
    ) -> Optional["Upload_filePostResponse"]: ...


class FeedClient(KiotaRestClient):
    def __init__(self, kiota: FeedApiClient, config: ListingManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    # --- order tasks ---------------------------------------------------------

    async def get_order_tasks(
        self,
        *,
        date_range: Optional[str] = None,
        feed_type: Optional[str] = None,
        limit: Optional[int] = None,
        look_back_days: Optional[int] = None,
        offset: Optional[int] = None,
        schedule_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["OrderTaskCollection"]:
        qp = Order_taskRequestBuilder.Order_taskRequestBuilderGetQueryParameters(
            date_range=date_range,
            feed_type=feed_type,
            limit=limit,
            look_back_days=look_back_days,
            offset=offset,
            schedule_id=schedule_id,
        )
        config = self._request_configuration(request_options, qp)
        return await self._run(access_token, lambda: self._kiota.order_task.get(request_configuration=config))

    async def create_order_task(
        self,
        body: "CreateOrderTaskRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        return await self._run(access_token, lambda: self._kiota.order_task.post(body, request_configuration=config))

    async def get_order_task(
        self,
        task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["OrderTask"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.order_task.by_task_id(task_id).get(request_configuration=config),
        )

    # --- inventory tasks -----------------------------------------------------

    async def get_inventory_tasks(
        self,
        *,
        feed_type: Optional[str] = None,
        schedule_id: Optional[str] = None,
        look_back_days: Optional[int] = None,
        date_range: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["InventoryTaskCollection"]:
        qp = Inventory_taskRequestBuilder.Inventory_taskRequestBuilderGetQueryParameters(
            date_range=date_range,
            feed_type=feed_type,
            limit=limit,
            look_back_days=look_back_days,
            offset=offset,
            schedule_id=schedule_id,
        )
        config = self._request_configuration(request_options, qp)
        return await self._run(access_token, lambda: self._kiota.inventory_task.get(request_configuration=config))

    async def create_inventory_task(
        self,
        body: "CreateInventoryTaskRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        return await self._run(access_token, lambda: self._kiota.inventory_task.post(body, request_configuration=config))

    async def get_inventory_task(
        self,
        task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["InventoryTask"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.inventory_task.by_task_id(task_id).get(request_configuration=config),
        )

    # --- customer service metric tasks --------------------------------------

    async def get_customer_service_metric_tasks(
        self,
        *,
        date_range: Optional[str] = None,
        feed_type: Optional[str] = None,
        limit: Optional[int] = None,
        look_back_days: Optional[int] = None,
        offset: Optional[int] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CustomerServiceMetricTaskCollection"]:
        qp = Customer_service_metric_taskRequestBuilder.Customer_service_metric_taskRequestBuilderGetQueryParameters(
            date_range=date_range,
            feed_type=feed_type,
            limit=limit,
            look_back_days=look_back_days,
            offset=offset,
        )
        config = self._request_configuration(request_options, qp)
        return await self._run(
            access_token,
            lambda: self._kiota.customer_service_metric_task.get(request_configuration=config),
        )

    async def create_customer_service_metric_task(
        self,
        body: "CreateServiceMetricsTaskRequest",
        *,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra = {"Accept-Language": accept_language} if accept_language else None
        config = self._request_configuration(request_options, extra_headers=extra)
        return await self._run(
            access_token,
            lambda: self._kiota.customer_service_metric_task.post(body, request_configuration=config),
        )

    async def get_customer_service_metric_task(
        self,
        task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ServiceMetricsTask"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.customer_service_metric_task.by_task_id(task_id).get(request_configuration=config),
        )

    # --- schedules -----------------------------------------------------------

    async def get_schedules(
        self,
        *,
        feed_type: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["UserScheduleCollection"]:
        qp = ScheduleRequestBuilder.ScheduleRequestBuilderGetQueryParameters(
            feed_type=feed_type,
            limit=limit,
            offset=offset,
        )
        config = self._request_configuration(request_options, qp)
        return await self._run(access_token, lambda: self._kiota.schedule.get(request_configuration=config))

    async def create_schedule(
        self,
        body: "CreateUserScheduleRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["SchedulePostResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(access_token, lambda: self._kiota.schedule.post(body, request_configuration=config))

    async def get_schedule(
        self,
        schedule_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["UserScheduleResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.schedule.by_schedule_id(schedule_id).get(request_configuration=config),
        )

    async def update_schedule(
        self,
        schedule_id: str,
        body: "UpdateUserScheduleRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.schedule.by_schedule_id(schedule_id).put(body, request_configuration=config),
        )

    async def delete_schedule(
        self,
        schedule_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.schedule.by_schedule_id(schedule_id).delete(request_configuration=config),
        )

    async def get_latest_result_file(
        self,
        schedule_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.schedule.by_schedule_id(schedule_id).download_result_file.get(
                request_configuration=config
            ),
        )

    # --- schedule templates --------------------------------------------------

    async def get_schedule_templates(
        self,
        *,
        feed_type: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ScheduleTemplateCollection"]:
        qp = Schedule_templateRequestBuilder.Schedule_templateRequestBuilderGetQueryParameters(
            feed_type=feed_type,
            limit=limit,
            offset=offset,
        )
        config = self._request_configuration(request_options, qp)
        return await self._run(access_token, lambda: self._kiota.schedule_template.get(request_configuration=config))

    async def get_schedule_template(
        self,
        schedule_template_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ScheduleTemplateResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.schedule_template.by_schedule_template_id(schedule_template_id).get(
                request_configuration=config
            ),
        )

    # --- tasks ---------------------------------------------------------------

    async def get_tasks(
        self,
        *,
        date_range: Optional[str] = None,
        feed_type: Optional[str] = None,
        limit: Optional[int] = None,
        look_back_days: Optional[int] = None,
        offset: Optional[int] = None,
        schedule_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["TaskCollection"]:
        qp = TaskRequestBuilder.TaskRequestBuilderGetQueryParameters(
            date_range=date_range,
            feed_type=feed_type,
            limit=limit,
            look_back_days=look_back_days,
            offset=offset,
            schedule_id=schedule_id,
        )
        config = self._request_configuration(request_options, qp)
        return await self._run(access_token, lambda: self._kiota.task.get(request_configuration=config))

    async def create_task(
        self,
        body: "CreateTaskRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        accept_language: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        extra: dict[str, str] = {}
        if x_ebay_c_marketplace_id:
            extra["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        if accept_language:
            extra["Accept-Language"] = accept_language
        config = self._request_configuration(request_options, extra_headers=extra or None)
        return await self._run(access_token, lambda: self._kiota.task.post(body, request_configuration=config))

    async def get_task(
        self,
        task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Task"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.task.by_task_id(task_id).get(request_configuration=config),
        )

    async def get_input_file(
        self,
        task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.task.by_task_id(task_id).download_input_file.get(request_configuration=config),
        )

    async def get_result_file(
        self,
        task_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.task.by_task_id(task_id).download_result_file.get(request_configuration=config),
        )

    async def upload_file(
        self,
        task_id: str,
        body: MultipartBody[bytes],
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Upload_filePostResponse"]:
        config = self._request_configuration(request_options)
        upload = cast(_MultipartUpload, self._kiota.task.by_task_id(task_id).upload_file)
        return await self._run(
            access_token,
            lambda: upload.post(body, request_configuration=config),
        )
