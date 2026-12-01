#!/bin/bash

# Usage: `./get-input.sh [day] [year]`
# This will get the individual puzzle input for a specific day and store it as `input.txt`.
# Both params are optional and will default to the current day/year if omitted.
# Note that your personal SESSION_ID must be specified in a `.env`.

set -a && source .env && set +a

day=$((10#${1:-$(date +%d)}))
year=$((10#${2:-$(date +%Y)}))
dir="$(printf "./%04d/%02d" $year $day)"

mkdir -p "$dir"
curl -s -o "$dir/input.txt" -H "Cookie: session=$SESSION_ID" "https://adventofcode.com/$year/day/$day/input"
