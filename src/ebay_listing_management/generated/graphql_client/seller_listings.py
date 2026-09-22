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

from typing import Annotated, Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .fragments import (  # noqa: F401
    ListingFields,
    ListingFieldsListingTerms,
    ListingFieldsSellerProduct,
)


class SellerListings(BaseModel):
    seller_listings: Optional["SellerListingsSellerListings"] = Field(
        alias="sellerListings"
    )


class SellerListingsSellerListings(BaseModel):
    listings: list[
        Annotated[
            Union["SellerListingsSellerListingsListingsListingSuccess",],
            Field(discriminator="typename__"),
        ]
    ]


class SellerListingsSellerListingsListingsListingSuccess(BaseModel):
    typename__: Literal["ListingSuccess"] = Field(alias="__typename")
    listing_id: str = Field(alias="listingId")
    listing: Optional["SellerListingsSellerListingsListingsListingSuccessListing"]


class SellerListingsSellerListingsListingsListingSuccessListing(ListingFields):
    typename__: Literal["ListingV2", "SingleSkuListing", "VariationListing"] = Field(
        alias="__typename"
    )


SellerListings.model_rebuild()
SellerListingsSellerListings.model_rebuild()
SellerListingsSellerListingsListingsListingSuccess.model_rebuild()
