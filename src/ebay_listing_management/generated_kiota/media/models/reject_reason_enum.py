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

class RejectReasonEnum(str, Enum):
    MAX_LENGTH_EXCEEDED = "MAX_LENGTH_EXCEEDED",
    PIXELATED = "PIXELATED",
    BLURRED = "BLURRED",
    DISTORTED_AUDIO = "DISTORTED_AUDIO",
    FREEZES = "FREEZES",
    INAPPROPRIATE_DEPICTION = "INAPPROPRIATE_DEPICTION",
    OFFENSIVE_CONTENT = "OFFENSIVE_CONTENT",
    DIRECTS_OFF_EBAY = "DIRECTS_OFF_EBAY",
    NUDITY = "NUDITY",
    OTHER_POLICY_VIOLATION = "OTHER_POLICY_VIOLATION",

