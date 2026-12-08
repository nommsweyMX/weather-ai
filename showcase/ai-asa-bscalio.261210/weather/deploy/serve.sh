#!/bin/sh
# Serve the demo. If DATA_DIR points at a mounted volume (OpenShift PVC) that is still
# empty, seed it with the data baked into the image so the page works on first start.
set -e
SRC=/opt/app-root/src/demo
if [ "$DATA_DIR" != "$SRC/data" ]; then
  mkdir -p "$DATA_DIR"
  [ -f "$DATA_DIR/season.js" ] || cp -r "$SRC/data/." "$DATA_DIR/"
  rm -rf /tmp/site && mkdir -p /tmp/site && cp -r "$SRC/." /tmp/site/ && rm -rf /tmp/site/data && ln -s "$DATA_DIR" /tmp/site/data
  SRC=/tmp/site
fi
exec python3 -m http.server "${PORT:-8080}" --directory "$SRC" --bind 0.0.0.0
