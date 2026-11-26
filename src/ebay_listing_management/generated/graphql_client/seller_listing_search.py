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

from typing import Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel


class SellerListingSearch(BaseModel):
    seller_listing_search: "SellerListingSearchSellerListingSearch" = Field(
        alias="sellerListingSearch"
    )


class SellerListingSearchSellerListingSearch(BaseModel):
    active_listings: Union[
        "SellerListingSearchSellerListingSearchActiveListingsSellerListingSearchInvalidInput",
        "SellerListingSearchSellerListingSearchActiveListingsSellerListings",
    ] = Field(alias="activeListings", discriminator="typename__")
    scheduled_listings: Union[
        "SellerListingSearchSellerListingSearchScheduledListingsSellerListingSearchInvalidInput",
        "SellerListingSearchSellerListingSearchScheduledListingsSellerListings",
    ] = Field(alias="scheduledListings", discriminator="typename__")
    ended_listings: Union[
        "SellerListingSearchSellerListingSearchEndedListingsSellerListingSearchInvalidInput",
        "SellerListingSearchSellerListingSearchEndedListingsSellerListings",
    ] = Field(alias="endedListings", discriminator="typename__")


class SellerListingSearchSellerListingSearchActiveListingsSellerListingSearchInvalidInput(
    BaseModel
):
    typename__: Literal["SellerListingSearchInvalidInput"] = Field(alias="__typename")
    displayable_error_message: str = Field(alias="displayableErrorMessage")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    validation_errors: list[
        "SellerListingSearchSellerListingSearchActiveListingsSellerListingSearchInvalidInputValidationErrors"
    ] = Field(alias="validationErrors")


class SellerListingSearchSellerListingSearchActiveListingsSellerListingSearchInvalidInputValidationErrors(
    BaseModel
):
    typename__: Literal[
        "ListingIdsExceedMaxError",
        "MinPriceExceedsMaxPriceError",
        "PaginationPageSizeExceedError",
        "PaginationTotalFetchLimitExceedError",
        "PrimaryCategoryExceedMaxError",
        "PrimaryStoreCategoryExceedMaxError",
        "SellerListingSearchInputError",
        "SellerListingSearchInvalidPageCursorError",
        "SkusExceedMaxCountError",
        "SkusExceedMaxLengthError",
        "StartDateAfterEndDateError",
    ] = Field(alias="__typename")
    error_description: str = Field(alias="errorDescription")
    remedy: str


class SellerListingSearchSellerListingSearchActiveListingsSellerListings(BaseModel):
    typename__: Literal["SellerListings"] = Field(alias="__typename")
    listings: Optional[
        list[
            "SellerListingSearchSellerListingSearchActiveListingsSellerListingsListings"
        ]
    ]
    pagination: Optional[
        "SellerListingSearchSellerListingSearchActiveListingsSellerListingsPagination"
    ]


class SellerListingSearchSellerListingSearchActiveListingsSellerListingsListings(
    BaseModel
):
    listing_id: str = Field(alias="listingId")


class SellerListingSearchSellerListingSearchActiveListingsSellerListingsPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")
    total_elements: Optional[int] = Field(alias="totalElements")
    total_pages: Optional[int] = Field(alias="totalPages")


class SellerListingSearchSellerListingSearchScheduledListingsSellerListingSearchInvalidInput(
    BaseModel
):
    typename__: Literal["SellerListingSearchInvalidInput"] = Field(alias="__typename")
    displayable_error_message: str = Field(alias="displayableErrorMessage")
    error_code: str = Field(alias="errorCode")
    validation_errors: list[
        "SellerListingSearchSellerListingSearchScheduledListingsSellerListingSearchInvalidInputValidationErrors"
    ] = Field(alias="validationErrors")
    error_message: str = Field(alias="errorMessage")


class SellerListingSearchSellerListingSearchScheduledListingsSellerListingSearchInvalidInputValidationErrors(
    BaseModel
):
    typename__: Literal[
        "ListingIdsExceedMaxError",
        "MinPriceExceedsMaxPriceError",
        "PaginationPageSizeExceedError",
        "PaginationTotalFetchLimitExceedError",
        "PrimaryCategoryExceedMaxError",
        "PrimaryStoreCategoryExceedMaxError",
        "SellerListingSearchInputError",
        "SellerListingSearchInvalidPageCursorError",
        "SkusExceedMaxCountError",
        "SkusExceedMaxLengthError",
        "StartDateAfterEndDateError",
    ] = Field(alias="__typename")
    error_description: str = Field(alias="errorDescription")
    remedy: str


class SellerListingSearchSellerListingSearchScheduledListingsSellerListings(BaseModel):
    typename__: Literal["SellerListings"] = Field(alias="__typename")
    listings: Optional[
        list[
            "SellerListingSearchSellerListingSearchScheduledListingsSellerListingsListings"
        ]
    ]
    pagination: Optional[
        "SellerListingSearchSellerListingSearchScheduledListingsSellerListingsPagination"
    ]


class SellerListingSearchSellerListingSearchScheduledListingsSellerListingsListings(
    BaseModel
):
    listing_id: str = Field(alias="listingId")


class SellerListingSearchSellerListingSearchScheduledListingsSellerListingsPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")
    total_elements: Optional[int] = Field(alias="totalElements")
    total_pages: Optional[int] = Field(alias="totalPages")


class SellerListingSearchSellerListingSearchEndedListingsSellerListingSearchInvalidInput(
    BaseModel
):
    typename__: Literal["SellerListingSearchInvalidInput"] = Field(alias="__typename")
    displayable_error_message: str = Field(alias="displayableErrorMessage")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    validation_errors: list[
        "SellerListingSearchSellerListingSearchEndedListingsSellerListingSearchInvalidInputValidationErrors"
    ] = Field(alias="validationErrors")


class SellerListingSearchSellerListingSearchEndedListingsSellerListingSearchInvalidInputValidationErrors(
    BaseModel
):
    typename__: Literal[
        "ListingIdsExceedMaxError",
        "MinPriceExceedsMaxPriceError",
        "PaginationPageSizeExceedError",
        "PaginationTotalFetchLimitExceedError",
        "PrimaryCategoryExceedMaxError",
        "PrimaryStoreCategoryExceedMaxError",
        "SellerListingSearchInputError",
        "SellerListingSearchInvalidPageCursorError",
        "SkusExceedMaxCountError",
        "SkusExceedMaxLengthError",
        "StartDateAfterEndDateError",
    ] = Field(alias="__typename")
    error_description: str = Field(alias="errorDescription")
    remedy: str


class SellerListingSearchSellerListingSearchEndedListingsSellerListings(BaseModel):
    typename__: Literal["SellerListings"] = Field(alias="__typename")
    listings: Optional[
        list[
            "SellerListingSearchSellerListingSearchEndedListingsSellerListingsListings"
        ]
    ]
    pagination: Optional[
        "SellerListingSearchSellerListingSearchEndedListingsSellerListingsPagination"
    ]


class SellerListingSearchSellerListingSearchEndedListingsSellerListingsListings(
    BaseModel
):
    listing_id: str = Field(alias="listingId")


class SellerListingSearchSellerListingSearchEndedListingsSellerListingsPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")
    total_elements: Optional[int] = Field(alias="totalElements")
    total_pages: Optional[int] = Field(alias="totalPages")


SellerListingSearch.model_rebuild()
SellerListingSearchSellerListingSearch.model_rebuild()
SellerListingSearchSellerListingSearchActiveListingsSellerListingSearchInvalidInput.model_rebuild()
SellerListingSearchSellerListingSearchActiveListingsSellerListings.model_rebuild()
SellerListingSearchSellerListingSearchScheduledListingsSellerListingSearchInvalidInput.model_rebuild()
SellerListingSearchSellerListingSearchScheduledListingsSellerListings.model_rebuild()
SellerListingSearchSellerListingSearchEndedListingsSellerListingSearchInvalidInput.model_rebuild()
SellerListingSearchSellerListingSearchEndedListingsSellerListings.model_rebuild()
