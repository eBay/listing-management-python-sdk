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


class BulkUpdateInventory(BaseModel):
    bulk_update_inventory: Optional[
        Annotated[
            Union[
                "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailure",
                "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailure",
                "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccess",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="bulkUpdateInventory")


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailure(BaseModel):
    typename__: Literal["BulkUpdateInventoryFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failures: list[
        "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailures"
    ]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailures(
    BaseModel
):
    listing_item_identifier: "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresListingItemIdentifier" = Field(
        alias="listingItemIdentifier"
    )
    violations: list[
        "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresViolations"
    ]
    warnings: Optional[
        list[
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresWarnings"
        ]
    ]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresListingItemIdentifier(
    BaseModel
):
    listing_id: Optional[str] = Field(alias="listingId")
    sku: Optional[str]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresViolations(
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
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresViolationsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresViolationsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresWarnings(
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
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailure(
    BaseModel
):
    typename__: Literal["BulkUpdateInventoryPartialFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    successes: list[
        "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccesses"
    ]
    failures: list[
        "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailures"
    ]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccesses(
    BaseModel
):
    listing_item_identifier: "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccessesListingItemIdentifier" = Field(
        alias="listingItemIdentifier"
    )
    warnings: Optional[
        list[
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccessesWarnings"
        ]
    ]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccessesListingItemIdentifier(
    BaseModel
):
    listing_id: Optional[str] = Field(alias="listingId")
    sku: Optional[str]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccessesWarnings(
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
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccessesWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccessesWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailures(
    BaseModel
):
    listing_item_identifier: "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresListingItemIdentifier" = Field(
        alias="listingItemIdentifier"
    )
    violations: list[
        "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresViolations"
    ]
    warnings: Optional[
        list[
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresWarnings"
        ]
    ]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresListingItemIdentifier(
    BaseModel
):
    listing_id: Optional[str] = Field(alias="listingId")
    sku: Optional[str]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresViolations(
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
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresViolationsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresViolationsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresWarnings(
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
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccess(BaseModel):
    typename__: Literal["BulkUpdateInventorySuccess"] = Field(alias="__typename")
    successes: list[
        "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccesses"
    ]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccesses(
    BaseModel
):
    listing_item_identifier: "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccessesListingItemIdentifier" = Field(
        alias="listingItemIdentifier"
    )
    warnings: Optional[
        list[
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccessesWarnings"
        ]
    ]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccessesListingItemIdentifier(
    BaseModel
):
    listing_id: Optional[str] = Field(alias="listingId")
    sku: Optional[str]


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccessesWarnings(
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
            "BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccessesWarningsAdditionalInformation"
        ]
    ] = Field(alias="additionalInformation")


class BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccessesWarningsAdditionalInformation(
    BaseModel
):
    name: str
    value: str


BulkUpdateInventory.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailure.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailures.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresViolations.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryFailureFailuresWarnings.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailure.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccesses.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureSuccessesWarnings.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailures.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresViolations.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventoryPartialFailureFailuresWarnings.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccess.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccesses.model_rebuild()
BulkUpdateInventoryBulkUpdateInventoryBulkUpdateInventorySuccessSuccessesWarnings.model_rebuild()
