#!/usr/bin/env bash

set -euo pipefail

# Set required files/paths here
REQUIRED_PATHS=(
  "src/aggregate/examples.md"
  "src/aggregate/tool.md"
  "src/batch/examples.md"
  "src/batch/tool.md"
  "src/compare/examples.md"
  "src/compare/tool.md"
  "src/core/examples.md"
  "src/core/guardrails.md"
  "src/core/output.md"
  "src/core/tool.md"
  "src/pooled/amplicons_mode.md"
  "src/pooled/examples.md"
  "src/pooled/genome_mode.md"
  "src/pooled/mixed_mode.md"
  "src/pooled/tool.md"
  "src/pooledwgscompare/examples.md"
  "src/pooledwgscompare/tool.md"
  "src/pro/tool.md"
  "src/wgs/examples.md"
  "src/wgs/tool.md"
  "src/SUMMARY.md"
)

# Collect version directories and sort naturally
versions=($(ls -d v* | sort -V))

echo "Found versions: ${versions[*]}"

# Iterate over versions, skipping the first (there is no previous to copy from)
for ((i=1; i<${#versions[@]}; i++)); do
    current="${versions[$i]}"
    prev="${versions[$((i-1))]}"

    echo "Checking $current (previous: $prev)"

    for path in "${REQUIRED_PATHS[@]}"; do
        if [ ! -e "$current/$path" ]; then
            echo " - Missing $path in $current"

            # Walk backwards to find an existing copy
            source_dir=""
            for ((j=i-1; j>=0; j--)); do
                candidate="${versions[$j]}"
                if [ -e "$candidate/$path" ]; then
                    source_dir="$candidate"
                    break
                fi
            done

            if [ -z "$source_dir" ]; then
                echo "   !! Could not find $path in any earlier version!"
                exit 1
            fi

            echo "   → Copying from $source_dir/$path to $current/$path"

            # Create parent directories if missing
            mkdir -p "$(dirname "$current/$path")"

            # Copy file or directory
            if [ -d "$source_dir/$path" ]; then
                cp -r "$source_dir/$path" "$current/$path"
            else
                cp "$source_dir/$path" "$current/$path"
            fi
        else
            echo " - $path already exists in $current"
        fi
    done
done

echo "Done!"

echo "Generating dropdown options..."

# Create list of <option> elements for version.md
options_version_md=""
options_version_md+="  <option value=\"\">-- Choose version --</option>\n"
options_version_md+="  <option value=\"latest/index.html\">Latest</option>\n"

for ((i=${#versions[@]}-1; i>=0; i--)); do
    v="${versions[i]}"
    options_version_md+="  <option value=\"/$v/index.html\">$v</option>\n"
done

# Create list of <option> elements for index.hbs
options_index_hbs=""
options_index_hbs+="                                <option value=\"/about.html\">Home</option>\n"
options_index_hbs+="                                <option value=\"/latest/index.html\">Latest</option>\n"

for ((i=${#versions[@]}-1; i>=0; i--)); do
    v="${versions[i]}"
    options_index_hbs+="                                <option value=\"/$v/index.html\">$v</option>\n"
done

#Patch /src/version.md
version_md_file="src/version.md"

if [ -f "$version_md_file" ]; then
    echo "Updating $version_md_file"

    # Replace everything between <select> and </select>
    awk -v repl="$options_version_md" '
        /<select/{ in_block=1; print; print repl; next }
        /<\/select>/{ in_block=0 }
        !in_block
    ' "$version_md_file" > "$version_md_file.tmp"

    mv "$version_md_file.tmp" "$version_md_file"
else
    echo "WARNING: $version_md_file not found."
fi

# Patch index.hbs
index_hbs_file="index.hbs"

if [ -f "$index_hbs_file" ]; then
    echo "Updating $index_hbs_file"

    awk -v repl="$options_index_hbs" '
        /<select/{ in_block=1; print; print repl; next }
        /<\/select>/{ in_block=0 }
        !in_block
    ' "$index_hbs_file" > "$index_hbs_file.tmp"

    mv "$index_hbs_file.tmp" "$index_hbs_file"
else
    echo "WARNING: $index_hbs_file not found."
fi

# Create placeholder src/<version>/index.html pages for the meta-book sidebar.
# SUMMARY.md links each version to ./<version>/index.html; mdbook needs the file to exist.
for v in "${versions[@]}"; do
    if [ ! -e "src/$v/index.html" ]; then
        echo "Creating placeholder src/$v/index.html"
        mkdir -p "src/$v"
        echo "# $v" > "src/$v/index.html"
    fi
done

# Patch src/SUMMARY.md: regenerate the per-version sidebar links (newest first)
# that follow the [Latest] entry.
summary_file="src/SUMMARY.md"

if [ -f "$summary_file" ]; then
    echo "Updating $summary_file"

    options_summary_md=""
    for ((i=${#versions[@]}-1; i>=0; i--)); do
        v="${versions[i]}"
        options_summary_md+="[$v](./$v/index.html)\n"
    done

    awk -v repl="$options_summary_md" '
        /^\[v[0-9]/ {
            if (!done) { printf "%s", repl; done=1 }
            next
        }
        { print }
    ' "$summary_file" > "$summary_file.tmp"

    mv "$summary_file.tmp" "$summary_file"
else
    echo "WARNING: $summary_file not found."
fi

echo "Done."
