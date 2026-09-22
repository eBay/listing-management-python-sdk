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

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .country_code_enum import CountryCodeEnum

@dataclass
class Manufacturer(AdditionalDataHolder, Parsable):
    """
    This type provides name and contact information about the manufacturer of the item.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The first line of the product manufacturer's street address.<br><br><b>Maximum length</b>: 180 characters
    address_line1: Optional[str] = None
    # The second line of the product manufacturer's street address. This field is not always used, but can be used for secondary address information such as 'Suite Number' or 'Apt Number'.<br><br><b>Maximum length</b>: 180 characters
    address_line2: Optional[str] = None
    # The city of the product manufacturer's street address.<br><br><b>Maximum length</b>: 64 characters
    city: Optional[str] = None
    # The company name of the product manufacturer.<br><br><b>Maximum length</b>: 100 characters
    company_name: Optional[str] = None
    # The contact URL of the product manufacturer.<br><br><b>Maximum length</b>: 250 characters
    contact_url: Optional[str] = None
    # This defines the list of valid country codes, adapted from <a href="http://www.iso.org/iso/country_codes" target="_blank">ISO 3166-1</a> country codes. List elements take the form of a two-letter code (Alpha-2), a three-letter code (Alpha-3), and  a three-digit code (Numeric). For example, the entry for Japan includes JP, JPN, 392. Short codes provide uniform recognition, avoiding language-dependent country names. The numeric code is helpful where Latin script may be problematic. Not all listed codes are universally recognized as countries. For example, Antarctica is AQ, ATA, 010.
    country: Optional[CountryCodeEnum] = None
    # The product manufacturer's business email address.<br><br><b>Maximum length</b>: 180 characters
    email: Optional[str] = None
    # The product manufacturer's business phone number.<br><br><b>Maximum length</b>: 64 characters
    phone: Optional[str] = None
    # The postal code of the product manufacturer's street address.<br><br><b>Maximum length</b>: 9 characters
    postal_code: Optional[str] = None
    # The state or province of the product manufacturer's street address.<br><br><b>Maximum length</b>: 64 characters
    state_or_province: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Manufacturer:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Manufacturer
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Manufacturer()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .country_code_enum import CountryCodeEnum

        from .country_code_enum import CountryCodeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "addressLine1": lambda n : setattr(self, 'address_line1', n.get_str_value()),
            "addressLine2": lambda n : setattr(self, 'address_line2', n.get_str_value()),
            "city": lambda n : setattr(self, 'city', n.get_str_value()),
            "companyName": lambda n : setattr(self, 'company_name', n.get_str_value()),
            "contactUrl": lambda n : setattr(self, 'contact_url', n.get_str_value()),
            "country": lambda n : setattr(self, 'country', n.get_enum_value(CountryCodeEnum)),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "phone": lambda n : setattr(self, 'phone', n.get_str_value()),
            "postalCode": lambda n : setattr(self, 'postal_code', n.get_str_value()),
            "stateOrProvince": lambda n : setattr(self, 'state_or_province', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("addressLine1", self.address_line1)
        writer.write_str_value("addressLine2", self.address_line2)
        writer.write_str_value("city", self.city)
        writer.write_str_value("companyName", self.company_name)
        writer.write_str_value("contactUrl", self.contact_url)
        writer.write_enum_value("country", self.country)
        writer.write_str_value("email", self.email)
        writer.write_str_value("phone", self.phone)
        writer.write_str_value("postalCode", self.postal_code)
        writer.write_str_value("stateOrProvince", self.state_or_province)
        writer.write_additional_data_value(self.additional_data)
    

