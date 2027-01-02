#!/bin/bash
set -eu
cd "$(dirname "$0")"
editor="${UE_EDITOR:-/Users/Shared/Epic Games/UE_5.9/Engine/Binaries/Mac/UnrealEditor}"
mkdir -p Content Saved
"$editor" "$PWD/HorizonsTest.uproject" -unattended -nosplash -nop4 -nosound -NoLiveCoding -NoSteam -stdout -FullStdOutLogOutput -NoMCP -RenderOffscreen -NoLoadStartupPackages -NoTextureStreaming -ExecutePythonScript="$PWD/portrait.py" >Saved/portrait.log 2>&1
grep -q 'LogPython: HORIZONS FINISHED' Saved/portrait.log
for angle in Portrait Front Angle; do
  path="Saved/${STUDY_PRESET:-Reed03}${angle}.png"
  test -s "$path"
  grep -q "High resolution screenshot saved as .*/$path" Saved/portrait.log
done
