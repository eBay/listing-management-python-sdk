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
    CurrencyAlpha3Code,
    ListingFeeDiscount,
    ListingFeeType,
    ListingMarketplace,
    ListingPackageType,
    ListingPaymentMethod,
    ListingTimeDuration,
    MeasurementSystem,
)


class UpdateListing(BaseModel):
    update_listing: Optional[
        Annotated[
            Union[
                "UpdateListingUpdateListingUpdateListingSuccess",
                "UpdateListingUpdateListingUpdateListingValidationError",
                "UpdateListingUpdateListingUpdateListingValidationSuccess",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="updateListing")


class UpdateListingUpdateListingUpdateListingSuccess(BaseModel):
    typename__: Literal["UpdateListingSuccess"] = Field(alias="__typename")
    listing_discount: Optional[list[ListingFeeDiscount]] = Field(
        alias="listingDiscount"
    )
    listing_fees: Optional[
        list["UpdateListingUpdateListingUpdateListingSuccessListingFees"]
    ] = Field(alias="listingFees")
    warnings: Optional[list["UpdateListingUpdateListingUpdateListingSuccessWarnings"]]
    listing: "UpdateListingUpdateListingUpdateListingSuccessListing"


class UpdateListingUpdateListingUpdateListingSuccessListingFees(BaseModel):
    fee_amount: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingFeesFeeAmount"
    ] = Field(alias="feeAmount")
    listing_fee_type: Optional[ListingFeeType] = Field(alias="listingFeeType")
    promotional_discount: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingFeesPromotionalDiscount"
    ] = Field(alias="promotionalDiscount")


class UpdateListingUpdateListingUpdateListingSuccessListingFeesFeeAmount(BaseModel):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateListingUpdateListingUpdateListingSuccessListingFeesPromotionalDiscount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateListingUpdateListingUpdateListingSuccessWarnings(BaseModel):
    typename__: Literal[
        "ListingValidationWarning",
        "ListingWarning",
        "StandardListingWarning",
        "SubsidiaryListingWarning",
    ] = Field(alias="__typename")
    additional_information: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingSuccessWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")
    warning_message: str = Field(alias="warningMessage")
    warning_code: str = Field(alias="warningCode")


class UpdateListingUpdateListingUpdateListingSuccessWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class UpdateListingUpdateListingUpdateListingSuccessListing(BaseModel):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[list["UpdateListingUpdateListingUpdateListingSuccessListingItems"]]
    listing_terms: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class UpdateListingUpdateListingUpdateListingSuccessListingSellerProduct(BaseModel):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingSuccessListingSellerProductAspects"
        ]
    ]
    images: Optional[
        list["UpdateListingUpdateListingUpdateListingSuccessListingSellerProductImages"]
    ]
    categories: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class UpdateListingUpdateListingUpdateListingSuccessListingSellerProductAspects(
    BaseModel
):
    name: Optional[str]
    values: Optional[list[str]]


class UpdateListingUpdateListingUpdateListingSuccessListingSellerProductImages(
    BaseModel
):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")
    external_image_url: Optional[str] = Field(alias="externalImageUrl")
    order: Optional[int]


class UpdateListingUpdateListingUpdateListingSuccessListingSellerProductCategories(
    BaseModel
):
    primary_category: "UpdateListingUpdateListingUpdateListingSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )
    secondary_category: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingSellerProductCategoriesSecondaryCategory"
    ] = Field(alias="secondaryCategory")


class UpdateListingUpdateListingUpdateListingSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class UpdateListingUpdateListingUpdateListingSuccessListingSellerProductCategoriesSecondaryCategory(
    BaseModel
):
    id: str


class UpdateListingUpdateListingUpdateListingSuccessListingSellerProductItemCondition(
    BaseModel
):
    item_condition_id: str = Field(alias="itemConditionId")


class UpdateListingUpdateListingUpdateListingSuccessListingItems(BaseModel):
    sku: Optional[str]
    item_id: Optional[str] = Field(alias="itemId")
    item_terms: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")


class UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTerms(BaseModel):
    availability: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")


class UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsAvailability(
    BaseModel
):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsPricingTerms(
    BaseModel
):
    fixed_price: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")


class UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UpdateListingUpdateListingUpdateListingSuccessListingListingTerms(BaseModel):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    digital_delivery_supported: Optional[bool] = Field(alias="digitalDeliverySupported")
    free_shipping_available: Optional[bool] = Field(alias="freeShippingAvailable")
    global_shipping_supported: Optional[bool] = Field(alias="globalShippingSupported")
    in_store_pickup_supported: Optional[bool] = Field(alias="inStorePickupSupported")
    package_specifications: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    irregular_package: Optional[bool] = Field(alias="irregularPackage")
    listing_package_type: Optional[ListingPackageType] = Field(
        alias="listingPackageType"
    )
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )
    package_weight: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    package_dimensions: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    minor_unit: Optional[int] = Field(alias="minorUnit")
    major_unit: Optional[int] = Field(alias="majorUnit")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    height: Optional[float]
    length: Optional[float]
    width: Optional[float]


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]
    shipping_service: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingService"
    ] = Field(alias="shippingService")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingService(
    BaseModel
):
    shipping_service_code: str = Field(alias="shippingServiceCode")
    display_name: Optional[str] = Field(alias="displayName")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    business_policy: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsPaymentTermsBusinessPolicy"
    ] = Field(alias="businessPolicy")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")
    listing_payment_methods: Optional[list[ListingPaymentMethod]] = Field(
        alias="listingPaymentMethods"
    )
    motor_vehicle_deposit: Optional[
        "UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsPaymentTermsMotorVehicleDeposit"
    ] = Field(alias="motorVehicleDeposit")
    payment_instructions: Optional[str] = Field(alias="paymentInstructions")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    business_policy_id: str = Field(alias="businessPolicyId")


class UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsPaymentTermsMotorVehicleDeposit(
    BaseModel
):
    days_to_make_full_payment: Optional[ListingTimeDuration] = Field(
        alias="daysToMakeFullPayment"
    )
    deposit_required: Optional[bool] = Field(alias="depositRequired")


class UpdateListingUpdateListingUpdateListingValidationError(BaseModel):
    typename__: Literal["UpdateListingValidationError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list["UpdateListingUpdateListingUpdateListingValidationErrorViolations"]
    warnings: Optional[
        list["UpdateListingUpdateListingUpdateListingValidationErrorWarnings"]
    ]


class UpdateListingUpdateListingUpdateListingValidationErrorViolations(BaseModel):
    typename__: Literal[
        "ListingValidationRuleViolation",
        "StandardListingValidationRuleViolation",
        "SubsidiaryListingViolation",
    ] = Field(alias="__typename")
    input_path: list[str] = Field(alias="inputPath")
    additional_information: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingValidationErrorViolationsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")
    violation_code: str = Field(alias="violationCode")
    violation_description: str = Field(alias="violationDescription")


class UpdateListingUpdateListingUpdateListingValidationErrorViolationsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class UpdateListingUpdateListingUpdateListingValidationErrorWarnings(BaseModel):
    typename__: Literal[
        "ListingValidationWarning",
        "ListingWarning",
        "StandardListingWarning",
        "SubsidiaryListingWarning",
    ] = Field(alias="__typename")
    additional_information: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingValidationErrorWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")
    warning_code: str = Field(alias="warningCode")
    warning_message: str = Field(alias="warningMessage")


class UpdateListingUpdateListingUpdateListingValidationErrorWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class UpdateListingUpdateListingUpdateListingValidationSuccess(BaseModel):
    typename__: Literal["UpdateListingValidationSuccess"] = Field(alias="__typename")
    listing_discount: Optional[list[ListingFeeDiscount]] = Field(
        alias="listingDiscount"
    )
    listing_fees: Optional[
        list["UpdateListingUpdateListingUpdateListingValidationSuccessListingFees"]
    ] = Field(alias="listingFees")
    warnings: Optional[
        list["UpdateListingUpdateListingUpdateListingValidationSuccessWarnings"]
    ]
    listing: "UpdateListingUpdateListingUpdateListingValidationSuccessListing"


class UpdateListingUpdateListingUpdateListingValidationSuccessListingFees(BaseModel):
    fee_amount: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingFeesFeeAmount"
    ] = Field(alias="feeAmount")
    listing_fee_type: Optional[ListingFeeType] = Field(alias="listingFeeType")
    promotional_discount: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingFeesPromotionalDiscount"
    ] = Field(alias="promotionalDiscount")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingFeesFeeAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateListingUpdateListingUpdateListingValidationSuccessListingFeesPromotionalDiscount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateListingUpdateListingUpdateListingValidationSuccessWarnings(BaseModel):
    typename__: Literal[
        "ListingValidationWarning",
        "ListingWarning",
        "StandardListingWarning",
        "SubsidiaryListingWarning",
    ] = Field(alias="__typename")
    additional_information: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingValidationSuccessWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")
    warning_message: str = Field(alias="warningMessage")
    warning_code: str = Field(alias="warningCode")


class UpdateListingUpdateListingUpdateListingValidationSuccessWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class UpdateListingUpdateListingUpdateListingValidationSuccessListing(BaseModel):
    listing_id: str = Field(alias="listingId")
    sku: Optional[str]
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: Optional[
        list["UpdateListingUpdateListingUpdateListingValidationSuccessListingItems"]
    ]
    listing_terms: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTerms"
    ] = Field(alias="listingTerms")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProduct(
    BaseModel
):
    title: Optional[str]
    description: Optional[str]
    aspects: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductAspects"
        ]
    ]
    images: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductImages"
        ]
    ]
    categories: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductCategories"
    ]
    item_condition: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductItemCondition"
    ] = Field(alias="itemCondition")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductAspects(
    BaseModel
):
    name: Optional[str]
    values: Optional[list[str]]


class UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductImages(
    BaseModel
):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")
    external_image_url: Optional[str] = Field(alias="externalImageUrl")
    order: Optional[int]


class UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductCategories(
    BaseModel
):
    primary_category: "UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductCategoriesPrimaryCategory" = Field(
        alias="primaryCategory"
    )
    secondary_category: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductCategoriesSecondaryCategory"
    ] = Field(alias="secondaryCategory")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductCategoriesPrimaryCategory(
    BaseModel
):
    id: str


class UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductCategoriesSecondaryCategory(
    BaseModel
):
    id: str


class UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductItemCondition(
    BaseModel
):
    item_condition_id: str = Field(alias="itemConditionId")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingItems(BaseModel):
    sku: Optional[str]
    item_id: Optional[str] = Field(alias="itemId")
    item_terms: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTerms"
    ] = Field(alias="itemTerms")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTerms(
    BaseModel
):
    availability: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsAvailability"
    ]
    pricing_terms: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsPricingTerms"
    ] = Field(alias="pricingTerms")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsAvailability(
    BaseModel
):
    quantity_available: Optional[int] = Field(alias="quantityAvailable")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsPricingTerms(
    BaseModel
):
    fixed_price: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice"
    ] = Field(alias="fixedPrice")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice(
    BaseModel
):
    original: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal"
    ]


class UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPriceOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTerms(
    BaseModel
):
    fulfillment_terms: Optional[
        Annotated[
            Union[
                "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsBusinessPolicy",
                "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="fulfillmentTerms")
    payment_terms: Optional[
        Annotated[
            Union[
                "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsBusinessPolicy",
                "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="paymentTerms")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms(
    BaseModel
):
    typename__: Literal["FulfillmentTerms"] = Field(alias="__typename")
    digital_delivery_supported: Optional[bool] = Field(alias="digitalDeliverySupported")
    free_shipping_available: Optional[bool] = Field(alias="freeShippingAvailable")
    global_shipping_supported: Optional[bool] = Field(alias="globalShippingSupported")
    in_store_pickup_supported: Optional[bool] = Field(alias="inStorePickupSupported")
    package_specifications: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications(
    BaseModel
):
    irregular_package: Optional[bool] = Field(alias="irregularPackage")
    listing_package_type: Optional[ListingPackageType] = Field(
        alias="listingPackageType"
    )
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )
    package_weight: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")
    package_dimensions: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    minor_unit: Optional[int] = Field(alias="minorUnit")
    major_unit: Optional[int] = Field(alias="majorUnit")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    height: Optional[float]
    length: Optional[float]
    width: Optional[float]


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms(
    BaseModel
):
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    shipping_services: Optional[
        list[
            "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices"
        ]
    ] = Field(alias="shippingServices")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices(
    BaseModel
):
    rank: Optional[int]
    shipping_service: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingService"
    ] = Field(alias="shippingService")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServicesShippingService(
    BaseModel
):
    shipping_service_code: str = Field(alias="shippingServiceCode")
    display_name: Optional[str] = Field(alias="displayName")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    typename__: Literal["BusinessPolicy"] = Field(alias="__typename")
    business_policy_id: str = Field(alias="businessPolicyId")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms(
    BaseModel
):
    typename__: Literal["PaymentTerms"] = Field(alias="__typename")
    business_policy: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsPaymentTermsBusinessPolicy"
    ] = Field(alias="businessPolicy")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")
    listing_payment_methods: Optional[list[ListingPaymentMethod]] = Field(
        alias="listingPaymentMethods"
    )
    motor_vehicle_deposit: Optional[
        "UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsPaymentTermsMotorVehicleDeposit"
    ] = Field(alias="motorVehicleDeposit")
    payment_instructions: Optional[str] = Field(alias="paymentInstructions")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsPaymentTermsBusinessPolicy(
    BaseModel
):
    business_policy_id: str = Field(alias="businessPolicyId")


class UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsPaymentTermsMotorVehicleDeposit(
    BaseModel
):
    days_to_make_full_payment: Optional[ListingTimeDuration] = Field(
        alias="daysToMakeFullPayment"
    )
    deposit_required: Optional[bool] = Field(alias="depositRequired")


UpdateListing.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccess.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingFees.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessWarnings.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListing.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingSellerProduct.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingSellerProductCategories.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingItems.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsPricingTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingListingTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices.model_rebuild()
UpdateListingUpdateListingUpdateListingSuccessListingListingTermsPaymentTermsPaymentTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationError.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationErrorViolations.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationErrorWarnings.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccess.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingFees.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessWarnings.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListing.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProduct.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingSellerProductCategories.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingItems.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsPricingTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingItemsItemTermsPricingTermsFixedPrice.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsPackageSpecifications.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTerms.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsFulfillmentTermsFulfillmentTermsShippingTermsShippingServices.model_rebuild()
UpdateListingUpdateListingUpdateListingValidationSuccessListingListingTermsPaymentTermsPaymentTerms.model_rebuild()
