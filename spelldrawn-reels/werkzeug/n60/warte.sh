#!/bin/bash
# warte.sh <log> [zeilen ENDE]: wartet, bis der Dreh fertig ist
until [ "$(grep -c ENDE $1 2>/dev/null || true)" -ge "${2:-1}" ];do sleep 3;done;tail -3 $1|cut -c1-300
