#!/bin/bash
set -e

echo "Building all mdBooks..."

set -euo pipefail

# Cross-platform sed in-place edit (macOS uses -i '', Linux uses -i)
sedi() {
  if [[ "$OSTYPE" == "darwin"* ]]; then
    sed -i '' "$@"
  else
    sed -i "$@"
  fi
}

# Function to configure Pagefind indexing on HTML files
# Adds data-pagefind-body to content div and sets the title metadata
# Usage: configure_pagefind <directory> <format> <version_label>
# format: "page_only" for just page title, "with_version" for "Page (version)"
configure_pagefind() {
  local dir="$1"
  local format="$2"
  local version_label="$3"

  find "$dir" -name "*.html" ! -name "print.html" ! -name "index.html" ! -name "404.html" ! -name "toc.html" | while read -r file; do
    # Extract page title from <title>Page Title - CRISPResso vX.X.X</title>
    page_title=$(grep -o '<title>[^<]*</title>' "$file" | sed 's/<title>//;s/<\/title>//;s/ - CRISPResso.*//')

    if [ -n "$page_title" ]; then
      if [ "$format" = "page_only" ]; then
        meta_title="$page_title"
      else
        meta_title="$page_title ($version_label)"
      fi

      # Add data-pagefind-body and title metadata to content div
      sedi "s|<div id=\"content\" class=\"content\">|<div id=\"content\" class=\"content\" data-pagefind-body data-pagefind-meta=\"title:$meta_title\">|" "$file"

      # Add type filter based on page type
      if [[ "$file" == *"/parameters.html" ]]; then
        sedi 's|data-pagefind-body|data-pagefind-body data-pagefind-filter="type:parameter"|' "$file"
      elif [[ "$file" == *"/examples.html" ]]; then
        sedi 's|data-pagefind-body|data-pagefind-body data-pagefind-filter="type:example"|' "$file"
      else
        sedi 's|data-pagefind-body|data-pagefind-body data-pagefind-filter="type:docs"|' "$file"
      fi
    fi
  done
}

cp ./index.hbs ./theme/index.hbs
cp ./favicon.png ./theme/favicon.png

latest_version=$(ls -v | grep '^v[0-9]' | tail -n 1)
cp -r ./$latest_version/* ./latest

for version in v*/ latest; do
  echo "Building $version ..."

  version_name=$(basename "$version")
  
  # Copy entire canonical theme to version directory
  rm -rf "$version/theme"
  cp -r ./theme "$version/theme"

  # Set correct version as selected in dropdown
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
      sedi 's/<body/<body data-pagefind-ignore="all"/' "$file"
    fi
  done

  # Configure Pagefind: add data-pagefind-body and page-only titles
  configure_pagefind "$version/book" "page_only" ""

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

# 4. Exclude print.html, index.html, and entire latest/ directory from global Pagefind index
echo "Marking files to exclude from global search..."
find book -name "print.html" -o -name "index.html" | while read -r file; do
  sedi 's/<body/<body data-pagefind-ignore="all"/' "$file"
done

# Exclude latest/ from global search (it's a duplicate of the most recent version)
find book/latest -name "*.html" | while read -r file; do
  sedi 's/<body/<body data-pagefind-ignore="all"/' "$file"
done

# 5. Update titles for global search to include version: "Page (version)"
# Also add version sort value so newer versions appear first
# Skip latest/ since it's excluded from global search
echo "Updating search titles for global index..."
for version in v*/; do
  version_name=$(basename "$version")
  # Convert version to sortable number: v2.3.3 -> 20303 (major*10000 + minor*100 + patch)
  version_num=$(echo "$version_name" | sed 's/v//' | awk -F. '{printf "%d", $1*10000 + $2*100 + $3}')

  # Replace existing pagefind title with version-qualified title and add sort value
  find "book/$version_name" -name "*.html" ! -name "print.html" ! -name "index.html" ! -name "404.html" ! -name "toc.html" | while read -r file; do
    # Extract the current page title from the existing attribute (format: data-pagefind-meta="title:PageTitle")
    current_title=$(grep -o 'data-pagefind-meta="title:[^"]*"' "$file" | sed 's/data-pagefind-meta="title://;s/"//')
    if [ -n "$current_title" ]; then
      new_title="$current_title ($version_name)"
      # Add title and sort value
      sedi "s|data-pagefind-meta=\"title:[^\"]*\"|data-pagefind-meta=\"title:$new_title\" data-pagefind-sort=\"version:$version_num\"|" "$file"
    fi
  done
done

# 6. Run Pagefind indexing
echo "Running Pagefind indexing..."
python -m pagefind --site book

echo "✅ All versions built and indexed into ./book/"
