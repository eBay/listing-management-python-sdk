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


class EndListing(BaseModel):
    end_listing: Optional[
        Annotated[
            Union[
                "EndListingEndListingEndListingSuccess",
                "EndListingEndListingEndListingValidationError",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="endListing")


class EndListingEndListingEndListingSuccess(BaseModel):
    typename__: Literal["EndListingSuccess"] = Field(alias="__typename")
    listing: "EndListingEndListingEndListingSuccessListing"
    warnings: Optional[list["EndListingEndListingEndListingSuccessWarnings"]]


class EndListingEndListingEndListingSuccessListing(BaseModel):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "EndListingEndListingEndListingSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[list["EndListingEndListingEndListingSuccessListingItems"]]
    listing_terms: Optional[
        "EndListingEndListingEndListingSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class EndListingEndListingEndListingSuccessListingSellerProduct(BaseModel):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list["EndListingEndListingEndListingSuccessListingSellerProductAspects"]
    ]
    images: Optional[
        list["EndListingEndListingEndListingSuccessListingSellerProductImages"]
    ]
    categories: Optional[
        "EndListingEndListingEndListingSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "EndListingEndListingEndListingSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class EndListingEndListingEndListingSuccessListingSellerProductAspects(BaseModel):
    name: Optional[str]
    values: Optional[list[str]]


class EndListingEndListingEndListingSuccessListingSellerProductImages(BaseModel):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")


class EndListingEndListingEndListingSuccessListingSellerProductCategories(BaseModel):
    primary_category: "EndListingEndListingEndListingSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )


class EndListingEndListingEndListingSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class EndListingEndListingEndListingSuccessListingSellerProductItemCondition(BaseModel):
    item_condition_id: str = Field(alias="itemConditionId")


class EndListingEndListingEndListingSuccessListingItems(BaseModel):
    sku: Optional[str]
    item_terms: Optional[
        "EndListingEndListingEndListingSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")
    item_id: Optional[str] = Field(alias="itemId")


class EndListingEndListingEndListingSuccessListingItemsItemTerms(BaseModel):
    availability: Optional[
        "EndListingEndListingEndListingSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "EndListingEndListingEndListingSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")


class EndListingEndListingEndListingSuccessListingItemsItemTermsAvailability(BaseModel):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class EndListingEndListingEndListingSuccessListingItemsItemTermsPricingTerms(BaseModel):
    fixed_price: Optional[
        "EndListingEndListingEndListingSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")


class EndListingEndListingEndListingSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "EndListingEndListingEndListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class EndListingEndListingEndListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class EndListingEndListingEndListingSuccessListingListingTerms(BaseModel):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "EndListingEndListingEndListingSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "EndListingEndListingEndListingSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")
    listing_format: Optional[ListingFormatType] = Field(alias="listingFormat")
    lifecycle_terms: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsLifecycleTerms"
    ] = Field(alias="lifecycleTerms")
    best_offer_terms: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsBestOfferTerms"
    ] = Field(alias="bestOfferTerms")
    item_location: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsItemLocation"
    ] = Field(alias="itemLocation")


class EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    package_specifications: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")
    digital_delivery_supported: Optional[bool] = Field(alias="digitalDeliverySupported")
    free_shipping_available: Optional[bool] = Field(alias="freeShippingAvailable")
    global_shipping_supported: Optional[bool] = Field(alias="globalShippingSupported")
    in_store_pickup_supported: Optional[bool] = Field(alias="inStorePickupSupported")


class EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    package_dimensions: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")
    package_weight: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )


class EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    length: Optional[float]
    width: Optional[float]
    height: Optional[float]


class EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    major_unit: Optional[int] = Field(alias="majorUnit")
    minor_unit: Optional[int] = Field(alias="minorUnit")


class EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")


class EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]


class EndListingEndListingEndListingSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class EndListingEndListingEndListingSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")


class EndListingEndListingEndListingSuccessListingListingTermsLifecycleTerms(BaseModel):
    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays"
    )
    start_at: Optional[str] = Field(alias="startAt")


class EndListingEndListingEndListingSuccessListingListingTermsBestOfferTerms(BaseModel):
    accept_best_offer: Optional[bool] = Field(alias="acceptBestOffer")
    auto_accept_threshold_amount: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount"
    ] = Field(alias="autoAcceptThresholdAmount")
    auto_decline_threshold_amount: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount"
    ] = Field(alias="autoDeclineThresholdAmount")


class EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount(
    BaseModel
):
    original: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal"
    ]


class EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount(
    BaseModel
):
    original: Optional[
        "EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal"
    ]


class EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class EndListingEndListingEndListingSuccessListingListingTermsItemLocation(BaseModel):
    country: Optional[CountryAlpha2Code]
    postal_code: Optional[str] = Field(alias="postalCode")
    location: Optional[str]


class EndListingEndListingEndListingSuccessWarnings(BaseModel):
    typename__: Literal[
        "ListingValidationWarning",
        "ListingWarning",
        "StandardListingWarning",
        "SubsidiaryListingWarning",
    ] = Field(alias="__typename")
    warning_code: str = Field(alias="warningCode")
    warning_message: str = Field(alias="warningMessage")
    additional_information: Optional[
        list["EndListingEndListingEndListingSuccessWarningsAdditionalInformation"]
    ] = Field(alias="additionalInformation")


class EndListingEndListingEndListingSuccessWarningsAdditionalInformation(BaseModel):
    name: str
    value: str


class EndListingEndListingEndListingValidationError(BaseModel):
    typename__: Literal["EndListingValidationError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list["EndListingEndListingEndListingValidationErrorViolations"]
    warnings: Optional[list["EndListingEndListingEndListingValidationErrorWarnings"]]


class EndListingEndListingEndListingValidationErrorViolations(BaseModel):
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
            "EndListingEndListingEndListingValidationErrorViolationsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class EndListingEndListingEndListingValidationErrorViolationsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class EndListingEndListingEndListingValidationErrorWarnings(BaseModel):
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
            "EndListingEndListingEndListingValidationErrorWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class EndListingEndListingEndListingValidationErrorWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


EndListing.model_rebuild()
EndListingEndListingEndListingSuccess.model_rebuild()
EndListingEndListingEndListingSuccessListing.model_rebuild()
EndListingEndListingEndListingSuccessListingSellerProduct.model_rebuild()
EndListingEndListingEndListingSuccessListingSellerProductCategories.model_rebuild()
EndListingEndListingEndListingSuccessListingItems.model_rebuild()
EndListingEndListingEndListingSuccessListingItemsItemTerms.model_rebuild()
EndListingEndListingEndListingSuccessListingItemsItemTermsPricingTerms.model_rebuild()
EndListingEndListingEndListingSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
EndListingEndListingEndListingSuccessListingListingTerms.model_rebuild()
EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
EndListingEndListingEndListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
EndListingEndListingEndListingSuccessListingListingTermsBestOfferTerms.model_rebuild()
EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoAcceptThresholdAmount.model_rebuild()
EndListingEndListingEndListingSuccessListingListingTermsBestOfferTermsAutoDeclineThresholdAmount.model_rebuild()
EndListingEndListingEndListingSuccessWarnings.model_rebuild()
EndListingEndListingEndListingValidationError.model_rebuild()
EndListingEndListingEndListingValidationErrorViolations.model_rebuild()
EndListingEndListingEndListingValidationErrorWarnings.model_rebuild()
