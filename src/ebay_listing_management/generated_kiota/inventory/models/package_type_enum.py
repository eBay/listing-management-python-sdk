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

class PackageTypeEnum(str, Enum):
    LETTER = "LETTER",
    BULKY_GOODS = "BULKY_GOODS",
    CARAVAN = "CARAVAN",
    CARS = "CARS",
    EUROPALLET = "EUROPALLET",
    EXPANDABLE_TOUGH_BAGS = "EXPANDABLE_TOUGH_BAGS",
    EXTRA_LARGE_PACK = "EXTRA_LARGE_PACK",
    FURNITURE = "FURNITURE",
    INDUSTRY_VEHICLES = "INDUSTRY_VEHICLES",
    LARGE_CANADA_POSTBOX = "LARGE_CANADA_POSTBOX",
    LARGE_CANADA_POST_BUBBLE_MAILER = "LARGE_CANADA_POST_BUBBLE_MAILER",
    LARGE_ENVELOPE = "LARGE_ENVELOPE",
    MAILING_BOX = "MAILING_BOX",
    MEDIUM_CANADA_POST_BOX = "MEDIUM_CANADA_POST_BOX",
    MEDIUM_CANADA_POST_BUBBLE_MAILER = "MEDIUM_CANADA_POST_BUBBLE_MAILER",
    MOTORBIKES = "MOTORBIKES",
    ONE_WAY_PALLET = "ONE_WAY_PALLET",
    PACKAGE_THICK_ENVELOPE = "PACKAGE_THICK_ENVELOPE",
    PADDED_BAGS = "PADDED_BAGS",
    PARCEL_OR_PADDED_ENVELOPE = "PARCEL_OR_PADDED_ENVELOPE",
    ROLL = "ROLL",
    SMALL_CANADA_POST_BOX = "SMALL_CANADA_POST_BOX",
    SMALL_CANADA_POST_BUBBLE_MAILER = "SMALL_CANADA_POST_BUBBLE_MAILER",
    TOUGH_BAGS = "TOUGH_BAGS",
    UPS_LETTER = "UPS_LETTER",
    USPS_FLAT_RATE_ENVELOPE = "USPS_FLAT_RATE_ENVELOPE",
    USPS_LARGE_PACK = "USPS_LARGE_PACK",
    VERY_LARGE_PACK = "VERY_LARGE_PACK",
    WINE_PAK = "WINE_PAK",

