#!/bin/bash
set -e

echo "Building all mdBooks..."

set -euo pipefail

cp ./index.hbs ./theme/index.hbs

latest_version=$(ls -v | grep '^v[0-9]' | tail -n 1)
cp -r ./$latest_version/* ./latest

for version in v*/ latest; do
  echo "Building $version ..."

  version_name=$(basename "$version")
  mkdir -p "$version/theme"

  sed -E "
    s/[[:space:]]selected(=[\"'][^\"']*[\"'])?//g;                    # remove existing selected
    s|(value=\"/${version_name}/index.html\")|\1 selected|            # add selected to this version
  " ./index.hbs > "$version/theme/index.hbs"

  (cd "$version" && mdbook build)
done

# 2. Build the meta book (landing page)
echo "Building meta-book ..."
mdbook build .

# 3. Copy all version outputs into the meta-book output
for version in v*/ latest; do
  echo "Copying $version/book -> book/$version ..."
  rm -rf "book/$version"
  cp -r "$version/book" "book/$version"
done

echo "✅ All versions built into ./book/"
