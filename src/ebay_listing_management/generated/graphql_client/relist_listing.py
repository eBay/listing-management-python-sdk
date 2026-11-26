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
    ContinentCode,
    CountryAlpha2Code,
    CurrencyAlpha3Code,
    EndListingReason,
    ListingDurationInDays,
    ListingFeeType,
    ListingFormatType,
    ListingMarketplace,
    ListingStatusEnum,
    ListingTimeDuration,
    MeasurementSystem,
    SellerShippingRegionCode,
)


class RelistListing(BaseModel):
    relist_listing: Optional[
        Annotated[
            Union[
                "RelistListingRelistListingRelistListingSuccess",
                "RelistListingRelistListingRelistListingValidationError",
                "RelistListingRelistListingRelistListingValidationSuccess",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="relistListing")


class RelistListingRelistListingRelistListingSuccess(BaseModel):
    typename__: Literal["RelistListingSuccess"] = Field(alias="__typename")
    listing: "RelistListingRelistListingRelistListingSuccessListing"
    listing_fees: Optional[
        list["RelistListingRelistListingRelistListingSuccessListingFees"]
    ] = Field(alias="listingFees")
    warnings: Optional[list["RelistListingRelistListingRelistListingSuccessWarnings"]]


class RelistListingRelistListingRelistListingSuccessListing(BaseModel):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "RelistListingRelistListingRelistListingSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[list["RelistListingRelistListingRelistListingSuccessListingItems"]]
    listing_terms: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class RelistListingRelistListingRelistListingSuccessListingSellerProduct(BaseModel):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list[
            "RelistListingRelistListingRelistListingSuccessListingSellerProductAspects"
        ]
    ]
    images: Optional[
        list["RelistListingRelistListingRelistListingSuccessListingSellerProductImages"]
    ]
    categories: Optional[
        "RelistListingRelistListingRelistListingSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "RelistListingRelistListingRelistListingSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class RelistListingRelistListingRelistListingSuccessListingSellerProductAspects(
    BaseModel
):
    name: Optional[str]
    values: Optional[list[str]]


class RelistListingRelistListingRelistListingSuccessListingSellerProductImages(
    BaseModel
):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")


class RelistListingRelistListingRelistListingSuccessListingSellerProductCategories(
    BaseModel
):
    primary_category: "RelistListingRelistListingRelistListingSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )


class RelistListingRelistListingRelistListingSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class RelistListingRelistListingRelistListingSuccessListingSellerProductItemCondition(
    BaseModel
):
    item_condition_id: str = Field(alias="itemConditionId")


class RelistListingRelistListingRelistListingSuccessListingItems(BaseModel):
    sku: Optional[str]
    item_terms: Optional[
        "RelistListingRelistListingRelistListingSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")


class RelistListingRelistListingRelistListingSuccessListingItemsItemTerms(BaseModel):
    availability: Optional[
        "RelistListingRelistListingRelistListingSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "RelistListingRelistListingRelistListingSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")


class RelistListingRelistListingRelistListingSuccessListingItemsItemTermsAvailability(
    BaseModel
):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class RelistListingRelistListingRelistListingSuccessListingItemsItemTermsPricingTerms(
    BaseModel
):
    fixed_price: Optional[
        "RelistListingRelistListingRelistListingSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")


class RelistListingRelistListingRelistListingSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "RelistListingRelistListingRelistListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class RelistListingRelistListingRelistListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingSuccessListingListingTerms(BaseModel):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "RelistListingRelistListingRelistListingSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "RelistListingRelistListingRelistListingSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")
    listing_format: Optional[ListingFormatType] = Field(alias="listingFormat")
    lifecycle_terms: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsLifecycleTerms"
    ] = Field(alias="lifecycleTerms")
    best_offer_terms: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTerms"
    ] = Field(alias="bestOfferTerms")
    item_location: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsItemLocation"
    ] = Field(alias="itemLocation")


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    package_specifications: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")
    digital_delivery_supported: Optional[bool] = Field(alias="digitalDeliverySupported")
    free_shipping_available: Optional[bool] = Field(alias="freeShippingAvailable")
    global_shipping_supported: Optional[bool] = Field(alias="globalShippingSupported")
    in_store_pickup_supported: Optional[bool] = Field(alias="inStorePickupSupported")


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    package_dimensions: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")
    package_weight: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    length: Optional[float]
    width: Optional[float]
    height: Optional[float]


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    major_unit: Optional[int] = Field(alias="majorUnit")
    minor_unit: Optional[int] = Field(alias="minorUnit")


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")
    buyer_responsible_for_shipping: Optional[bool] = Field(
        alias="buyerResponsibleForShipping"
    )


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]
    additional_unit_shipping_cost_amount: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesAdditionalUnitShippingCostAmount"
    ] = Field(alias="additionalUnitShippingCostAmount")
    included_ship_to_locations: Optional[
        list[
            "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesIncludedShipToLocations"
        ]
    ] = Field(alias="includedShipToLocations")
    shipping_cost_amount: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingCostAmount"
    ] = Field(alias="shippingCostAmount")
    shipping_service: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingService"
    ] = Field(alias="shippingService")


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesAdditionalUnitShippingCostAmount(
    BaseModel
):
    original: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesAdditionalUnitShippingCostAmountOriginal"
    ]


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesAdditionalUnitShippingCostAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesIncludedShipToLocations(
    BaseModel
):
    continent: Optional[ContinentCode]
    country: Optional[CountryAlpha2Code]
    seller_shipping_region: Optional[SellerShippingRegionCode] = Field(
        alias="sellerShippingRegion"
    )


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingCostAmount(
    BaseModel
):
    original: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingCostAmountOriginal"
    ]


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingCostAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingService(
    BaseModel
):
    shipping_service_code: str = Field(alias="shippingServiceCode")
    display_name: Optional[str] = Field(alias="displayName")
    expedited_service: Optional[bool] = Field(alias="expeditedService")
    max_estimated_delivery_time_hours: Optional[int] = Field(
        alias="maxEstimatedDeliveryTimeHours"
    )
    min_estimated_delivery_time_hours: Optional[int] = Field(
        alias="minEstimatedDeliveryTimeHours"
    )


class RelistListingRelistListingRelistListingSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class RelistListingRelistListingRelistListingSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")


class RelistListingRelistListingRelistListingSuccessListingListingTermsLifecycleTerms(
    BaseModel
):
    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays"
    )
    start_at: Optional[str] = Field(alias="startAt")
    created_at: Optional[str] = Field(alias="createdAt")
    actual_end_at: Optional[str] = Field(alias="actualEndAt")
    end_listing_reason: Optional[EndListingReason] = Field(alias="endListingReason")
    scheduled_end_at: Optional[str] = Field(alias="scheduledEndAt")
    listing_status: Optional[ListingStatusEnum] = Field(alias="listingStatus")


class RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTerms(
    BaseModel
):
    accept_best_offer: Optional[bool] = Field(alias="acceptBestOffer")
    auto_accept_threshold_amount: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount"
    ] = Field(alias="autoAcceptThresholdAmount")
    auto_decline_threshold_amount: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount"
    ] = Field(alias="autoDeclineThresholdAmount")


class RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount(
    BaseModel
):
    original: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal"
    ]


class RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount(
    BaseModel
):
    original: Optional[
        "RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal"
    ]


class RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingSuccessListingListingTermsItemLocation(
    BaseModel
):
    country: Optional[CountryAlpha2Code]
    postal_code: Optional[str] = Field(alias="postalCode")
    location: Optional[str]


class RelistListingRelistListingRelistListingSuccessListingFees(BaseModel):
    listing_fee_type: Optional[ListingFeeType] = Field(alias="listingFeeType")
    fee_amount: Optional[
        "RelistListingRelistListingRelistListingSuccessListingFeesFeeAmount"
    ] = Field(alias="feeAmount")
    promotional_discount: Optional[
        "RelistListingRelistListingRelistListingSuccessListingFeesPromotionalDiscount"
    ] = Field(alias="promotionalDiscount")


class RelistListingRelistListingRelistListingSuccessListingFeesFeeAmount(BaseModel):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingSuccessListingFeesPromotionalDiscount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingSuccessWarnings(BaseModel):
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
            "RelistListingRelistListingRelistListingSuccessWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class RelistListingRelistListingRelistListingSuccessWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class RelistListingRelistListingRelistListingValidationError(BaseModel):
    typename__: Literal["RelistListingValidationError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list["RelistListingRelistListingRelistListingValidationErrorViolations"]
    warnings: Optional[
        list["RelistListingRelistListingRelistListingValidationErrorWarnings"]
    ]


class RelistListingRelistListingRelistListingValidationErrorViolations(BaseModel):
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
            "RelistListingRelistListingRelistListingValidationErrorViolationsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class RelistListingRelistListingRelistListingValidationErrorViolationsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class RelistListingRelistListingRelistListingValidationErrorWarnings(BaseModel):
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
            "RelistListingRelistListingRelistListingValidationErrorWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class RelistListingRelistListingRelistListingValidationErrorWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class RelistListingRelistListingRelistListingValidationSuccess(BaseModel):
    typename__: Literal["RelistListingValidationSuccess"] = Field(alias="__typename")
    listing: "RelistListingRelistListingRelistListingValidationSuccessListing"
    listing_fees: Optional[
        list["RelistListingRelistListingRelistListingValidationSuccessListingFees"]
    ] = Field(alias="listingFees")
    warnings: Optional[
        list["RelistListingRelistListingRelistListingValidationSuccessWarnings"]
    ]


class RelistListingRelistListingRelistListingValidationSuccessListing(BaseModel):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[
        list["RelistListingRelistListingRelistListingValidationSuccessListingItems"]
    ]
    listing_terms: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class RelistListingRelistListingRelistListingValidationSuccessListingSellerProduct(
    BaseModel
):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list[
            "RelistListingRelistListingRelistListingValidationSuccessListingSellerProductAspects"
        ]
    ]
    images: Optional[
        list[
            "RelistListingRelistListingRelistListingValidationSuccessListingSellerProductImages"
        ]
    ]
    categories: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class RelistListingRelistListingRelistListingValidationSuccessListingSellerProductAspects(
    BaseModel
):
    name: Optional[str]
    values: Optional[list[str]]


class RelistListingRelistListingRelistListingValidationSuccessListingSellerProductImages(
    BaseModel
):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")


class RelistListingRelistListingRelistListingValidationSuccessListingSellerProductCategories(
    BaseModel
):
    primary_category: "RelistListingRelistListingRelistListingValidationSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )


class RelistListingRelistListingRelistListingValidationSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class RelistListingRelistListingRelistListingValidationSuccessListingSellerProductItemCondition(
    BaseModel
):
    item_condition_id: str = Field(alias="itemConditionId")


class RelistListingRelistListingRelistListingValidationSuccessListingItems(BaseModel):
    sku: Optional[str]
    item_terms: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")


class RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTerms(
    BaseModel
):
    availability: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")


class RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsAvailability(
    BaseModel
):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsPricingTerms(
    BaseModel
):
    fixed_price: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")


class RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingValidationSuccessListingListingTerms(
    BaseModel
):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")
    listing_format: Optional[ListingFormatType] = Field(alias="listingFormat")
    lifecycle_terms: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsLifecycleTerms"
    ] = Field(alias="lifecycleTerms")
    best_offer_terms: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTerms"
    ] = Field(alias="bestOfferTerms")
    item_location: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsItemLocation"
    ] = Field(alias="itemLocation")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    package_specifications: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")
    digital_delivery_supported: Optional[bool] = Field(alias="digitalDeliverySupported")
    free_shipping_available: Optional[bool] = Field(alias="freeShippingAvailable")
    global_shipping_supported: Optional[bool] = Field(alias="globalShippingSupported")
    in_store_pickup_supported: Optional[bool] = Field(alias="inStorePickupSupported")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    package_dimensions: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")
    package_weight: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    length: Optional[float]
    width: Optional[float]
    height: Optional[float]


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    major_unit: Optional[int] = Field(alias="majorUnit")
    minor_unit: Optional[int] = Field(alias="minorUnit")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsLifecycleTerms(
    BaseModel
):
    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays"
    )
    start_at: Optional[str] = Field(alias="startAt")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTerms(
    BaseModel
):
    accept_best_offer: Optional[bool] = Field(alias="acceptBestOffer")
    auto_accept_threshold_amount: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount"
    ] = Field(alias="autoAcceptThresholdAmount")
    auto_decline_threshold_amount: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount"
    ] = Field(alias="autoDeclineThresholdAmount")


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount(
    BaseModel
):
    original: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal"
    ]


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount(
    BaseModel
):
    original: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal"
    ]


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingValidationSuccessListingListingTermsItemLocation(
    BaseModel
):
    country: Optional[CountryAlpha2Code]
    postal_code: Optional[str] = Field(alias="postalCode")
    location: Optional[str]


class RelistListingRelistListingRelistListingValidationSuccessListingFees(BaseModel):
    listing_fee_type: Optional[ListingFeeType] = Field(alias="listingFeeType")
    fee_amount: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingFeesFeeAmount"
    ] = Field(alias="feeAmount")
    promotional_discount: Optional[
        "RelistListingRelistListingRelistListingValidationSuccessListingFeesPromotionalDiscount"
    ] = Field(alias="promotionalDiscount")


class RelistListingRelistListingRelistListingValidationSuccessListingFeesFeeAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingValidationSuccessListingFeesPromotionalDiscount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class RelistListingRelistListingRelistListingValidationSuccessWarnings(BaseModel):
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
            "RelistListingRelistListingRelistListingValidationSuccessWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class RelistListingRelistListingRelistListingValidationSuccessWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


RelistListing.model_rebuild()
RelistListingRelistListingRelistListingSuccess.model_rebuild()
RelistListingRelistListingRelistListingSuccessListing.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingSellerProduct.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingSellerProductCategories.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingItems.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingItemsItemTerms.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingItemsItemTermsPricingTerms.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTerms.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesAdditionalUnitShippingCostAmount.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingCostAmount.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTerms.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount.model_rebuild()
RelistListingRelistListingRelistListingSuccessListingFees.model_rebuild()
RelistListingRelistListingRelistListingSuccessWarnings.model_rebuild()
RelistListingRelistListingRelistListingValidationError.model_rebuild()
RelistListingRelistListingRelistListingValidationErrorViolations.model_rebuild()
RelistListingRelistListingRelistListingValidationErrorWarnings.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccess.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListing.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingSellerProduct.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingSellerProductCategories.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingItems.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTerms.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsPricingTerms.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingListingTerms.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTerms.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessListingFees.model_rebuild()
RelistListingRelistListingRelistListingValidationSuccessWarnings.model_rebuild()
