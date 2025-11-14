#!/bin/bash
set -e

./build_all.sh

echo "🚀 Serving combined documentation on http://localhost:3000 ..."

python3 -m http.server 3000 --directory book
