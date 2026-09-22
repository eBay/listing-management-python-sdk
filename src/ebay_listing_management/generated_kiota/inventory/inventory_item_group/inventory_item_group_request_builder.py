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
    from .item.with_inventory_item_group_key_item_request_builder import WithInventoryItemGroupKeyItemRequestBuilder

class Inventory_item_groupRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /inventory_item_group
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new Inventory_item_groupRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/inventory_item_group", path_parameters)
    
    def by_inventory_item_group_key(self,inventory_item_group_key: str) -> WithInventoryItemGroupKeyItemRequestBuilder:
        """
        Gets an item from the ebay_listing_management.generated_kiota.inventory.inventory_item_group.item collection
        param inventory_item_group_key: This path parameter specifies the unique identifier of the inventory item group being retrieved. This value is assigned by the seller when an inventory item group is created.
        Returns: WithInventoryItemGroupKeyItemRequestBuilder
        """
        if inventory_item_group_key is None:
            raise TypeError("inventory_item_group_key cannot be null.")
        from .item.with_inventory_item_group_key_item_request_builder import WithInventoryItemGroupKeyItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["inventoryItemGroupKey"] = inventory_item_group_key
        return WithInventoryItemGroupKeyItemRequestBuilder(self.request_adapter, url_tpl_params)
    

