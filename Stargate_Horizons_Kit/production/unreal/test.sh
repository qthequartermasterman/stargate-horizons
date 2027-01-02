#!/bin/bash
set -eu
cd "$(dirname "$0")"
editor="${UE_EDITOR:-/Users/Shared/Epic Games/UE_5.9/Engine/Binaries/Mac/UnrealEditor}"
mkdir -p Content Saved
"$editor" "$PWD/HorizonsTest.uproject" -unattended -nosplash -nop4 -nosound -NoLiveCoding -NoSteam -stdout -FullStdOutLogOutput -nullrhi -run=pythonscript -script="$PWD/${1:-probe}.py" > "Saved/${1:-probe}.log" 2>&1
