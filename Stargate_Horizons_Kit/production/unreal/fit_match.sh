#!/bin/bash
set -eu
cd "$(dirname "$0")"
root="$PWD"
cd Saved/fitting
magick "$root"/../../references/characters/marcus/head.png -crop 836x941+0+0 +repage three_quarter.png
HOME="$PWD/mfbhome" BLENDER_USER_RESOURCES="$PWD/mfbhome" "${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --offline-mode --python-exit-code 1 -P "$root/fit_match.py" >match.log 2>&1
