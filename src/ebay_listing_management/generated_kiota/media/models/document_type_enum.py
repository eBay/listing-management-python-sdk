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

class DocumentTypeEnum(str, Enum):
    CERTIFICATE_OF_ANALYSIS = "CERTIFICATE_OF_ANALYSIS",
    CERTIFICATE_OF_CONFORMITY = "CERTIFICATE_OF_CONFORMITY",
    DECLARATION_OF_CONFORMITY = "DECLARATION_OF_CONFORMITY",
    INSTRUCTIONS_FOR_USE = "INSTRUCTIONS_FOR_USE",
    OTHER_SAFETY_DOCUMENTS = "OTHER_SAFETY_DOCUMENTS",
    SAFETY_DATA_SHEET = "SAFETY_DATA_SHEET",
    TROUBLE_SHOOTING_GUIDE = "TROUBLE_SHOOTING_GUIDE",
    USER_GUIDE_OR_MANUAL = "USER_GUIDE_OR_MANUAL",
    INSTALLATION_INSTRUCTIONS = "INSTALLATION_INSTRUCTIONS",
    ACCESSIBILITY_INFORMATION = "ACCESSIBILITY_INFORMATION",
    SAFETY_TEST_LAB_REPORTS = "SAFETY_TEST_LAB_REPORTS",
    EEK_ENERGY_LABEL = "EEK_ENERGY_LABEL",
    EEK_PRODUCT_INFORMATION_SHEET = "EEK_PRODUCT_INFORMATION_SHEET",
    GENERAL_CERTIFICATE_OF_CONFORMITY = "GENERAL_CERTIFICATE_OF_CONFORMITY",
    CHILDRENS_PRODUCT_CERTIFICATE = "CHILDRENS_PRODUCT_CERTIFICATE",

