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
    ExternalProductIdentifierEnum,
    ListingPreviewProductAspectValueConfidenceEnum,
    ListingPreviewsCreationTaskCompletionStatus,
)


class ListingPreviewsCreationTaskById(BaseModel):
    listing_previews_creation_task_by_id: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskById"
    ] = Field(alias="listingPreviewsCreationTaskById")


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskById(BaseModel):
    listing_previews_creation_task: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTask"
    ] = Field(alias="listingPreviewsCreationTask")
    requested_id: str = Field(alias="requestedId")


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTask(
    BaseModel
):
    id: str
    result: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResult"
    ]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResult(
    BaseModel
):
    completion_status: ListingPreviewsCreationTaskCompletionStatus = Field(
        alias="completionStatus"
    )
    invalid_products: list[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProducts"
    ] = Field(alias="invalidProducts")
    listing_previews: list[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviews"
    ] = Field(alias="listingPreviews")
    unmapped_products: list[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnmappedProducts"
    ] = Field(alias="unmappedProducts")
    unprocessed_products: list[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnprocessedProducts"
    ] = Field(alias="unprocessedProducts")


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProducts(
    BaseModel
):
    description: str
    client_provided_product_details: "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetails" = Field(
        alias="clientProvidedProductDetails"
    )


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetails(
    BaseModel
):
    category: Optional[str]
    external_product_identifier: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetailsExternalProductIdentifier"
    ] = Field(alias="externalProductIdentifier")
    images: Optional[list[str]]
    sku: Optional[str]
    title: Optional[str]
    aspects: Optional[
        list[
            "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetailsAspects"
        ]
    ]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetailsExternalProductIdentifier(
    BaseModel
):
    product_id: str = Field(alias="productId")
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetailsAspects(
    BaseModel
):
    name: str
    values: list[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviews(
    BaseModel
):
    aspects: Optional[
        list[
            "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsAspects"
        ]
    ]
    category: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsCategory"
    ]
    client_provided_product_details: "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetails" = Field(
        alias="clientProvidedProductDetails"
    )
    description: Optional[str]
    images: Optional[list[str]]
    mapping_reference_id: str = Field(alias="mappingReferenceId")
    product: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsProduct"
    ]
    sku: Optional[str]
    title: Optional[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsAspects(
    BaseModel
):
    aspect_values: list[str] = Field(alias="aspectValues")
    name: str
    values: list[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsAspectsValues"
    ]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsAspectsValues(
    BaseModel
):
    confidence: Optional[ListingPreviewProductAspectValueConfidenceEnum]
    value: Optional[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsCategory(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetails(
    BaseModel
):
    aspects: Optional[
        list[
            "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetailsAspects"
        ]
    ]
    category: Optional[str]
    external_product_identifier: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetailsExternalProductIdentifier"
    ] = Field(alias="externalProductIdentifier")
    images: Optional[list[str]]
    sku: Optional[str]
    title: Optional[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetailsAspects(
    BaseModel
):
    name: str
    values: list[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetailsExternalProductIdentifier(
    BaseModel
):
    product_id: str = Field(alias="productId")
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsProduct(
    BaseModel
):
    id: str
    image_urls: Optional[list[str]] = Field(alias="imageUrls")
    product_id: str = Field(alias="productId")
    title: str
    category: "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsProductCategory"
    aspects: list[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsProductAspects"
    ]
    epid: Optional[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsProductCategory(
    BaseModel
):
    id: str


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsProductAspects(
    BaseModel
):
    aspect_values: list[str] = Field(alias="aspectValues")
    display_name: str = Field(alias="displayName")


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnmappedProducts(
    BaseModel
):
    category: Optional[str]
    aspects: Optional[
        list[
            "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnmappedProductsAspects"
        ]
    ]
    external_product_identifier: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnmappedProductsExternalProductIdentifier"
    ] = Field(alias="externalProductIdentifier")
    images: Optional[list[str]]
    sku: Optional[str]
    title: Optional[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnmappedProductsAspects(
    BaseModel
):
    name: str
    values: list[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnmappedProductsExternalProductIdentifier(
    BaseModel
):
    product_id: str = Field(alias="productId")
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnprocessedProducts(
    BaseModel
):
    category: Optional[str]
    aspects: Optional[
        list[
            "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnprocessedProductsAspects"
        ]
    ]
    external_product_identifier: Optional[
        "ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnprocessedProductsExternalProductIdentifier"
    ] = Field(alias="externalProductIdentifier")
    images: Optional[list[str]]
    sku: Optional[str]
    title: Optional[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnprocessedProductsAspects(
    BaseModel
):
    name: str
    values: list[str]


class ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnprocessedProductsExternalProductIdentifier(
    BaseModel
):
    product_id: str = Field(alias="productId")
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")


ListingPreviewsCreationTaskById.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskById.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTask.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResult.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProducts.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetails.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviews.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsAspects.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetails.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultListingPreviewsProduct.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnmappedProducts.model_rebuild()
ListingPreviewsCreationTaskByIdListingPreviewsCreationTaskByIdListingPreviewsCreationTaskResultUnprocessedProducts.model_rebuild()
