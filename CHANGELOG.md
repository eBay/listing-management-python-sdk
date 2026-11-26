# ChangeLog

## 0.2.0 (11/26/2026)

### Breaking changes

- The following operations were removed from `MediaClient`:
  - `create_image_from_file`

- Removed the `http_allowed_hosts` argument of `ListingManagementConfiguration`. Plain `http` is now accepted only for loopback hosts (`127.0.0.1`, `::1` or `localhost`) that are in `allowed_hosts`; add the host there instead.

### Security

- The Kiota auth provider no longer returns the access token for an untrusted URL. The GraphQL clients raise `ValueError` instead of sending the token when `graphql_base_url` is not trusted, including after it was changed or a host was removed from `allowed_hosts`.

### Added

- `ListingManagementConfiguration.is_trusted_url(url)` and `LOOPBACK_HOSTS` in `ebay_listing_management.configuration`. A URL is trusted when its host is in `allowed_hosts` and it uses `https`, or `http` on a loopback host.

### Changed

- Updated the `media` OpenAPI document to the latest definitions.
- Updated the GraphQL schema to the latest definitions.
- `get_allowed_hosts()` returns hosts lowercased and without IPv6 brackets, so `[::1]` and `::1` match.
- A rejected base URL now says whether the scheme or the host is not trusted.
