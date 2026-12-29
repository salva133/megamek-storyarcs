#!/bin/bash
# run.sh <arc> [-Dproperty=value ...] [name=result ...]: plays one arc in a copy of the MekHQ working folder.
# run.sh --build <arc> <out.cpnx.gz>: writes the start campaign with .tools/<arc>/Builder.java.
# MEKHQ names the MekHQ folder. It is only read. Needs JDK 21 and xvfb-run.
set -e
: "${MEKHQ:?set MEKHQ to the MekHQ folder}"
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd)
MODE=arc; if [ "$1" = --build ]; then MODE=build; shift; fi
ARC=$1; shift; [ -f "$ROOT/$ARC/storyArc.xml" ] || { echo "no arc $ARC"; exit 1; }
if [ $MODE = build ]; then TARGET=$(realpath -m "$1"); shift; fi
mkdir -p "$ROOT/.build/run"; WORK=$(mktemp -d "$ROOT/.build/run/$ARC.XXXX"); cd "$WORK"
mkdir -p classes data logs userdata/storyarcs
for f in lib mmconf; do ln -s "$MEKHQ/$f" "$f"; done
for f in "$MEKHQ"/data/*; do [ "$(basename "$f")" = storyarcs ] || ln -s "$f" data/; done
cp -r "$ROOT/$ARC" userdata/storyarcs/
shopt -s nullglob
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
javac -nowarn -encoding UTF-8 -d classes -cp "lib/*" "$HERE/Harness.java" "$ROOT/.tools/$ARC"/*.java
PROPS=(); PLAN=(); for a in "$@"; do case $a in -D*) PROPS+=("$a");; *) PLAN+=("$a");; esac; done
if [ $MODE = build ]; then ARGS=(build "$TARGET"); else ARGS=(arc "$ARC" "${PLAN[@]}"); fi
LC_ALL=C.UTF-8 timeout "${LIMIT:-5400}" xvfb-run -a java "-Xmx${HEAP:-4200m}" -Dsun.jnu.encoding=UTF-8 -Dsentry.dsn= -Dmaxdays=7000 \
  "-Dbtn=(?i).*(continue.as.ordered|advance|done|skip.all).*" "${PROPS[@]}" -cp "classes:lib/*" Harness "${ARGS[@]}" > out.log 2>&1 || true
grep -a '^@@' out.log | cut -c4- || true
echo "log: $WORK/out.log"
