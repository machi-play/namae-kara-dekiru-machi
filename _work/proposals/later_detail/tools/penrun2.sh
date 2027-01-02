#!/bin/bash
# usage: penrun.sh app.html outdir   (instrument, dump 24 towns, analyze)
SP=/tmp/claude-0/s/053378638906/scratchpad; PA=$SP/pen_all
APP=$1; OUT=$2; mkdir -p $OUT
node $PA/fin/instr2.js $APP $OUT/inst.html || exit 1
read GL SL < <(python3 $SP/mm/penlines.py $OUT/inst.html)
echo "GROUND=$GL SKIPL=$SL" > $OUT/lines.txt
cd $PA
node tools/dump.js ${JOBS:-fin/jobs24.json} $OUT/d $OUT/inst.html > $OUT/dump.log 2>&1
for j in $OUT/d/*.json; do case $j in *.pen.json) continue;; esac; b=${j%.json}; [ -f $b.pen.json ] && continue; GROUND=$GL SKIPL=$SL timeout 900 node tools/analyze.js $b > /dev/null 2>>$OUT/ana.err; done
rm -f $OUT/d/*.bin; echo DONE > $OUT/status
