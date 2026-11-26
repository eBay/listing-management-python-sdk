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

from typing import Any, Optional, Union

from .async_base_client import AsyncBaseClient
from .base_model import UNSET, UnsetType
from .bulk_update_inventory import BulkUpdateInventory
from .create_listing import CreateListing
from .create_second_chance_listing import CreateSecondChanceListing
from .end_listing import EndListing
from .input_types import (
    BulkUpdateInventoryInput,
    CreateListingInput,
    CreateSecondChanceListingInput,
    EndListingInput,
    ListingPreviewsCreationTaskByIdInput,
    RelistListingInput,
    SellerActiveListingSearchInput,
    SellerEndedListingSearchInput,
    SellerListingsInput,
    SellerScheduledListingSearchInput,
    StartListingPreviewsCreationInput,
    UpdateListingInput,
    UserSavedSearchesInput,
    VideosByIdsInput,
)
from .listing_previews_creation_task_by_id import ListingPreviewsCreationTaskById
from .relist_listing import RelistListing
from .seller_listing_search import SellerListingSearch
from .seller_listings import SellerListings
from .start_listing_previews_creation import StartListingPreviewsCreation
from .update_listing import UpdateListing
from .user_saved_searches import UserSavedSearches
from .videos_by_ids import VideosByIds


def gql(q: str) -> str:
    return q


class ListingGraphQLGeneratedClient(AsyncBaseClient):
    async def bulk_update_inventory(
        self, input: BulkUpdateInventoryInput, **kwargs: Any
    ) -> BulkUpdateInventory:
        query = gql("""
            mutation BulkUpdateInventory($input: BulkUpdateInventoryInput!) {
              bulkUpdateInventory(input: $input) {
                __typename
                ... on BulkUpdateInventorySuccess {
                  successes {
                    listingItemIdentifier {
                      listingId
                      sku
                    }
                    warnings {
                      __typename
                      warningCode
                      warningMessage
                      additionalInformation {
                        name
                        value
                      }
                    }
                  }
                }
                ... on BulkUpdateInventoryPartialFailure {
                  errorCode
                  errorMessage
                  successes {
                    listingItemIdentifier {
                      listingId
                      sku
                    }
                    warnings {
                      __typename
                      warningCode
                      warningMessage
                      additionalInformation {
                        name
                        value
                      }
                    }
                  }
                  failures {
                    listingItemIdentifier {
                      listingId
                      sku
                    }
                    violations {
                      __typename
                      violationCode
                      violationDescription
                      inputPath
                      additionalInformation {
                        name
                        value
                      }
                    }
                    warnings {
                      __typename
                      warningCode
                      warningMessage
                      additionalInformation {
                        name
                        value
                      }
                    }
                  }
                }
                ... on BulkUpdateInventoryFailure {
                  errorCode
                  errorMessage
                  failures {
                    listingItemIdentifier {
                      listingId
                      sku
                    }
                    violations {
                      __typename
                      violationCode
                      violationDescription
                      inputPath
                      additionalInformation {
                        name
                        value
                      }
                    }
                    warnings {
                      __typename
                      warningCode
                      warningMessage
                      additionalInformation {
                        name
                        value
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="BulkUpdateInventory",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return BulkUpdateInventory.model_validate(data)

    async def create_listing(
        self, input: CreateListingInput, **kwargs: Any
    ) -> CreateListing:
        query = gql("""
            mutation CreateListing($input: CreateListingInput!) {
              createListing(input: $input) {
                __typename
                ... on CreateListingSuccess {
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                        }
                      }
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          packageSpecifications {
                            packageDimensions {
                              length
                              width
                              height
                            }
                            packageWeight {
                              majorUnit
                              minorUnit
                            }
                            listingUnitOfMeasure
                            irregularPackage
                            listingPackageType
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                            }
                          }
                          digitalDeliverySupported
                          globalShippingSupported
                          freeShippingAvailable
                          inStorePickupSupported
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                          description
                          marketplace
                          name
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on PaymentTerms {
                          immediatePay
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      listingFormat
                      lifecycleTerms {
                        listingDurationInDays
                        startAt
                      }
                      bestOfferTerms {
                        acceptBestOffer
                        autoAcceptThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                        autoDeclineThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                      }
                      itemLocation {
                        country
                        postalCode
                        location
                      }
                    }
                  }
                  listingFees {
                    listingFeeType
                    feeAmount {
                      value
                      currency
                    }
                    promotionalDiscount {
                      value
                      currency
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
                ... on CreateListingValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    violationCode
                    violationDescription
                    inputPath
                    additionalInformation {
                      name
                      value
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
                ... on CreateListingValidationSuccess {
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                        }
                      }
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          packageSpecifications {
                            packageDimensions {
                              length
                              width
                              height
                            }
                            packageWeight {
                              majorUnit
                              minorUnit
                            }
                            listingUnitOfMeasure
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                            }
                          }
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on PaymentTerms {
                          immediatePay
                        }
                      }
                      listingFormat
                      lifecycleTerms {
                        listingDurationInDays
                        startAt
                      }
                      bestOfferTerms {
                        acceptBestOffer
                        autoAcceptThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                        autoDeclineThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                      }
                      itemLocation {
                        country
                        postalCode
                        location
                      }
                    }
                  }
                  listingFees {
                    listingFeeType
                    feeAmount {
                      value
                      currency
                    }
                    promotionalDiscount {
                      value
                      currency
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="CreateListing", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return CreateListing.model_validate(data)

    async def create_second_chance_listing(
        self, input: CreateSecondChanceListingInput, **kwargs: Any
    ) -> CreateSecondChanceListing:
        query = gql("""
            mutation CreateSecondChanceListing($input: CreateSecondChanceListingInput!) {
              createSecondChanceListing(input: $input) {
                __typename
                ... on CreateSecondChanceListingSuccess {
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                          auctionPrice {
                            startingBidPrice {
                              original {
                                value
                                currency
                              }
                            }
                            reservePrice {
                              original {
                                value
                                currency
                              }
                            }
                          }
                        }
                        extendedProducerResponsibility {
                          listingEcoParticipationFee {
                            original {
                              currency
                              value
                            }
                          }
                        }
                      }
                      itemId
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          packageSpecifications {
                            packageDimensions {
                              length
                              width
                              height
                            }
                            packageWeight {
                              majorUnit
                              minorUnit
                            }
                            listingUnitOfMeasure
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                            }
                          }
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on PaymentTerms {
                          immediatePay
                        }
                      }
                      listingFormat
                      lifecycleTerms {
                        listingDurationInDays
                        startAt
                      }
                      itemLocation {
                        country
                        postalCode
                        location
                      }
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
                ... on CreateSecondChanceListingValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    violationCode
                    violationDescription
                    inputPath
                    additionalInformation {
                      name
                      value
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
                ... on CreateSecondChanceListingValidationSuccess {
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                          auctionPrice {
                            startingBidPrice {
                              original {
                                value
                                currency
                              }
                            }
                            reservePrice {
                              original {
                                value
                                currency
                              }
                            }
                          }
                        }
                      }
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          packageSpecifications {
                            packageDimensions {
                              length
                              width
                              height
                            }
                            packageWeight {
                              majorUnit
                              minorUnit
                            }
                            listingUnitOfMeasure
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                            }
                          }
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on PaymentTerms {
                          immediatePay
                        }
                      }
                      listingFormat
                      lifecycleTerms {
                        listingDurationInDays
                        startAt
                      }
                      itemLocation {
                        country
                        postalCode
                        location
                      }
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CreateSecondChanceListing",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CreateSecondChanceListing.model_validate(data)

    async def end_listing(self, input: EndListingInput, **kwargs: Any) -> EndListing:
        query = gql("""
            mutation EndListing($input: EndListingInput!) {
              endListing(input: $input) {
                __typename
                ... on EndListingSuccess {
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                        }
                      }
                      itemId
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          packageSpecifications {
                            packageDimensions {
                              length
                              width
                              height
                            }
                            packageWeight {
                              majorUnit
                              minorUnit
                            }
                            listingUnitOfMeasure
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                            }
                          }
                          digitalDeliverySupported
                          freeShippingAvailable
                          globalShippingSupported
                          inStorePickupSupported
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on PaymentTerms {
                          immediatePay
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      listingFormat
                      lifecycleTerms {
                        listingDurationInDays
                        startAt
                      }
                      bestOfferTerms {
                        acceptBestOffer
                        autoAcceptThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                        autoDeclineThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                      }
                      itemLocation {
                        country
                        postalCode
                        location
                      }
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
                ... on EndListingValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    violationCode
                    violationDescription
                    inputPath
                    additionalInformation {
                      name
                      value
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="EndListing", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return EndListing.model_validate(data)

    async def listing_previews_creation_task_by_id(
        self, input: ListingPreviewsCreationTaskByIdInput, **kwargs: Any
    ) -> ListingPreviewsCreationTaskById:
        query = gql("""
            query ListingPreviewsCreationTaskById($input: ListingPreviewsCreationTaskByIdInput!) {
              listingPreviewsCreationTaskById(input: $input) {
                listingPreviewsCreationTask {
                  id
                  result {
                    completionStatus
                    invalidProducts {
                      description
                      clientProvidedProductDetails {
                        category
                        externalProductIdentifier {
                          productId
                          productType
                        }
                        images
                        sku
                        title
                        aspects {
                          name
                          values
                        }
                      }
                    }
                    listingPreviews {
                      aspects {
                        aspectValues
                        name
                        values {
                          confidence
                          value
                        }
                      }
                      category {
                        categoryId
                      }
                      clientProvidedProductDetails {
                        aspects {
                          name
                          values
                        }
                        category
                        externalProductIdentifier {
                          productId
                          productType
                        }
                        images
                        sku
                        title
                      }
                      description
                      images
                      mappingReferenceId
                      product {
                        id
                        imageUrls
                        productId
                        title
                        category {
                          id
                        }
                        aspects {
                          aspectValues
                          displayName
                        }
                        epid
                      }
                      sku
                      title
                    }
                    unmappedProducts {
                      category
                      aspects {
                        name
                        values
                      }
                      externalProductIdentifier {
                        productId
                        productType
                      }
                      images
                      sku
                      title
                    }
                    unprocessedProducts {
                      category
                      aspects {
                        name
                        values
                      }
                      externalProductIdentifier {
                        productId
                        productType
                      }
                      images
                      sku
                      title
                    }
                  }
                }
                requestedId
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ListingPreviewsCreationTaskById",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ListingPreviewsCreationTaskById.model_validate(data)

    async def relist_listing(
        self, input: RelistListingInput, **kwargs: Any
    ) -> RelistListing:
        query = gql("""
            mutation RelistListing($input: RelistListingInput!) {
              relistListing(input: $input) {
                __typename
                ... on RelistListingSuccess {
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                        }
                      }
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          packageSpecifications {
                            packageDimensions {
                              length
                              width
                              height
                            }
                            packageWeight {
                              majorUnit
                              minorUnit
                            }
                            listingUnitOfMeasure
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                              additionalUnitShippingCostAmount {
                                original {
                                  currency
                                  value
                                }
                              }
                              includedShipToLocations {
                                continent
                                country
                                sellerShippingRegion
                              }
                              shippingCostAmount {
                                original {
                                  currency
                                  value
                                }
                              }
                              shippingService {
                                shippingServiceCode
                                displayName
                                expeditedService
                                maxEstimatedDeliveryTimeHours
                                minEstimatedDeliveryTimeHours
                              }
                            }
                            buyerResponsibleForShipping
                          }
                          digitalDeliverySupported
                          freeShippingAvailable
                          globalShippingSupported
                          inStorePickupSupported
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on PaymentTerms {
                          immediatePay
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      listingFormat
                      lifecycleTerms {
                        listingDurationInDays
                        startAt
                        createdAt
                        actualEndAt
                        endListingReason
                        scheduledEndAt
                        listingStatus
                      }
                      bestOfferTerms {
                        acceptBestOffer
                        autoAcceptThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                        autoDeclineThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                      }
                      itemLocation {
                        country
                        postalCode
                        location
                      }
                    }
                  }
                  listingFees {
                    listingFeeType
                    feeAmount {
                      value
                      currency
                    }
                    promotionalDiscount {
                      value
                      currency
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
                ... on RelistListingValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    violationCode
                    violationDescription
                    inputPath
                    additionalInformation {
                      name
                      value
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
                ... on RelistListingValidationSuccess {
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                        }
                      }
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          packageSpecifications {
                            packageDimensions {
                              length
                              width
                              height
                            }
                            packageWeight {
                              majorUnit
                              minorUnit
                            }
                            listingUnitOfMeasure
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                            }
                          }
                          digitalDeliverySupported
                          freeShippingAvailable
                          globalShippingSupported
                          inStorePickupSupported
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on PaymentTerms {
                          immediatePay
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      listingFormat
                      lifecycleTerms {
                        listingDurationInDays
                        startAt
                      }
                      bestOfferTerms {
                        acceptBestOffer
                        autoAcceptThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                        autoDeclineThresholdAmount {
                          original {
                            value
                            currency
                          }
                        }
                      }
                      itemLocation {
                        country
                        postalCode
                        location
                      }
                    }
                  }
                  listingFees {
                    listingFeeType
                    feeAmount {
                      value
                      currency
                    }
                    promotionalDiscount {
                      value
                      currency
                    }
                  }
                  warnings {
                    __typename
                    warningCode
                    warningMessage
                    additionalInformation {
                      name
                      value
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="RelistListing", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return RelistListing.model_validate(data)

    async def seller_listing_search(
        self,
        active_listings_search_input: Union[
            Optional[SellerActiveListingSearchInput], UnsetType
        ] = UNSET,
        ended_listings_search_input: Union[
            Optional[SellerEndedListingSearchInput], UnsetType
        ] = UNSET,
        scheduled_listings_search_input: Union[
            Optional[SellerScheduledListingSearchInput], UnsetType
        ] = UNSET,
        **kwargs: Any,
    ) -> SellerListingSearch:
        query = gql("""
            query SellerListingSearch($activeListings_searchInput: SellerActiveListingSearchInput, $endedListings_searchInput: SellerEndedListingSearchInput, $scheduledListings_searchInput: SellerScheduledListingSearchInput) {
              sellerListingSearch {
                activeListings(searchInput: $activeListings_searchInput) {
                  __typename
                  ... on SellerListings {
                    listings {
                      listingId
                    }
                    pagination {
                      nextCursor
                      previousCursor
                      totalElements
                      totalPages
                    }
                  }
                  ... on SellerListingSearchInvalidInput {
                    displayableErrorMessage
                    errorCode
                    errorMessage
                    validationErrors {
                      __typename
                      errorDescription
                      remedy
                    }
                  }
                }
                scheduledListings(searchInput: $scheduledListings_searchInput) {
                  __typename
                  ... on SellerListings {
                    listings {
                      listingId
                    }
                    pagination {
                      nextCursor
                      previousCursor
                      totalElements
                      totalPages
                    }
                  }
                  ... on SellerListingSearchInvalidInput {
                    displayableErrorMessage
                    errorCode
                    validationErrors {
                      __typename
                      errorDescription
                      remedy
                    }
                    errorMessage
                  }
                }
                endedListings(searchInput: $endedListings_searchInput) {
                  __typename
                  ... on SellerListingSearchInvalidInput {
                    displayableErrorMessage
                    errorCode
                    errorMessage
                    validationErrors {
                      __typename
                      errorDescription
                      remedy
                    }
                  }
                  ... on SellerListings {
                    listings {
                      listingId
                    }
                    pagination {
                      nextCursor
                      previousCursor
                      totalElements
                      totalPages
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {
            "activeListings_searchInput": active_listings_search_input,
            "endedListings_searchInput": ended_listings_search_input,
            "scheduledListings_searchInput": scheduled_listings_search_input,
        }
        response = await self.execute(
            query=query,
            operation_name="SellerListingSearch",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SellerListingSearch.model_validate(data)

    async def seller_listings(
        self, input: SellerListingsInput, **kwargs: Any
    ) -> SellerListings:
        query = gql("""
            query SellerListings($input: SellerListingsInput!) {
              sellerListings(input: $input) {
                __typename
                ... on ListingsSuccess {
                  listings {
                    __typename
                    ... on ListingSuccess {
                      listingId
                      listing {
                        __typename
                        ...ListingFields
                      }
                    }
                  }
                }
                ... on ListingIdsMaxLimitError {
                  errorCode
                  errorMessage
                  maxAllowed
                }
              }
            }

            fragment ListingFields on ListingV2 {
              sellerProduct {
                title
                ebayGeneratedTitle
                description
                images {
                  ebayImageUrl
                  externalImageUrl
                  order
                }
              }
              listingId
              marketplace
              listingTerms {
                listingFormat
                lifecycleTerms {
                  listingDurationInDays
                  createdAt
                  actualEndAt
                  endListingReason
                  listingStatus
                  scheduledEndAt
                  startAt
                }
                listingFulfillmentTerms {
                  inStorePickupSupported
                  globalShippingSupported
                  freeShippingAvailable
                  digitalDeliverySupported
                  packageSpecifications {
                    irregularPackage
                    listingPackageType
                    listingUnitOfMeasure
                    packageDimensions {
                      height
                      length
                      unit
                      width
                    }
                    packageWeight {
                      majorUnit
                      minorUnit
                      unit
                    }
                  }
                  shippingTerms {
                    buyerResponsibleForShipping
                    handlingTimeDuration
                    includedShipToLocations {
                      country
                      continent
                      sellerShippingRegion
                    }
                    excludedShipToLocations {
                      continent
                      country
                      sellerShippingRegion
                    }
                  }
                }
                listingReturnTerms {
                  businessPolicy {
                    businessPolicyId
                    description
                    marketplace
                    name
                  }
                  domesticReturnTerms {
                    listingRefundMethod
                    returnAccepted
                    returnDuration
                    returnShipmentInvoicee
                  }
                  returnInstructions
                  internationalReturnTerms {
                    listingRefundMethod
                    returnAccepted
                    returnDuration
                    returnShipmentInvoicee
                  }
                }
                listingPaymentTerms {
                  businessPolicy {
                    businessPolicyId
                  }
                  immediatePay
                  paymentInstructions
                }
                internationalSiteVisibility
                hideParticipation
                visualEnhancements {
                  boldTitle
                  galleryPlus
                  subtitle
                }
                bestOfferTerms {
                  acceptBestOffer
                  autoAcceptThresholdAmount {
                    original {
                      currency
                      value
                    }
                  }
                  autoDeclineThresholdAmount {
                    original {
                      currency
                      value
                    }
                  }
                }
                taxTerms {
                  salesTaxApplicableToShipping
                  salesTaxJurisdictionId
                  salesTaxPercentage
                  salesTaxTableUsed
                  thirdPartyTaxCategoryCode
                  vatPercentage
                  vatRecognizedBusinessSeller
                  vatRestrictedToBusinessUser
                }
                itemLocation {
                  country
                  location
                  postalCode
                }
                totalQuantityAvailable
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="SellerListings", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return SellerListings.model_validate(data)

    async def start_listing_previews_creation(
        self, input: StartListingPreviewsCreationInput, **kwargs: Any
    ) -> StartListingPreviewsCreation:
        query = gql("""
            mutation StartListingPreviewsCreation($input: StartListingPreviewsCreationInput!) {
              startListingPreviewsCreation(input: $input) {
                errors {
                  errorDescription
                }
                listingPreviewsCreationTask {
                  id
                  result {
                    completionStatus
                    invalidProducts {
                      clientProvidedProductDetails {
                        category
                        aspects {
                          name
                          values
                        }
                        externalProductIdentifier {
                          productType
                          productId
                        }
                        images
                        sku
                        title
                      }
                      description
                    }
                    listingPreviews {
                      aspects {
                        aspectValues
                        name
                        values {
                          confidence
                          value
                        }
                      }
                      category {
                        categoryId
                      }
                      clientProvidedProductDetails {
                        aspects {
                          name
                          values
                        }
                        category
                        externalProductIdentifier {
                          productId
                          productType
                        }
                        images
                        sku
                        title
                      }
                      description
                      images
                      mappingReferenceId
                      product {
                        id
                        epid
                        aspects {
                          aspectValues
                          displayName
                        }
                        category {
                          categoryId
                        }
                        imageUrls
                        productId
                        title
                      }
                      sku
                      title
                    }
                    unmappedProducts {
                      aspects {
                        name
                        values
                      }
                      category
                      externalProductIdentifier {
                        productId
                        productType
                      }
                      images
                      sku
                      title
                    }
                    unprocessedProducts {
                      aspects {
                        name
                        values
                      }
                      category
                      externalProductIdentifier {
                        productId
                        productType
                      }
                      images
                      sku
                      title
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="StartListingPreviewsCreation",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return StartListingPreviewsCreation.model_validate(data)

    async def update_listing(
        self, input: UpdateListingInput, **kwargs: Any
    ) -> UpdateListing:
        query = gql("""
            mutation UpdateListing($input: UpdateListingInput!) {
              updateListing(input: $input) {
                __typename
                ... on UpdateListingValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    inputPath
                    additionalInformation {
                      name
                      value
                    }
                    violationCode
                    violationDescription
                  }
                  warnings {
                    __typename
                    additionalInformation {
                      name
                      value
                    }
                    warningCode
                    warningMessage
                  }
                }
                ... on UpdateListingValidationSuccess {
                  listingDiscount
                  listingFees {
                    feeAmount {
                      currency
                      value
                    }
                    listingFeeType
                    promotionalDiscount {
                      currency
                      value
                    }
                  }
                  warnings {
                    __typename
                    additionalInformation {
                      name
                      value
                    }
                    warningMessage
                    warningCode
                  }
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                        externalImageUrl
                        order
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                        secondaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemId
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                        }
                      }
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          digitalDeliverySupported
                          freeShippingAvailable
                          globalShippingSupported
                          inStorePickupSupported
                          packageSpecifications {
                            irregularPackage
                            listingPackageType
                            listingUnitOfMeasure
                            packageWeight {
                              minorUnit
                              majorUnit
                            }
                            packageDimensions {
                              height
                              length
                              width
                            }
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                              shippingService {
                                shippingServiceCode
                                displayName
                              }
                            }
                          }
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                        ... on PaymentTerms {
                          businessPolicy {
                            businessPolicyId
                          }
                          immediatePay
                          listingPaymentMethods
                          motorVehicleDeposit {
                            daysToMakeFullPayment
                            depositRequired
                          }
                          paymentInstructions
                        }
                      }
                    }
                  }
                }
                ... on UpdateListingSuccess {
                  listingDiscount
                  listingFees {
                    feeAmount {
                      currency
                      value
                    }
                    listingFeeType
                    promotionalDiscount {
                      currency
                      value
                    }
                  }
                  warnings {
                    __typename
                    additionalInformation {
                      name
                      value
                    }
                    warningMessage
                    warningCode
                  }
                  listing {
                    listingId
                    sku
                    marketplace
                    sellerProduct {
                      title
                      description
                      aspects {
                        name
                        values
                      }
                      images {
                        ebayImageUrl
                        externalImageUrl
                        order
                      }
                      categories {
                        primaryCategory {
                          id
                        }
                        secondaryCategory {
                          id
                        }
                      }
                      itemCondition {
                        itemConditionId
                      }
                    }
                    items {
                      sku
                      itemId
                      itemTerms {
                        availability {
                          quantityAvailable
                        }
                        pricingTerms {
                          fixedPrice {
                            original {
                              value
                              currency
                            }
                          }
                        }
                      }
                    }
                    listingTerms {
                      fulfillmentTerms {
                        __typename
                        ... on FulfillmentTerms {
                          digitalDeliverySupported
                          freeShippingAvailable
                          globalShippingSupported
                          inStorePickupSupported
                          packageSpecifications {
                            irregularPackage
                            listingPackageType
                            listingUnitOfMeasure
                            packageWeight {
                              minorUnit
                              majorUnit
                            }
                            packageDimensions {
                              height
                              length
                              width
                            }
                          }
                          shippingTerms {
                            handlingTimeDuration
                            shippingServices {
                              rank
                              shippingService {
                                shippingServiceCode
                                displayName
                              }
                            }
                          }
                        }
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                      }
                      paymentTerms {
                        __typename
                        ... on BusinessPolicy {
                          businessPolicyId
                        }
                        ... on PaymentTerms {
                          businessPolicy {
                            businessPolicyId
                          }
                          immediatePay
                          listingPaymentMethods
                          motorVehicleDeposit {
                            daysToMakeFullPayment
                            depositRequired
                          }
                          paymentInstructions
                        }
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="UpdateListing", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return UpdateListing.model_validate(data)

    async def user_saved_searches(
        self,
        input: Union[Optional[UserSavedSearchesInput], UnsetType] = UNSET,
        **kwargs: Any,
    ) -> UserSavedSearches:
        query = gql("""
            query UserSavedSearches($input: UserSavedSearchesInput) {
              userSavedSearches(input: $input) {
                pagination {
                  nextCursor
                  previousCursor
                }
                savedSearches {
                  savedAt
                  savedSearchId
                  savedSearchName
                  savedSearchUrl
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="UserSavedSearches",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return UserSavedSearches.model_validate(data)

    async def videos_by_ids(
        self, input: Union[Optional[VideosByIdsInput], UnsetType] = UNSET, **kwargs: Any
    ) -> VideosByIds:
        query = gql("""
            query VideosByIds($input: VideosByIdsInput) {
              videosByIds(input: $input) {
                __typename
                ... on MaxVideoIdsAllowedExceeded {
                  maxAllowed
                }
                ... on VideoList {
                  videoList {
                    __typename
                    ... on ReferenceArgumentsNotFound {
                      argumentNames
                      errorCode
                      errorMessage
                    }
                    ... on VideoByIdSuccess {
                      video {
                        videoId
                        description
                        expiresAt
                        height
                        moderation {
                          rejectReasons
                        }
                        playlists {
                          playUrl
                          protocol
                        }
                        processingFailure {
                          __typename
                          ... on VideoCorruptedError {
                            category
                            message
                          }
                          ... on VideoInternalProcessingError {
                            category
                            message
                          }
                          ... on VideoInvalidInputValidationError {
                            message
                            category
                          }
                          ... on VideoInvalidMediaStreamError {
                            category
                            message
                          }
                          ... on VideoModerationFailedError {
                            message
                            category
                          }
                          ... on VideoPlaylistGenerationError {
                            category
                            message
                          }
                          ... on VideoProcessingTimeoutError {
                            message
                            category
                          }
                          ... on VideoSystemResourceError {
                            category
                            message
                          }
                          ... on VideoThumbnailGenerationError {
                            category
                            message
                          }
                        }
                        size
                        status
                        thumbnail {
                          imageUrl
                        }
                        title
                        videoDuration
                        width
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="VideosByIds", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return VideosByIds.model_validate(data)
