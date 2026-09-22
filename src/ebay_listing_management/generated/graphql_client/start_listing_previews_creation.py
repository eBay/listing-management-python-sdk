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


class StartListingPreviewsCreation(BaseModel):
    start_listing_previews_creation: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreation"
    ] = Field(alias="startListingPreviewsCreation")


class StartListingPreviewsCreationStartListingPreviewsCreation(BaseModel):
    errors: Optional[
        list["StartListingPreviewsCreationStartListingPreviewsCreationErrors"]
    ]
    listing_previews_creation_task: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTask"
    ] = Field(alias="listingPreviewsCreationTask")


class StartListingPreviewsCreationStartListingPreviewsCreationErrors(BaseModel):
    error_description: str = Field(alias="errorDescription")


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTask(
    BaseModel
):
    id: str
    result: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResult"
    ]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResult(
    BaseModel
):
    completion_status: ListingPreviewsCreationTaskCompletionStatus = Field(
        alias="completionStatus"
    )
    invalid_products: list[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProducts"
    ] = Field(alias="invalidProducts")
    listing_previews: list[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviews"
    ] = Field(alias="listingPreviews")
    unmapped_products: list[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnmappedProducts"
    ] = Field(alias="unmappedProducts")
    unprocessed_products: list[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnprocessedProducts"
    ] = Field(alias="unprocessedProducts")


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProducts(
    BaseModel
):
    client_provided_product_details: "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetails" = Field(
        alias="clientProvidedProductDetails"
    )
    description: str


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetails(
    BaseModel
):
    category: Optional[str]
    aspects: Optional[
        list[
            "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetailsAspects"
        ]
    ]
    external_product_identifier: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetailsExternalProductIdentifier"
    ] = Field(alias="externalProductIdentifier")
    images: Optional[list[str]]
    sku: Optional[str]
    title: Optional[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetailsAspects(
    BaseModel
):
    name: str
    values: list[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetailsExternalProductIdentifier(
    BaseModel
):
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")
    product_id: str = Field(alias="productId")


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviews(
    BaseModel
):
    aspects: Optional[
        list[
            "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsAspects"
        ]
    ]
    category: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsCategory"
    ]
    client_provided_product_details: "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetails" = Field(
        alias="clientProvidedProductDetails"
    )
    description: Optional[str]
    images: Optional[list[str]]
    mapping_reference_id: str = Field(alias="mappingReferenceId")
    product: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsProduct"
    ]
    sku: Optional[str]
    title: Optional[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsAspects(
    BaseModel
):
    aspect_values: list[str] = Field(alias="aspectValues")
    name: str
    values: list[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsAspectsValues"
    ]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsAspectsValues(
    BaseModel
):
    confidence: Optional[ListingPreviewProductAspectValueConfidenceEnum]
    value: Optional[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsCategory(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetails(
    BaseModel
):
    aspects: Optional[
        list[
            "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetailsAspects"
        ]
    ]
    category: Optional[str]
    external_product_identifier: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetailsExternalProductIdentifier"
    ] = Field(alias="externalProductIdentifier")
    images: Optional[list[str]]
    sku: Optional[str]
    title: Optional[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetailsAspects(
    BaseModel
):
    name: str
    values: list[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetailsExternalProductIdentifier(
    BaseModel
):
    product_id: str = Field(alias="productId")
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsProduct(
    BaseModel
):
    id: str
    epid: Optional[str]
    aspects: list[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsProductAspects"
    ]
    category: "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsProductCategory"
    image_urls: Optional[list[str]] = Field(alias="imageUrls")
    product_id: str = Field(alias="productId")
    title: str


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsProductAspects(
    BaseModel
):
    aspect_values: list[str] = Field(alias="aspectValues")
    display_name: str = Field(alias="displayName")


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsProductCategory(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnmappedProducts(
    BaseModel
):
    aspects: Optional[
        list[
            "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnmappedProductsAspects"
        ]
    ]
    category: Optional[str]
    external_product_identifier: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnmappedProductsExternalProductIdentifier"
    ] = Field(alias="externalProductIdentifier")
    images: Optional[list[str]]
    sku: Optional[str]
    title: Optional[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnmappedProductsAspects(
    BaseModel
):
    name: str
    values: list[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnmappedProductsExternalProductIdentifier(
    BaseModel
):
    product_id: str = Field(alias="productId")
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnprocessedProducts(
    BaseModel
):
    aspects: Optional[
        list[
            "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnprocessedProductsAspects"
        ]
    ]
    category: Optional[str]
    external_product_identifier: Optional[
        "StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnprocessedProductsExternalProductIdentifier"
    ] = Field(alias="externalProductIdentifier")
    images: Optional[list[str]]
    sku: Optional[str]
    title: Optional[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnprocessedProductsAspects(
    BaseModel
):
    name: str
    values: list[str]


class StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnprocessedProductsExternalProductIdentifier(
    BaseModel
):
    product_id: str = Field(alias="productId")
    product_type: ExternalProductIdentifierEnum = Field(alias="productType")


StartListingPreviewsCreation.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreation.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTask.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResult.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProducts.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultInvalidProductsClientProvidedProductDetails.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviews.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsAspects.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsClientProvidedProductDetails.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultListingPreviewsProduct.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnmappedProducts.model_rebuild()
StartListingPreviewsCreationStartListingPreviewsCreationListingPreviewsCreationTaskResultUnprocessedProducts.model_rebuild()
