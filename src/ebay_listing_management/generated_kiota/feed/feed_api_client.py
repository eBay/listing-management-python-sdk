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
from kiota_abstractions.api_client_builder import enable_backing_store_for_serialization_writer_factory, register_default_deserializer, register_default_serializer
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.serialization import ParseNodeFactoryRegistry, SerializationWriterFactoryRegistry
from kiota_serialization_form.form_parse_node_factory import FormParseNodeFactory
from kiota_serialization_form.form_serialization_writer_factory import FormSerializationWriterFactory
from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer_factory import JsonSerializationWriterFactory
from kiota_serialization_multipart.multipart_serialization_writer_factory import MultipartSerializationWriterFactory
from kiota_serialization_text.text_parse_node_factory import TextParseNodeFactory
from kiota_serialization_text.text_serialization_writer_factory import TextSerializationWriterFactory
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .customer_service_metric_task.customer_service_metric_task_request_builder import Customer_service_metric_taskRequestBuilder
    from .inventory_task.inventory_task_request_builder import Inventory_taskRequestBuilder
    from .order_task.order_task_request_builder import Order_taskRequestBuilder
    from .schedule.schedule_request_builder import ScheduleRequestBuilder
    from .schedule_template.schedule_template_request_builder import Schedule_templateRequestBuilder
    from .task.task_request_builder import TaskRequestBuilder

class FeedApiClient(BaseRequestBuilder):
    """
    The main entry point of the SDK, exposes the configuration and the fluent API.
    """
    def __init__(self,request_adapter: RequestAdapter) -> None:
        """
        Instantiates a new FeedApiClient and sets the default values.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        if request_adapter is None:
            raise TypeError("request_adapter cannot be null.")
        super().__init__(request_adapter, "{+baseurl}", None)
        register_default_serializer(JsonSerializationWriterFactory)
        register_default_serializer(TextSerializationWriterFactory)
        register_default_serializer(FormSerializationWriterFactory)
        register_default_serializer(MultipartSerializationWriterFactory)
        register_default_deserializer(JsonParseNodeFactory)
        register_default_deserializer(TextParseNodeFactory)
        register_default_deserializer(FormParseNodeFactory)
        if not self.request_adapter.base_url:
            self.request_adapter.base_url = "https://api.ebay.com/sell/feed/v1"
        self.path_parameters["base_url"] = self.request_adapter.base_url
    
    @property
    def customer_service_metric_task(self) -> Customer_service_metric_taskRequestBuilder:
        """
        The customer_service_metric_task property
        """
        from .customer_service_metric_task.customer_service_metric_task_request_builder import Customer_service_metric_taskRequestBuilder

        return Customer_service_metric_taskRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def inventory_task(self) -> Inventory_taskRequestBuilder:
        """
        The inventory_task property
        """
        from .inventory_task.inventory_task_request_builder import Inventory_taskRequestBuilder

        return Inventory_taskRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def order_task(self) -> Order_taskRequestBuilder:
        """
        The order_task property
        """
        from .order_task.order_task_request_builder import Order_taskRequestBuilder

        return Order_taskRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def schedule(self) -> ScheduleRequestBuilder:
        """
        The schedule property
        """
        from .schedule.schedule_request_builder import ScheduleRequestBuilder

        return ScheduleRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def schedule_template(self) -> Schedule_templateRequestBuilder:
        """
        The schedule_template property
        """
        from .schedule_template.schedule_template_request_builder import Schedule_templateRequestBuilder

        return Schedule_templateRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def task(self) -> TaskRequestBuilder:
        """
        The task property
        """
        from .task.task_request_builder import TaskRequestBuilder

        return TaskRequestBuilder(self.request_adapter, self.path_parameters)
    

