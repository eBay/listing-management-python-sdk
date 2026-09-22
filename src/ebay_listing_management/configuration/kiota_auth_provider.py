"""Bearer token provider.

Bridges TokenContext + config.access_token into a resolver for HTTP requests.
Per-call token from TokenContext wins; static config.access_token is fallback.
Mirrors com.ebay.listingmanagement.configuration.KiotaAuthProvider.
"""

from __future__ import annotations

from kiota_abstractions.authentication.access_token_provider import AccessTokenProvider
from kiota_abstractions.authentication.allowed_hosts_validator import (
    AllowedHostsValidator,
)

from .listing_management_configuration import ListingManagementConfiguration
from .token_context import TokenContext


class KiotaAuthProvider(AccessTokenProvider):
    def __init__(self, config: ListingManagementConfiguration) -> None:
        self._config = config

    def get_authorization_token_sync(self) -> str:
        token = TokenContext.get() or self._config.get_access_token()
        if not token:
            raise RuntimeError(
                "No access token. Pass access_token per-call or set "
                "ListingManagementConfiguration.access_token."
            )
        return token

    async def get_authorization_token(
        self,
        uri: str,
        additional_authentication_context: dict[str, object] | None = None,
    ) -> str:
        """Get authorization token for a URI.
        
        This implementation ignores the uri and additional_authentication_context parameters
        as per the AccessTokenProvider interface, using TokenContext or config instead.
        
        Args:
            uri: The URI to authorize (required by AccessTokenProvider interface, not used).
            additional_authentication_context: Additional context (required by AccessTokenProvider interface, not used).
            
        Returns:
            Bearer token from TokenContext or config.
        """
        return self.get_authorization_token_sync()

    def get_allowed_hosts_validator(self) -> AllowedHostsValidator:
        return AllowedHostsValidator(list(self._config.get_allowed_hosts()))
