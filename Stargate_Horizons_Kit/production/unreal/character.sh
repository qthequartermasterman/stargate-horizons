#!/bin/bash
set -eu
cd "$(dirname "$0")"
editor="${UE_EDITOR:-/Users/Shared/Epic Games/UE_5.9/Engine/Binaries/Mac/UnrealEditor}"
mkdir -p Content Saved
for pass in 1 2; do
  log="Saved/character$pass.log"
  "$editor" "$PWD/HorizonsTest.uproject" -unattended -nosplash -nop4 -nosound -NoLiveCoding -stdout -FullStdOutLogOutput -NoMCP -RenderOffscreen -ExecutePythonScript="$PWD/character_check.py" >"$log" 2>&1
  grep 'LogPython: HORIZONS' "$log"
  grep -q 'HORIZONS CHARACTER' "$log"
done
grep -q 'HORIZONS CHARACTER VERIFIED' "$log"
