#!/bin/bash
# Regenerates REST clients using Kiota (Python).
set -e

KIOTA="${KIOTA:-$HOME/.dotnet/tools/kiota}"
if [ -z "${DOTNET_ROOT:-}" ] && [ -x "/opt/homebrew/bin/dotnet" ]; then
  DOTNET_ROOT="$(dirname "$(dirname "$(readlink /opt/homebrew/bin/dotnet 2>/dev/null || echo /opt/homebrew/bin/dotnet)")")"
  export DOTNET_ROOT
fi
if ! command -v "$KIOTA" >/dev/null 2>&1 && [ ! -x "$KIOTA" ]; then
  echo "Kiota executable not found: $KIOTA" >&2
  exit 1
fi

echo "Generating Listing Management Python SDK REST clients..."
rm -rf src/ebay_listing_management/generated_kiota
mkdir -p src/ebay_listing_management/generated_kiota
mkdir -p src/graphql/operations

echo "Generating Feed API client..."
"$KIOTA" generate -l python -d specs/openapi/feed.json \
  -c FeedApiClient -n ebay_listing_management.generated_kiota.feed \
  -o src/ebay_listing_management/generated_kiota/feed --ebc --co

echo "Generating Inventory API client..."
"$KIOTA" generate -l python -d specs/openapi/inventory.json \
  -c InventoryApiClient -n ebay_listing_management.generated_kiota.inventory \
  -o src/ebay_listing_management/generated_kiota/inventory --ebc --co

echo "Generating Media API client..."
"$KIOTA" generate -l python -d specs/openapi/media.json \
  -c MediaApiClient -n ebay_listing_management.generated_kiota.media \
  -o src/ebay_listing_management/generated_kiota/media --ebc --co

echo "Generating Stores API client..."
"$KIOTA" generate -l python -d specs/openapi/stores.json \
  -c StoresApiClient -n ebay_listing_management.generated_kiota.stores \
  -o src/ebay_listing_management/generated_kiota/stores --ebc --co

echo "Generating typed GraphQL client (ariadne-codegen)..."
# Statically-typed GraphQL client + Pydantic models, generated from the eBay
# GraphQL schema and the operation documents in graphql/operations. This is the
# Python analogue of the Java SDK's Apollo codegen and replaces any dynamic /
# untyped GraphQL client. Configuration lives in pyproject.toml
# ([tool.ariadne-codegen]).
rm -rf src/ebay_listing_management/generated/graphql_client
python3 -m ariadne_codegen --config pyproject.toml

python3 - <<'PY'
from pathlib import Path

header = """# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the \"License\");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an \"AS IS\" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""

targets = [
  "src/ebay_listing_management/generated_kiota",
  "src/ebay_listing_management/generated/graphql_client",
]
for target in targets:
  for path in Path(target).rglob("*.py"):
    text = path.read_text(encoding="utf-8")
    # Ariadne 0.19's copied transport evaluates PEP 604 unions at import time.
    # Postpone annotations during generation for the SDK's Python 3.9 support.
    if path.name == "async_base_client.py" and "from __future__ import annotations" not in text:
      text = "from __future__ import annotations\n\n" + text
    if "Licensed under the Apache License, Version 2.0" in text:
      continue
    path.write_text(header + "\n" + text, encoding="utf-8")
PY

echo "Code generation complete!"
