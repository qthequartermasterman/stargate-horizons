#!/bin/bash
set -eu
cd "$(dirname "$0")"
editor="${UE_EDITOR:-/Users/Shared/Epic Games/UE_5.9/Engine/Binaries/Mac/UnrealEditor}"
mkdir -p Content Saved
"$editor" "$PWD/HorizonsTest.uproject" -unattended -nosplash -nop4 -nosound -NoLiveCoding -NoSteam -stdout -FullStdOutLogOutput -NoMCP -RenderOffscreen -NoLoadStartupPackages -NoTextureStreaming -ExecutePythonScript="$PWD/stage.py" >Saved/render.log 2>&1
grep -q 'LogPython: HORIZONS FINISHED' Saved/render.log
for view in Cluster Marcus; do
  test -s "Saved/$view.png"
  grep -q "High resolution screenshot saved as .*/$view.png" Saved/render.log
done
