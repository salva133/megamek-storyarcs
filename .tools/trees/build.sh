#!/bin/bash
# build.sh: draws the story trees into .build/trees and copies them to .docs/<arc>/decision_tree.png
set -e
cd "$(dirname "$0")"; ROOT=$(cd ../.. && pwd); O=$ROOT/.build/trees
export PYTHONDONTWRITEBYTECODE=1
for s in three_arcs young_wolves choir_of_ash steel_wolves; do python3 $s.py; done
node shot.js "$O"/*.html
[ "$1" = --draft ] || for p in "$O"/*.png; do cp "$p" "$ROOT/.docs/$(basename "$p" .png)/decision_tree.png"; done
