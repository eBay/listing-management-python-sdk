from typing import Annotated, Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import ListingMarketplace


class SellerListings(BaseModel):
    seller_listings: Optional[
        Annotated[
            Union[
                "SellerListingsSellerListingsListingIdsMaxLimitError",
                "SellerListingsSellerListingsListingsSuccess",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="sellerListings")


class SellerListingsSellerListingsListingIdsMaxLimitError(BaseModel):
    typename__: Literal["ListingIdsMaxLimitError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed: int = Field(alias="maxAllowed")


class SellerListingsSellerListingsListingsSuccess(BaseModel):
    typename__: Literal["ListingsSuccess"] = Field(alias="__typename")
    listings: list[
        Annotated[
            Union[
                "SellerListingsSellerListingsListingsSuccessListingsListingPartialSuccess",
                "SellerListingsSellerListingsListingsSuccessListingsListingSuccess",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class SellerListingsSellerListingsListingsSuccessListingsListingPartialSuccess(
    BaseModel
):
    typename__: Literal["ListingPartialSuccess"] = Field(alias="__typename")
    listing_id: str = Field(alias="listingId")
    errors: list[
        "SellerListingsSellerListingsListingsSuccessListingsListingPartialSuccessErrors"
    ]


class SellerListingsSellerListingsListingsSuccessListingsListingPartialSuccessErrors(
    BaseModel
):
    typename__: Literal[
        "AddToWatchListFailure",
        "AddToWatchListPartialFailure",
        "ApproveReturnInputValidationError",
        "AttachReturnShipmentLabelInputValidationError",
        "BulkUpdateInventoryFailure",
        "BulkUpdateInventoryPartialFailure",
        "BulkUpdateItemCommitmentTagsCompleteFailure",
        "BulkUpdateItemCommitmentTagsPartialFailure",
        "BulkUpdateOrderTagsCompleteFailure",
        "BulkUpdateOrderTagsPartialFailure",
        "BulkUpdatePurchaseQuotesCompleteFailure",
        "BulkUpdatePurchaseQuotesPartialFailure",
        "BusinessError",
        "CommitToPurchaseBusinessRulesViolated",
        "ContractCancellationActionNotPermittedError",
        "ContractCancellationInvalidDateRangeError",
        "ContractCancellationInvalidPageSizeError",
        "ContractCancellationInvalidSearchInputError",
        "ContractCancellationNotFoundError",
        "CreateInStoreReturnInputValidationError",
        "CreateListingValidationError",
        "CreatePurchaseQuoteBusinessError",
        "CreateSecondChanceListingValidationError",
        "CreateSubsidiaryListingValidationError",
        "DeclineCancellationInputValidationError",
        "DeclineReturnInputValidationError",
        "EndListingValidationError",
        "InvalidExchangeScenarioInputError",
        "ItemCommitmentCancellationEligibilityError",
        "ItemCommitmentNotFoundError",
        "ItemCommitmentsByIdsCompleteFailure",
        "ItemCommitmentsByIdsPartialFailure",
        "ListingIdsMaxLimitError",
        "ListingOnHoldError",
        "MarkItemCommitmentsPaidCompleteFailure",
        "MarkItemCommitmentsPaidPartialFailure",
        "MarkOrdersPaidCompleteFailure",
        "MarkOrdersPaidPartialFailure",
        "MultipleLineItemReturnNotSupportedError",
        "MultipleRefundTermsNotAllowedError",
        "MultipleRefundWithholdingsNotAllowedError",
        "MultipleReturnLabelsNotSupportedError",
        "OfferBusinessRulesViolated",
        "OrderCancellationEligibilityError",
        "OrderInquiryActionNotPermittedError",
        "OrderInquiryInvalidDateRangeError",
        "OrderInquiryInvalidPageSizeError",
        "OrderInquiryInvalidSearchInputError",
        "OrderInquiryNotFoundError",
        "OrderLineItemCancellationEligibilityError",
        "OrderLineItemNotFoundError",
        "OrderLineItemsByIdsCompleteFailure",
        "OrderLineItemsByIdsPartialFailure",
        "OrderNotFoundError",
        "OrdersByIdsCompleteFailure",
        "OrdersByIdsPartialFailure",
        "ProcessReturnRefundInputValidationError",
        "ProposeKeepItemWithPartialRefundInputValidationError",
        "ProvideRmaNumberInputValidationError",
        "ProvideShipmentInfoForInquiryInputValidationError",
        "PurchaseQuoteCancellationEligibilityError",
        "PurchaseQuoteLineItemsByIdsCompleteFailure",
        "PurchaseQuoteLineItemsByIdsPartialFailure",
        "PurchaseQuoteNotFoundError",
        "PurchaseQuotesByIdsCompleteFailure",
        "PurchaseQuotesByIdsPartialFailure",
        "RecordReturnLabelSentOfflineInputValidationError",
        "ReferenceArgumentsNotFound",
        "RefundAuthorizationFailedError",
        "RefundBlockedByPaymentDisputeError",
        "RefundInstrumentDeclinedError",
        "RefundInstrumentInsufficientFundsError",
        "RefundInstrumentInvalidError",
        "RefundProcessingError",
        "RelistListingValidationError",
        "RemoveFromWatchListFailure",
        "RemoveFromWatchListPartialFailure",
        "RequestPurchaseQuoteBusinessError",
        "ReturnActionNotPermittedError",
        "ReturnCreationNotAllowedError",
        "ReturnInvalidDateRangeError",
        "ReturnInvalidPageSizeError",
        "ReturnInvalidSearchInputError",
        "ReturnLineItemNotFoundError",
        "ReturnNotFoundError",
        "ReturnPreferenceNotFoundError",
        "ReturnRefundTermsRequiredError",
        "ReturnRequestLineItemRequiredError",
        "ReturnRuleDuplicateRuleIdsError",
        "ReturnRuleFeatureNotEnabledError",
        "ReturnRuleInvalidConditionsError",
        "ReturnRuleInvalidRuleIdsError",
        "ReturnRuleLimitExceededError",
        "ReturnRuleListingGroupDuplicateListingError",
        "ReturnRuleListingGroupInvalidNameError",
        "ReturnRuleListingGroupMaxSizeExceededError",
        "ReturnRuleListingGroupNotFoundError",
        "ReturnRuleListingGroupQuotaExceededError",
        "ReturnRuleListingIdsPerRequestLimitExceededError",
        "ReturnRuleMissingConditionError",
        "ReturnRuleMissingRuleIdsError",
        "ReturnRuleNameError",
        "ReturnRuleNotFoundError",
        "ReturnRuleStatusUpdateBlockedError",
        "ReturnShipmentLabelNotFoundError",
        "ReturnShippingLabelRequiredError",
        "ReturnToAddressRequiredError",
        "ReturnToAddressValidationError",
        "SellerListingSearchInvalidInput",
        "SendOrderInquiryMessageInputValidationError",
        "SendReturnMessageInputValidationError",
        "SubmitOrderInquiryReferralInputValidationError",
        "SubmitReturnReferralInputValidationError",
        "UpdateListingValidationError",
        "UpdateSubsidiaryListingValidationError",
        "UserCustomListsFailure",
        "UserCustomListsPartialFailure",
    ] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerListingsSellerListingsListingsSuccessListingsListingSuccess(BaseModel):
    typename__: Literal["ListingSuccess"] = Field(alias="__typename")
    listing_id: str = Field(alias="listingId")
    listing: Optional[
        "SellerListingsSellerListingsListingsSuccessListingsListingSuccessListing"
    ]


class SellerListingsSellerListingsListingsSuccessListingsListingSuccessListing(
    BaseModel
):
    typename__: Literal["ListingV2", "SingleSkuListing", "VariationListing"] = Field(
        alias="__typename"
    )
    listing_id: str = Field(alias="listingId")
    marketplace: Optional[ListingMarketplace]
    seller_product: Optional[
        "SellerListingsSellerListingsListingsSuccessListingsListingSuccessListingSellerProduct"
    ] = Field(alias="sellerProduct")
    items: list[
        "SellerListingsSellerListingsListingsSuccessListingsListingSuccessListingItems"
    ]


class SellerListingsSellerListingsListingsSuccessListingsListingSuccessListingSellerProduct(
    BaseModel
):
    title: Optional[str]


class SellerListingsSellerListingsListingsSuccessListingsListingSuccessListingItems(
    BaseModel
):
    item_id: str = Field(alias="itemId")
    sku: Optional[str]


SellerListings.model_rebuild()
SellerListingsSellerListingsListingsSuccess.model_rebuild()
SellerListingsSellerListingsListingsSuccessListingsListingPartialSuccess.model_rebuild()
SellerListingsSellerListingsListingsSuccessListingsListingSuccess.model_rebuild()
SellerListingsSellerListingsListingsSuccessListingsListingSuccessListing.model_rebuild()
