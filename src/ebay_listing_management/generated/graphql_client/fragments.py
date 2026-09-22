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

from typing import Optional

from pydantic import Field

from .base_model import BaseModel
from .enums import (
    BusinessPolicyMarketplace,
    ContinentCode,
    CountryAlpha2Code,
    CrossBorderTradingRegion,
    CurrencyAlpha3Code,
    DimensionUnitType,
    EndListingReason,
    ListingDurationInDays,
    ListingFormatType,
    ListingMarketplace,
    ListingPackageType,
    ListingRefundMethod,
    ListingStatusEnum,
    ListingTimeDuration,
    MeasurementSystem,
    SellerShippingRegionCode,
    WeightUnitType,
)


class ListingFields(BaseModel):
    seller_product: Optional["ListingFieldsSellerProduct"] = Field(
        alias="sellerProduct"
    )
    listing_id: str = Field(alias="listingId")
    marketplace: Optional[ListingMarketplace]
    listing_terms: Optional["ListingFieldsListingTerms"] = Field(alias="listingTerms")


class ListingFieldsSellerProduct(BaseModel):
    title: Optional[str]
    ebay_generated_title: Optional[str] = Field(alias="ebayGeneratedTitle")
    description: Optional[str]
    images: Optional[list["ListingFieldsSellerProductImages"]]


class ListingFieldsSellerProductImages(BaseModel):
    ebay_image_url: Optional[str] = Field(alias="ebayImageUrl")
    external_image_url: Optional[str] = Field(alias="externalImageUrl")
    order: Optional[int]


class ListingFieldsListingTerms(BaseModel):
    listing_format: Optional[ListingFormatType] = Field(alias="listingFormat")
    lifecycle_terms: Optional["ListingFieldsListingTermsLifecycleTerms"] = Field(
        alias="lifecycleTerms"
    )
    listing_fulfillment_terms: Optional[
        "ListingFieldsListingTermsListingFulfillmentTerms"
    ] = Field(alias="listingFulfillmentTerms")
    listing_return_terms: Optional["ListingFieldsListingTermsListingReturnTerms"] = (
        Field(alias="listingReturnTerms")
    )
    listing_payment_terms: Optional["ListingFieldsListingTermsListingPaymentTerms"] = (
        Field(alias="listingPaymentTerms")
    )
    international_site_visibility: Optional[list[CrossBorderTradingRegion]] = Field(
        alias="internationalSiteVisibility"
    )
    hide_participation: Optional[bool] = Field(alias="hideParticipation")
    visual_enhancements: Optional["ListingFieldsListingTermsVisualEnhancements"] = (
        Field(alias="visualEnhancements")
    )
    best_offer_terms: Optional["ListingFieldsListingTermsBestOfferTerms"] = Field(
        alias="bestOfferTerms"
    )
    tax_terms: Optional["ListingFieldsListingTermsTaxTerms"] = Field(alias="taxTerms")
    item_location: Optional["ListingFieldsListingTermsItemLocation"] = Field(
        alias="itemLocation"
    )
    total_quantity_available: Optional[int] = Field(alias="totalQuantityAvailable")


class ListingFieldsListingTermsLifecycleTerms(BaseModel):
    listing_duration_in_days: Optional[ListingDurationInDays] = Field(
        alias="listingDurationInDays"
    )
    created_at: Optional[str] = Field(alias="createdAt")
    actual_end_at: Optional[str] = Field(alias="actualEndAt")
    end_listing_reason: Optional[EndListingReason] = Field(alias="endListingReason")
    listing_status: Optional[ListingStatusEnum] = Field(alias="listingStatus")
    scheduled_end_at: Optional[str] = Field(alias="scheduledEndAt")
    start_at: Optional[str] = Field(alias="startAt")


class ListingFieldsListingTermsListingFulfillmentTerms(BaseModel):
    in_store_pickup_supported: Optional[bool] = Field(alias="inStorePickupSupported")
    global_shipping_supported: Optional[bool] = Field(alias="globalShippingSupported")
    free_shipping_available: Optional[bool] = Field(alias="freeShippingAvailable")
    digital_delivery_supported: Optional[bool] = Field(alias="digitalDeliverySupported")
    package_specifications: Optional[
        "ListingFieldsListingTermsListingFulfillmentTermsPackageSpecifications"
    ] = Field(alias="packageSpecifications")
    shipping_terms: Optional[
        "ListingFieldsListingTermsListingFulfillmentTermsShippingTerms"
    ] = Field(alias="shippingTerms")


class ListingFieldsListingTermsListingFulfillmentTermsPackageSpecifications(BaseModel):
    irregular_package: Optional[bool] = Field(alias="irregularPackage")
    listing_package_type: Optional[ListingPackageType] = Field(
        alias="listingPackageType"
    )
    listing_unit_of_measure: Optional[MeasurementSystem] = Field(
        alias="listingUnitOfMeasure"
    )
    package_dimensions: Optional[
        "ListingFieldsListingTermsListingFulfillmentTermsPackageSpecificationsPackageDimensions"
    ] = Field(alias="packageDimensions")
    package_weight: Optional[
        "ListingFieldsListingTermsListingFulfillmentTermsPackageSpecificationsPackageWeight"
    ] = Field(alias="packageWeight")


class ListingFieldsListingTermsListingFulfillmentTermsPackageSpecificationsPackageDimensions(
    BaseModel
):
    height: Optional[float]
    length: Optional[float]
    unit: Optional[DimensionUnitType]
    width: Optional[float]


class ListingFieldsListingTermsListingFulfillmentTermsPackageSpecificationsPackageWeight(
    BaseModel
):
    major_unit: Optional[int] = Field(alias="majorUnit")
    minor_unit: Optional[int] = Field(alias="minorUnit")
    unit: Optional[WeightUnitType]


class ListingFieldsListingTermsListingFulfillmentTermsShippingTerms(BaseModel):
    buyer_responsible_for_shipping: Optional[bool] = Field(
        alias="buyerResponsibleForShipping"
    )
    handling_time_duration: Optional[ListingTimeDuration] = Field(
        alias="handlingTimeDuration"
    )
    included_ship_to_locations: Optional[
        list[
            "ListingFieldsListingTermsListingFulfillmentTermsShippingTermsIncludedShipToLocations"
        ]
    ] = Field(alias="includedShipToLocations")
    excluded_ship_to_locations: Optional[
        list[
            "ListingFieldsListingTermsListingFulfillmentTermsShippingTermsExcludedShipToLocations"
        ]
    ] = Field(alias="excludedShipToLocations")


class ListingFieldsListingTermsListingFulfillmentTermsShippingTermsIncludedShipToLocations(
    BaseModel
):
    country: Optional[CountryAlpha2Code]
    continent: Optional[ContinentCode]
    seller_shipping_region: Optional[SellerShippingRegionCode] = Field(
        alias="sellerShippingRegion"
    )


class ListingFieldsListingTermsListingFulfillmentTermsShippingTermsExcludedShipToLocations(
    BaseModel
):
    continent: Optional[ContinentCode]
    country: Optional[CountryAlpha2Code]
    seller_shipping_region: Optional[SellerShippingRegionCode] = Field(
        alias="sellerShippingRegion"
    )


class ListingFieldsListingTermsListingReturnTerms(BaseModel):
    business_policy: Optional[
        "ListingFieldsListingTermsListingReturnTermsBusinessPolicy"
    ] = Field(alias="businessPolicy")
    domestic_return_terms: Optional[
        "ListingFieldsListingTermsListingReturnTermsDomesticReturnTerms"
    ] = Field(alias="domesticReturnTerms")
    return_instructions: Optional[str] = Field(alias="returnInstructions")
    international_return_terms: Optional[
        "ListingFieldsListingTermsListingReturnTermsInternationalReturnTerms"
    ] = Field(alias="internationalReturnTerms")


class ListingFieldsListingTermsListingReturnTermsBusinessPolicy(BaseModel):
    business_policy_id: str = Field(alias="businessPolicyId")
    description: Optional[str]
    marketplace: Optional[BusinessPolicyMarketplace]
    name: Optional[str]


class ListingFieldsListingTermsListingReturnTermsDomesticReturnTerms(BaseModel):
    listing_refund_method: Optional[ListingRefundMethod] = Field(
        alias="listingRefundMethod"
    )
    return_accepted: Optional[bool] = Field(alias="returnAccepted")
    return_duration: Optional[ListingTimeDuration] = Field(alias="returnDuration")
    return_shipment_invoicee: Optional[str] = Field(alias="returnShipmentInvoicee")


class ListingFieldsListingTermsListingReturnTermsInternationalReturnTerms(BaseModel):
    listing_refund_method: Optional[ListingRefundMethod] = Field(
        alias="listingRefundMethod"
    )
    return_accepted: Optional[bool] = Field(alias="returnAccepted")
    return_duration: Optional[ListingTimeDuration] = Field(alias="returnDuration")
    return_shipment_invoicee: Optional[str] = Field(alias="returnShipmentInvoicee")


class ListingFieldsListingTermsListingPaymentTerms(BaseModel):
    business_policy: Optional[
        "ListingFieldsListingTermsListingPaymentTermsBusinessPolicy"
    ] = Field(alias="businessPolicy")
    immediate_pay: Optional[bool] = Field(alias="immediatePay")
    payment_instructions: Optional[str] = Field(alias="paymentInstructions")


class ListingFieldsListingTermsListingPaymentTermsBusinessPolicy(BaseModel):
    business_policy_id: str = Field(alias="businessPolicyId")


class ListingFieldsListingTermsVisualEnhancements(BaseModel):
    bold_title: Optional[bool] = Field(alias="boldTitle")
    gallery_plus: Optional[bool] = Field(alias="galleryPlus")
    subtitle: Optional[str]


class ListingFieldsListingTermsBestOfferTerms(BaseModel):
    accept_best_offer: Optional[bool] = Field(alias="acceptBestOffer")
    auto_accept_threshold_amount: Optional[
        "ListingFieldsListingTermsBestOfferTermsAutoAcceptThresholdAmount"
    ] = Field(alias="autoAcceptThresholdAmount")
    auto_decline_threshold_amount: Optional[
        "ListingFieldsListingTermsBestOfferTermsAutoDeclineThresholdAmount"
    ] = Field(alias="autoDeclineThresholdAmount")


class ListingFieldsListingTermsBestOfferTermsAutoAcceptThresholdAmount(BaseModel):
    original: Optional[
        "ListingFieldsListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal"
    ]


class ListingFieldsListingTermsBestOfferTermsAutoAcceptThresholdAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ListingFieldsListingTermsBestOfferTermsAutoDeclineThresholdAmount(BaseModel):
    original: Optional[
        "ListingFieldsListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal"
    ]


class ListingFieldsListingTermsBestOfferTermsAutoDeclineThresholdAmountOriginal(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class ListingFieldsListingTermsTaxTerms(BaseModel):
    sales_tax_applicable_to_shipping: Optional[bool] = Field(
        alias="salesTaxApplicableToShipping"
    )
    sales_tax_jurisdiction_id: Optional[str] = Field(alias="salesTaxJurisdictionId")
    sales_tax_percentage: Optional[str] = Field(alias="salesTaxPercentage")
    sales_tax_table_used: Optional[bool] = Field(alias="salesTaxTableUsed")
    third_party_tax_category_code: Optional[str] = Field(
        alias="thirdPartyTaxCategoryCode"
    )
    vat_percentage: Optional[str] = Field(alias="vatPercentage")
    vat_recognized_business_seller: Optional[bool] = Field(
        alias="vatRecognizedBusinessSeller"
    )
    vat_restricted_to_business_user: Optional[bool] = Field(
        alias="vatRestrictedToBusinessUser"
    )


class ListingFieldsListingTermsItemLocation(BaseModel):
    country: Optional[CountryAlpha2Code]
    location: Optional[str]
    postal_code: Optional[str] = Field(alias="postalCode")


ListingFields.model_rebuild()
