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
