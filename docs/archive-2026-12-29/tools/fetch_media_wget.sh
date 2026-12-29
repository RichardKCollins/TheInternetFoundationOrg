#!/bin/sh
# Fetch files listed one URL per line in $1 into the wget mirror tree, politely, recording them in a second WARC.
# Usage: sh tools/fetch_media_wget.sh URL_LIST CAPTURE_DIR WARC_BASENAME
set -u
LIST="$1"; CAP="$2"; WARC="$3"
UA="Mozilla/5.0 (archival copy for site owner Richard Collins; Grok Bot)"
wget --input-file="$LIST" --wait=1 --random-wait --no-verbose \
  --user-agent="$UA" \
  --directory-prefix="$CAP/wget-mirror" --force-directories --no-host-directories \
  --warc-file="$CAP/warc/$WARC" --warc-cdx \
  >> "$CAP/wget-media.log" 2>&1
echo "wget exit $?"
