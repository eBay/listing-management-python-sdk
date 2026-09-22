#!/usr/bin/env bash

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

set -euo pipefail

KIOTA_VERSION=$(kiota --version 2>/dev/null | cut -d'+' -f1)
if [ "$KIOTA_VERSION" != "1.35.0" ]; then
  echo "Error: kiota 1.35.0 required, found '${KIOTA_VERSION:-not installed}'"
  echo "See https://learn.microsoft.com/en-us/openapi/kiota/install for installation options."
  exit 1
fi

echo "Generating Listing Management Python SDK with Kiota..."
rm -rf src/ebay_listing_management/generated_kiota

echo "Generating FeedApiClient..."
kiota generate -l python -d specs/openapi/feed.json \
  -c FeedApiClient -n ebay_listing_management.generated_kiota.feed \
  -o src/ebay_listing_management/generated_kiota/feed --ebc --co

echo "Generating InventoryApiClient..."
kiota generate -l python -d specs/openapi/inventory.json \
  -c InventoryApiClient -n ebay_listing_management.generated_kiota.inventory \
  -o src/ebay_listing_management/generated_kiota/inventory --ebc --co

echo "Generating MediaApiClient..."
kiota generate -l python -d specs/openapi/media.json \
  -c MediaApiClient -n ebay_listing_management.generated_kiota.media \
  -o src/ebay_listing_management/generated_kiota/media --ebc --co

echo "Generating StoresApiClient..."
kiota generate -l python -d specs/openapi/stores.json \
  -c StoresApiClient -n ebay_listing_management.generated_kiota.stores \
  -o src/ebay_listing_management/generated_kiota/stores --ebc --co

CODEGEN_PYTHON=""
for candidate in python3.12 python3.11 python3.10 python3; do
  if command -v "$candidate" >/dev/null 2>&1; then
    CODEGEN_PYTHON="$candidate"
    break
  fi
done
if [ -z "$CODEGEN_PYTHON" ]; then
  echo "Error: Python 3 is required to generate the SDK" >&2
  exit 1
fi
VENV=".codegen-venv"
if [ ! -x "$VENV/bin/python" ]; then
  "$CODEGEN_PYTHON" -m venv "$VENV"
fi
"$VENV/bin/pip" install -q --upgrade pip
"$VENV/bin/pip" install -q ruff==0.16.8
if [ -f specs/eBay_Graph.graphqls ]; then
  echo "Generating typed GraphQL client (ariadne-codegen)..."
  PY_VERSION="$("$CODEGEN_PYTHON" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
  case "$PY_VERSION" in
    3.10|3.11|3.12|3.13|3.14) ;;
    *)
      echo "Error: ariadne-codegen needs Python >= 3.10, found $PY_VERSION ($CODEGEN_PYTHON)" >&2
      exit 1
      ;;
  esac
  "$VENV/bin/pip" install -q "ariadne-codegen>=0.19.0"
  mkdir -p src/ebay_listing_management/generated
  rm -rf src/ebay_listing_management/generated/graphql_client
  CONFIG_ARGS=()
  if [ -f ariadne-codegen.toml ]; then
    CONFIG_ARGS=(--config ariadne-codegen.toml)
  fi
  "$VENV/bin/python" -m ariadne_codegen "${CONFIG_ARGS[@]}"
else
  rm -rf src/ebay_listing_management/generated/graphql_client
fi

python3 - <<'PY'
from pathlib import Path

header = """# Copyright 2026 eBay Inc.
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
"""

targets = [
  "src/ebay_listing_management/generated_kiota",
  "src/ebay_listing_management/generated/graphql_client",
]
for target in targets:
  root = Path(target)
  if not root.exists():
    continue
  for path in root.rglob("*.py"):
    text = path.read_text(encoding="utf-8")
    if path.name == "async_base_client.py" and "from __future__ import annotations" not in text:
      text = "from __future__ import annotations\n\n" + text
    if "Licensed under the Apache License, Version 2.0" in text:
      path.write_text(text, encoding="utf-8")
      continue
    path.write_text(header + "\n" + text, encoding="utf-8")
PY

echo "Sorting owned Python imports to match ruff I..."
"$VENV/bin/ruff" check --select I --fix src

echo "Code generation complete!"
