#!/bin/sh
# Runs all pure-Blood unit tests for pdf_object, pdf_read, pdf_write, and pdf_crypt.
set -e
cd "$(dirname "$0")" || exit 2
BLOOD="${BLOOD:-blood}"

"$BLOOD" test --all-reaching pdf_object pdf_read pdf_write pdf_crypt
