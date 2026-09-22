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

from enum import Enum

class ConditionEnum(str, Enum):
    NEW = "NEW",
    LIKE_NEW = "LIKE_NEW",
    NEW_OTHER = "NEW_OTHER",
    NEW_WITH_DEFECTS = "NEW_WITH_DEFECTS",
    MANUFACTURER_REFURBISHED = "MANUFACTURER_REFURBISHED",
    CERTIFIED_REFURBISHED = "CERTIFIED_REFURBISHED",
    EXCELLENT_REFURBISHED = "EXCELLENT_REFURBISHED",
    VERY_GOOD_REFURBISHED = "VERY_GOOD_REFURBISHED",
    GOOD_REFURBISHED = "GOOD_REFURBISHED",
    SELLER_REFURBISHED = "SELLER_REFURBISHED",
    USED_EXCELLENT = "USED_EXCELLENT",
    USED_VERY_GOOD = "USED_VERY_GOOD",
    USED_GOOD = "USED_GOOD",
    USED_ACCEPTABLE = "USED_ACCEPTABLE",
    FOR_PARTS_OR_NOT_WORKING = "FOR_PARTS_OR_NOT_WORKING",
    PRE_OWNED_EXCELLENT = "PRE_OWNED_EXCELLENT",
    PRE_OWNED_FAIR = "PRE_OWNED_FAIR",

