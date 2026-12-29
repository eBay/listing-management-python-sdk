# Listing Management Python SDK

Python client for creating and managing eBay listings through Feed, Inventory, Media, Stores, and GraphQL.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

Install from [PyPI](https://pypi.org/project/ebay-listing-management-python-sdk/):

```bash
pip install ebay-listing-management-python-sdk
```

## Usage

```python
from ebay_listing_management import ListingManagementClient, ListingManagementConfiguration

config = ListingManagementConfiguration()
config.set_access_token("<user access token>")
client = ListingManagementClient(config)
```

The facade exposes `client.feed`, `client.inventory`, `client.media`, `client.stores`, `client.graphql`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
