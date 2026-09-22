"""JSON values returned by the dynamic GraphQL escape hatch.

Unlike Any, consumers must narrow these values before accessing model fields.
"""

from typing import Union

from typing_extensions import TypeAlias

JSONValue: TypeAlias = Union[
    None, bool, int, float, str, list["JSONValue"], dict[str, "JSONValue"]
]
