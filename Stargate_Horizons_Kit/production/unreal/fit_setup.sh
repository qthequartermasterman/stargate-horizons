#!/bin/bash
# Isolate the Blender add-on from normal Blender preferences.
set -eu
cd "$(dirname "$0")"
mkdir -p Saved/fitting/mfbhome
cd Saved/fitting
version=3a704344a5245f3d344857255d213f7681bda6ea
if [[ ! -d mfb ]]; then
  git init -q mfb
  git -C mfb fetch --depth 1 https://github.com/Mesh-Wrights/MetaHumanForBlender.git "$version"
  git -C mfb checkout -q --detach FETCH_HEAD
fi
test "$(git -C mfb rev-parse HEAD)" = "$version"
engine="${UE_ENGINE:-/Users/Shared/Epic Games/UE_5.9/Engine}"
dna="$engine/Plugins/MetaHuman/MetaHumanCoreTechLib/Content/ArchetypeDNA/SKM_Face.dna"
HOME="$PWD/mfbhome" BLENDER_USER_RESOURCES="$PWD/mfbhome" "${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --offline-mode --python-exit-code 1 -P mfb/tests/blender_photo_match_test.py -- "$dna" "$PWD/controls" >control.log 2>&1
grep '38 passed, 0 failed' control.log
