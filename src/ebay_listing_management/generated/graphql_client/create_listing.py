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
    BusinessPolicyMarketplace,
    CountryAlpha2Code,
    CurrencyAlpha3Code,
    ListingDurationInDays,
    ListingFeeType,
    ListingFormatType,
    ListingMarketplace,
    ListingPackageType,
    ListingTimeDuration,
    MeasurementSystem,
)


class CreateListing(BaseModel):
    create_listing: Optional[
        Annotated[
            Union[
                "CreateListingCreateListingCreateListingSuccess",
                "CreateListingCreateListingCreateListingValidationError",
                "CreateListingCreateListingCreateListingValidationSuccess",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="createListing")


class CreateListingCreateListingCreateListingSuccess(BaseModel):
    typename__: Literal["CreateListingSuccess"] = Field(alias="__typename")
    listing: "CreateListingCreateListingCreateListingSuccessListing"
    listing_fees: Optional[
        list["CreateListingCreateListingCreateListingSuccessListingFees"]
    ] = Field(alias="listingFees")
    warnings: Optional[list["CreateListingCreateListingCreateListingSuccessWarnings"]]


class CreateListingCreateListingCreateListingSuccessListing(BaseModel):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "CreateListingCreateListingCreateListingSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[list["CreateListingCreateListingCreateListingSuccessListingItems"]]
    listing_terms: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class CreateListingCreateListingCreateListingSuccessListingSellerProduct(BaseModel):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list[
            "CreateListingCreateListingCreateListingSuccessListingSellerProductAspects"
        ]
    ]
    images: Optional[
        list["CreateListingCreateListingCreateListingSuccessListingSellerProductImages"]
    ]
    categories: Optional[
        "CreateListingCreateListingCreateListingSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "CreateListingCreateListingCreateListingSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class CreateListingCreateListingCreateListingSuccessListingSellerProductAspects(
    BaseModel
):
    name: Optional[str]
    values: Optional[list[str]]


class CreateListingCreateListingCreateListingSuccessListingSellerProductImages(
    BaseModel
):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")


class CreateListingCreateListingCreateListingSuccessListingSellerProductCategories(
    BaseModel
):
    primary_category: "CreateListingCreateListingCreateListingSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )


class CreateListingCreateListingCreateListingSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class CreateListingCreateListingCreateListingSuccessListingSellerProductItemCondition(
    BaseModel
):
    item_condition_id: str = Field(alias="itemConditionId")


class CreateListingCreateListingCreateListingSuccessListingItems(BaseModel):
    sku: Optional[str]
    item_terms: Optional[
        "CreateListingCreateListingCreateListingSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")


class CreateListingCreateListingCreateListingSuccessListingItemsItemTerms(BaseModel):
    availability: Optional[
        "CreateListingCreateListingCreateListingSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "CreateListingCreateListingCreateListingSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")


class CreateListingCreateListingCreateListingSuccessListingItemsItemTermsAvailability(
    BaseModel
):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class CreateListingCreateListingCreateListingSuccessListingItemsItemTermsPricingTerms(
    BaseModel
):
    fixed_price: Optional[
        "CreateListingCreateListingCreateListingSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")


class CreateListingCreateListingCreateListingSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "CreateListingCreateListingCreateListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class CreateListingCreateListingCreateListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingSuccessListingListingTerms(BaseModel):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "CreateListingCreateListingCreateListingSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "CreateListingCreateListingCreateListingSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")
    listing_format: Optional[ListingFormatType] = Field(alias="listingFormat")
    lifecycle_terms: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsLifecycleTerms"
    ] = Field(alias="lifecycleTerms")
    best_offer_terms: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTerms"
    ] = Field(alias="bestOfferTerms")
    item_location: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsItemLocation"
    ] = Field(alias="itemLocation")


class CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")
    description: Optional[str]
    marketplace: Optional[BusinessPolicyMarketplace]
    name: Optional[str]


class CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    package_specifications: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")
    digital_delivery_supported: Optional[bool] = Field(alias="digitalDeliverySupported")
    global_shipping_supported: Optional[bool] = Field(alias="globalShippingSupported")
    free_shipping_available: Optional[bool] = Field(alias="freeShippingAvailable")
    in_store_pickup_supported: Optional[bool] = Field(alias="inStorePickupSupported")


class CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    package_dimensions: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")
    package_weight: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )
    irregular_package: Optional[bool] = Field(alias="irregularPackage")
    listing_package_type: Optional[ListingPackageType] = Field(
        alias="listingPackageType"
    )


class CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    length: Optional[float]
    width: Optional[float]
    height: Optional[float]


class CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    major_unit: Optional[int] = Field(alias="majorUnit")
    minor_unit: Optional[int] = Field(alias="minorUnit")


class CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")


class CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]


class CreateListingCreateListingCreateListingSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class CreateListingCreateListingCreateListingSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")


class CreateListingCreateListingCreateListingSuccessListingListingTermsLifecycleTerms(
    BaseModel
):
    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays"
    )
    start_at: Optional[str] = Field(alias="startAt")


class CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTerms(
    BaseModel
):
    accept_best_offer: Optional[bool] = Field(alias="acceptBestOffer")
    auto_accept_threshold_amount: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount"
    ] = Field(alias="autoAcceptThresholdAmount")
    auto_decline_threshold_amount: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount"
    ] = Field(alias="autoDeclineThresholdAmount")


class CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount(
    BaseModel
):
    original: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal"
    ]


class CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount(
    BaseModel
):
    original: Optional[
        "CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal"
    ]


class CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingSuccessListingListingTermsItemLocation(
    BaseModel
):
    country: Optional[CountryAlpha2Code]
    postal_code: Optional[str] = Field(alias="postalCode")
    location: Optional[str]


class CreateListingCreateListingCreateListingSuccessListingFees(BaseModel):
    listing_fee_type: Optional[ListingFeeType] = Field(alias="listingFeeType")
    fee_amount: Optional[
        "CreateListingCreateListingCreateListingSuccessListingFeesFeeAmount"
    ] = Field(alias="feeAmount")
    promotional_discount: Optional[
        "CreateListingCreateListingCreateListingSuccessListingFeesPromotionalDiscount"
    ] = Field(alias="promotionalDiscount")


class CreateListingCreateListingCreateListingSuccessListingFeesFeeAmount(BaseModel):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingSuccessListingFeesPromotionalDiscount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingSuccessWarnings(BaseModel):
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
            "CreateListingCreateListingCreateListingSuccessWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class CreateListingCreateListingCreateListingSuccessWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class CreateListingCreateListingCreateListingValidationError(BaseModel):
    typename__: Literal["CreateListingValidationError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list["CreateListingCreateListingCreateListingValidationErrorViolations"]
    warnings: Optional[
        list["CreateListingCreateListingCreateListingValidationErrorWarnings"]
    ]


class CreateListingCreateListingCreateListingValidationErrorViolations(BaseModel):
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
            "CreateListingCreateListingCreateListingValidationErrorViolationsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class CreateListingCreateListingCreateListingValidationErrorViolationsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class CreateListingCreateListingCreateListingValidationErrorWarnings(BaseModel):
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
            "CreateListingCreateListingCreateListingValidationErrorWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class CreateListingCreateListingCreateListingValidationErrorWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class CreateListingCreateListingCreateListingValidationSuccess(BaseModel):
    typename__: Literal["CreateListingValidationSuccess"] = Field(alias="__typename")
    listing: "CreateListingCreateListingCreateListingValidationSuccessListing"
    listing_fees: Optional[
        list["CreateListingCreateListingCreateListingValidationSuccessListingFees"]
    ] = Field(alias="listingFees")
    warnings: Optional[
        list["CreateListingCreateListingCreateListingValidationSuccessWarnings"]
    ]


class CreateListingCreateListingCreateListingValidationSuccessListing(BaseModel):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[
        list["CreateListingCreateListingCreateListingValidationSuccessListingItems"]
    ]
    listing_terms: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class CreateListingCreateListingCreateListingValidationSuccessListingSellerProduct(
    BaseModel
):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list[
            "CreateListingCreateListingCreateListingValidationSuccessListingSellerProductAspects"
        ]
    ]
    images: Optional[
        list[
            "CreateListingCreateListingCreateListingValidationSuccessListingSellerProductImages"
        ]
    ]
    categories: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class CreateListingCreateListingCreateListingValidationSuccessListingSellerProductAspects(
    BaseModel
):
    name: Optional[str]
    values: Optional[list[str]]


class CreateListingCreateListingCreateListingValidationSuccessListingSellerProductImages(
    BaseModel
):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")


class CreateListingCreateListingCreateListingValidationSuccessListingSellerProductCategories(
    BaseModel
):
    primary_category: "CreateListingCreateListingCreateListingValidationSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )


class CreateListingCreateListingCreateListingValidationSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class CreateListingCreateListingCreateListingValidationSuccessListingSellerProductItemCondition(
    BaseModel
):
    item_condition_id: str = Field(alias="itemConditionId")


class CreateListingCreateListingCreateListingValidationSuccessListingItems(BaseModel):
    sku: Optional[str]
    item_terms: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")


class CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTerms(
    BaseModel
):
    availability: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")


class CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsAvailability(
    BaseModel
):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsPricingTerms(
    BaseModel
):
    fixed_price: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")


class CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingValidationSuccessListingListingTerms(
    BaseModel
):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")
    listing_format: Optional[ListingFormatType] = Field(alias="listingFormat")
    lifecycle_terms: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsLifecycleTerms"
    ] = Field(alias="lifecycleTerms")
    best_offer_terms: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTerms"
    ] = Field(alias="bestOfferTerms")
    item_location: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsItemLocation"
    ] = Field(alias="itemLocation")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    package_specifications: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    package_dimensions: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")
    package_weight: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    length: Optional[float]
    width: Optional[float]
    height: Optional[float]


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    major_unit: Optional[int] = Field(alias="majorUnit")
    minor_unit: Optional[int] = Field(alias="minorUnit")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsLifecycleTerms(
    BaseModel
):
    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays"
    )
    start_at: Optional[str] = Field(alias="startAt")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTerms(
    BaseModel
):
    accept_best_offer: Optional[bool] = Field(alias="acceptBestOffer")
    auto_accept_threshold_amount: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount"
    ] = Field(alias="autoAcceptThresholdAmount")
    auto_decline_threshold_amount: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount"
    ] = Field(alias="autoDeclineThresholdAmount")


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount(
    BaseModel
):
    original: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal"
    ]


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount(
    BaseModel
):
    original: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal"
    ]


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingValidationSuccessListingListingTermsItemLocation(
    BaseModel
):
    country: Optional[CountryAlpha2Code]
    postal_code: Optional[str] = Field(alias="postalCode")
    location: Optional[str]


class CreateListingCreateListingCreateListingValidationSuccessListingFees(BaseModel):
    listing_fee_type: Optional[ListingFeeType] = Field(alias="listingFeeType")
    fee_amount: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingFeesFeeAmount"
    ] = Field(alias="feeAmount")
    promotional_discount: Optional[
        "CreateListingCreateListingCreateListingValidationSuccessListingFeesPromotionalDiscount"
    ] = Field(alias="promotionalDiscount")


class CreateListingCreateListingCreateListingValidationSuccessListingFeesFeeAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingValidationSuccessListingFeesPromotionalDiscount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class CreateListingCreateListingCreateListingValidationSuccessWarnings(BaseModel):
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
            "CreateListingCreateListingCreateListingValidationSuccessWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class CreateListingCreateListingCreateListingValidationSuccessWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


CreateListing.model_rebuild()
CreateListingCreateListingCreateListingSuccess.model_rebuild()
CreateListingCreateListingCreateListingSuccessListing.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingSellerProduct.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingSellerProductCategories.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingItems.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingItemsItemTerms.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingItemsItemTermsPricingTerms.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingListingTerms.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTerms.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount.model_rebuild()
CreateListingCreateListingCreateListingSuccessListingFees.model_rebuild()
CreateListingCreateListingCreateListingSuccessWarnings.model_rebuild()
CreateListingCreateListingCreateListingValidationError.model_rebuild()
CreateListingCreateListingCreateListingValidationErrorViolations.model_rebuild()
CreateListingCreateListingCreateListingValidationErrorWarnings.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccess.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListing.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingSellerProduct.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingSellerProductCategories.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingItems.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTerms.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsPricingTerms.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingListingTerms.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTerms.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessListingFees.model_rebuild()
CreateListingCreateListingCreateListingValidationSuccessWarnings.model_rebuild()
