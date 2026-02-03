#!/bin/bash
set -e

echo "Building all mdBooks..."

set -euo pipefail

cp ./index.hbs ./theme/index.hbs
cp ./favicon.png ./theme/favicon.png

latest_version=$(ls -v | grep '^v[0-9]' | tail -n 1)
cp -r ./$latest_version/* ./latest

for version in v*/ latest; do
  echo "Building $version ..."

  version_name=$(basename "$version")
  mkdir -p "$version/theme"
  cp ./favicon.png "$version/theme/favicon.png"

  sed -E "
    # remove existing selected
    s|[[:space:]]selected(=[\"'][^\"']*[\"'])?||g;
    # add selected to this version
    s|(value=\"/${version_name}/index.html\")|\1 selected|
  " ./index.hbs > "$version/theme/index.hbs"

  (cd "$version" && mdbook build)

  # Exclude print.html and index.html from Pagefind indexing
  for file in "$version/book/print.html" "$version/book/index.html"; do
    if [ -f "$file" ]; then
      sed -i '' 's/<body/<body data-pagefind-ignore="all"/' "$file"
    fi
  done

  (cd "$version" && python -m pagefind --site book)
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

# 4. Exclude print.html and index.html from Pagefind indexing in combined book
echo "Marking files to exclude from search..."
find book -name "print.html" -o -name "index.html" | while read -r file; do
  sed -i '' 's/<body/<body data-pagefind-ignore="all"/' "$file"
done

# 5. Run Pagefind indexing
echo "Running Pagefind indexing..."
python -m pagefind --site book

echo "✅ All versions built and indexed into ./book/"
