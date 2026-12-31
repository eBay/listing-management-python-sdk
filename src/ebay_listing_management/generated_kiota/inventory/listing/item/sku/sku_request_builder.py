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
    from .item.with_sku_item_request_builder import WithSkuItemRequestBuilder

class SkuRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /listing/{listingId}/sku
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SkuRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/listing/{listingId}/sku", path_parameters)
    
    def by_sku(self,sku: str) -> WithSkuItemRequestBuilder:
        """
        Gets an item from the ebay_listing_management.generated_kiota.inventory.listing.item.sku.item collection
        param sku: This path parameter specifies the seller-defined SKU value of the item/variation for which location mappings will be retrieved. This SKU value must be defined in the listing specified in the <b>listingId</b> parameter.<br><br>Use the <a href="/develop/api/sell/inventory_api#sell-inventory_api-offer-getoffers" target="_blank ">getOffers</a> method of the <b>Inventory API</b> or the <a href="/devzone/xml/docs/reference/ebay/getmyebayselling.html" target="_blank ">GetMyEbaySelling</a> method of the <b>Trading API</b> to retrieve all SKUs for all active listings.
        Returns: WithSkuItemRequestBuilder
        """
        if sku is None:
            raise TypeError("sku cannot be null.")
        from .item.with_sku_item_request_builder import WithSkuItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["sku"] = sku
        return WithSkuItemRequestBuilder(self.request_adapter, url_tpl_params)
    

