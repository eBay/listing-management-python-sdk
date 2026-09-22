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


class UserSavedSearches(BaseModel):
    user_saved_searches: "UserSavedSearchesUserSavedSearches" = Field(
        alias="userSavedSearches"
    )


class UserSavedSearchesUserSavedSearches(BaseModel):
    pagination: Optional["UserSavedSearchesUserSavedSearchesPagination"]
    saved_searches: list["UserSavedSearchesUserSavedSearchesSavedSearches"] = Field(
        alias="savedSearches"
    )


class UserSavedSearchesUserSavedSearchesPagination(BaseModel):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class UserSavedSearchesUserSavedSearchesSavedSearches(BaseModel):
    saved_at: str = Field(alias="savedAt")
    saved_search_id: str = Field(alias="savedSearchId")
    saved_search_name: str = Field(alias="savedSearchName")
    saved_search_url: str = Field(alias="savedSearchUrl")


UserSavedSearches.model_rebuild()
UserSavedSearchesUserSavedSearches.model_rebuild()
