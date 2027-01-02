#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p Saved
"${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --disable-autoexec ../sets/oatc/build/X/OATC-X.blend --python-exit-code 1 -P export_cluster.py >Saved/export.log 2>&1
