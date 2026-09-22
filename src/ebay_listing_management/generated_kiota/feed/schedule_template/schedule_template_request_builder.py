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
    from ..models.error import Error
    from ..models.schedule_template_collection import ScheduleTemplateCollection
    from .item.with_schedule_template_item_request_builder import WithSchedule_template_ItemRequestBuilder

class Schedule_templateRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /schedule_template
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Schedule_templateRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/schedule_template?feed_type={feed_type}{&limit*,offset*}", path_parameters)
    
    def by_schedule_template_id(self,schedule_template_id: str) -> WithSchedule_template_ItemRequestBuilder:
        """
        Gets an item from the ebay_listing_management.generated_kiota.feed.schedule_template.item collection
        param schedule_template_id: This path parameter is the unique identifier of the schedule template being retrieved.<br><br>Use the <a href="/develop/api/sell/feed_api#sell-feed_api-schedule-getscheduletemplates" target="_blank">getScheduleTemplates</a> method to retrieve schedule template IDs.<br><br><span class="tablenote"><strong>Note:</strong> Template schedules are currently only available for <code>LMS_ORDER_REPORT</code>.</span>
        Returns: WithSchedule_template_ItemRequestBuilder
        """
        if schedule_template_id is None:
            raise TypeError("schedule_template_id cannot be null.")
        from .item.with_schedule_template_item_request_builder import WithSchedule_template_ItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["schedule_template_id"] = schedule_template_id
        return WithSchedule_template_ItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[Schedule_templateRequestBuilderGetQueryParameters]] = None) -> Optional[ScheduleTemplateCollection]:
        """
        This method retrieves an array containing the details and status of all schedule templates based on the specified <strong>feed_type</strong>. Use this method to find a schedule template if you do not know the <strong>schedule_template_id</strong>.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[ScheduleTemplateCollection]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ..models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": Error,
            "401": Error,
            "403": Error,
            "500": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ..models.schedule_template_collection import ScheduleTemplateCollection

        return await self.request_adapter.send_async(request_info, ScheduleTemplateCollection, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[Schedule_templateRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        This method retrieves an array containing the details and status of all schedule templates based on the specified <strong>feed_type</strong>. Use this method to find a schedule template if you do not know the <strong>schedule_template_id</strong>.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> Schedule_templateRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: Schedule_templateRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return Schedule_templateRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class Schedule_templateRequestBuilderGetQueryParameters():
        """
        This method retrieves an array containing the details and status of all schedule templates based on the specified <strong>feed_type</strong>. Use this method to find a schedule template if you do not know the <strong>schedule_template_id</strong>.
        """
        # The feed type of the schedule templates to retrieve. <br><br><span class="tablenote"><strong>Note:</strong> Schedules are currently only available for <code>LMS_ORDER_REPORT</code>.</span>
        feed_type: Optional[str] = None

        # The maximum number of schedule templates that can be returned on each page of the paginated response. Use this parameter in conjunction with the <strong>offset</strong> parameter to control the pagination of the output. <p> <span class="tablenote"><strong>Note:</strong> This feature employs a zero-based list, where the first item in the list has an offset of <code>0</code>.</span></p><p>For example, if <strong>offset</strong> is set to 10 and <strong>limit</strong> is set to 10, the call retrieves schedule templates 11 thru 20 from the result set.</p><p>If this parameter is omitted, the default value is used. <br /><br /><strong>Default: </strong> 10 <br /><br /><strong>Maximum: </strong>500
        limit: Optional[int] = None

        # The number of schedule templates to skip in the result set before returning the first template in the paginated response. <p>Combine <strong>offset</strong> with the <strong>limit</strong> query parameter to control the items returned in the response. For example, if you supply an <strong>offset</strong> of <code>0</code> and a <strong>limit</strong> of <code>10</code>, the first page of the response contains the first 10 items from the complete list of items retrieved by the call. If <strong>offset</strong> is <code>10</code> and <strong>limit</strong> is <code>20</code>, the first page of the response contains items 11-30 from the complete result set. If this query parameter is not set, the default value is used and the first page of records is returned.<br /><br /><strong>Default: </strong>0
        offset: Optional[int] = None

    
    @dataclass
    class Schedule_templateRequestBuilderGetRequestConfiguration(RequestConfiguration[Schedule_templateRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

