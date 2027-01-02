#!/bin/sh
# apply every fix_attach_*.py in turn: apply_all.sh IN.html OUT.html
set -e
D=$(dirname "$0"); cur="$1"; tmp="$2.tmp"
for f in "$D"/fix_attach_awning.py "$D"/fix_attach_benches.py "$D"/fix_attach_bunting.py "$D"/fix_attach_hospital.py "$D"/fix_attach_lamps.py "$D"/fix_attach_net.py "$D"/fix_attach_tower.py; do python3 "$f" --src "$cur" -o "$tmp" >/dev/null; mv "$tmp" "$2"; cur="$2"; done
echo "wrote $2"
