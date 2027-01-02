#!/bin/bash
set -eu
cd "$(dirname "$0")"
editor="${UE_EDITOR:-/Users/Shared/Epic Games/UE_5.9/Engine/Binaries/Mac/UnrealEditor}"
mkdir -p Content Saved
"$editor" "$PWD/HorizonsTest.uproject" -unattended -nosplash -nop4 -nosound -NoLiveCoding -NoSteam -stdout -FullStdOutLogOutput -NoMCP -RenderOffscreen -NoLoadStartupPackages -NoTextureStreaming -ExecutePythonScript="$PWD/fit_export.py" >Saved/fit_export.log 2>&1
grep -q 'HORIZONS EXPORTED' Saved/fit_export.log
test -s Saved/fitting/reed.fbx
