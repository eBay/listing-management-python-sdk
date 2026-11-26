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
from .enums import (
    CountryAlpha2Code,
    CurrencyAlpha3Code,
    ListingDurationInDays,
    ListingFormatType,
    ListingMarketplace,
    ListingTimeDuration,
    MeasurementSystem,
)


class CreateSecondChanceListing(BaseModel):
    create_second_chance_listing: Optional[
        Annotated[
            Union[
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccess",
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationError",
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccess",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="createSecondChanceListing")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccess(
    BaseModel
):
    typename__: Literal["CreateSecondChanceListingSuccess"] = Field(alias="__typename")
    listing: "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListing"
    warnings: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessWarnings"
        ]
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListing(
    BaseModel
):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItems"
        ]
    ]
    listing_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProduct(
    BaseModel
):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductAspects"
        ]
    ]
    images: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductImages"
        ]
    ]
    categories: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductAspects(
    BaseModel
):
    name: Optional[str]
    values: Optional[list[str]]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductImages(
    BaseModel
):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductCategories(
    BaseModel
):
    primary_category: "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductItemCondition(
    BaseModel
):
    item_condition_id: str = Field(alias="itemConditionId")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItems(
    BaseModel
):
    sku: Optional[str]
    item_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")
    item_id: Optional[str] = Field(alias="itemId")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTerms(
    BaseModel
):
    availability: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")
    extended_producer_responsibility: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsExtendedProducerResponsibility"
    ] = Field(alias="extendedProducerResponsibility")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsAvailability(
    BaseModel
):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTerms(
    BaseModel
):
    fixed_price: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")
    auction_price: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPrice"
    ] = Field(alias="auctionPrice")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPrice(
    BaseModel
):
    starting_bid_price: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPrice"
    ] = Field(alias="startingBidPrice")
    reserve_price: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePrice"
    ] = Field(alias="reservePrice")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPrice(
    BaseModel
):
    original: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPriceOriginal"
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePrice(
    BaseModel
):
    original: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePriceOriginal"
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsExtendedProducerResponsibility(
    BaseModel
):
    listing_eco_participation_fee: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsExtendedProducerResponsibilityListingEcoParticipationFee"
    ] = Field(alias="listingEcoParticipationFee")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsExtendedProducerResponsibilityListingEcoParticipationFee(
    BaseModel
):
    original: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsExtendedProducerResponsibilityListingEcoParticipationFeeOriginal"
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsExtendedProducerResponsibilityListingEcoParticipationFeeOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTerms(
    BaseModel
):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")
    listing_format: Optional[ListingFormatType] = Field(alias="listingFormat")
    lifecycle_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsLifecycleTerms"
    ] = Field(alias="lifecycleTerms")
    item_location: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsItemLocation"
    ] = Field(alias="itemLocation")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    package_specifications: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    package_dimensions: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")
    package_weight: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    length: Optional[float]
    width: Optional[float]
    height: Optional[float]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    major_unit: Optional[int] = Field(alias="majorUnit")
    minor_unit: Optional[int] = Field(alias="minorUnit")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsLifecycleTerms(
    BaseModel
):
    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays"
    )
    start_at: Optional[str] = Field(alias="startAt")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsItemLocation(
    BaseModel
):
    country: Optional[CountryAlpha2Code]
    postal_code: Optional[str] = Field(alias="postalCode")
    location: Optional[str]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessWarnings(
    BaseModel
):
    typename__: Literal[
        "ListingValidationWarning",
        "ListingWarning",
        "StandardListingWarning",
        "SubsidiaryListingWarning",
    ] = Field(alias="__typename")
    warning_code: str = Field(alias="warningCode")
    warning_message: str = Field(alias="warningMessage")
    additional_information: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationError(
    BaseModel
):
    typename__: Literal["CreateSecondChanceListingValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorViolations"
    ]
    warnings: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorWarnings"
        ]
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorViolations(
    BaseModel
):
    typename__: Literal[
        "ListingValidationRuleViolation",
        "StandardListingValidationRuleViolation",
        "SubsidiaryListingViolation",
    ] = Field(alias="__typename")
    violation_code: str = Field(alias="violationCode")
    violation_description: str = Field(alias="violationDescription")
    input_path: list[str] = Field(alias="inputPath")
    additional_information: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorViolationsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorViolationsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorWarnings(
    BaseModel
):
    typename__: Literal[
        "ListingValidationWarning",
        "ListingWarning",
        "StandardListingWarning",
        "SubsidiaryListingWarning",
    ] = Field(alias="__typename")
    warning_code: str = Field(alias="warningCode")
    warning_message: str = Field(alias="warningMessage")
    additional_information: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccess(
    BaseModel
):
    typename__: Literal["CreateSecondChanceListingValidationSuccess"] = Field(
        alias="__typename"
    )
    listing: "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListing"
    warnings: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessWarnings"
        ]
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListing(
    BaseModel
):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItems"
        ]
    ]
    listing_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProduct(
    BaseModel
):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductAspects"
        ]
    ]
    images: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductImages"
        ]
    ]
    categories: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductAspects(
    BaseModel
):
    name: Optional[str]
    values: Optional[list[str]]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductImages(
    BaseModel
):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductCategories(
    BaseModel
):
    primary_category: "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductItemCondition(
    BaseModel
):
    item_condition_id: str = Field(alias="itemConditionId")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItems(
    BaseModel
):
    sku: Optional[str]
    item_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTerms(
    BaseModel
):
    availability: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsAvailability(
    BaseModel
):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTerms(
    BaseModel
):
    fixed_price: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")
    auction_price: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPrice"
    ] = Field(alias="auctionPrice")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPrice(
    BaseModel
):
    starting_bid_price: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPrice"
    ] = Field(alias="startingBidPrice")
    reserve_price: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePrice"
    ] = Field(alias="reservePrice")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPrice(
    BaseModel
):
    original: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPriceOriginal"
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePrice(
    BaseModel
):
    original: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePriceOriginal"
    ]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTerms(
    BaseModel
):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")
    listing_format: Optional[ListingFormatType] = Field(alias="listingFormat")
    lifecycle_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsLifecycleTerms"
    ] = Field(alias="lifecycleTerms")
    item_location: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsItemLocation"
    ] = Field(alias="itemLocation")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    package_specifications: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    package_dimensions: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")
    package_weight: Optional[
        "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    length: Optional[float]
    width: Optional[float]
    height: Optional[float]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    major_unit: Optional[int] = Field(alias="majorUnit")
    minor_unit: Optional[int] = Field(alias="minorUnit")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsLifecycleTerms(
    BaseModel
):
    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays"
    )
    start_at: Optional[str] = Field(alias="startAt")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsItemLocation(
    BaseModel
):
    country: Optional[CountryAlpha2Code]
    postal_code: Optional[str] = Field(alias="postalCode")
    location: Optional[str]


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessWarnings(
    BaseModel
):
    typename__: Literal[
        "ListingValidationWarning",
        "ListingWarning",
        "StandardListingWarning",
        "SubsidiaryListingWarning",
    ] = Field(alias="__typename")
    warning_code: str = Field(alias="warningCode")
    warning_message: str = Field(alias="warningMessage")
    additional_information: Optional[
        list[
            "CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


CreateSecondChanceListing.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccess.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListing.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProduct.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingSellerProductCategories.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItems.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPrice.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPrice.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePrice.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsExtendedProducerResponsibility.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingItemsItemTermsExtendedProducerResponsibilityListingEcoParticipationFee.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingSuccessWarnings.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationError.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorViolations.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationErrorWarnings.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccess.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListing.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProduct.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingSellerProductCategories.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItems.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPrice.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceStartingBidPrice.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingItemsItemTermsPricingTermsAuctionPriceReservePrice.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
CreateSecondChanceListingCreateSecondChanceListingCreateSecondChanceListingValidationSuccessWarnings.model_rebuild()
