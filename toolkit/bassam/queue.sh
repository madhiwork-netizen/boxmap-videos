#!/bin/bash
# queue.sh "N:cfg:suf N:cfg:suf ..."  — 2 بالتوازي
cd /home/claude/hf
for job in $1; do echo $job; done | xargs -P2 -I{} bash -c 'IFS=: read N C S <<< "{}"; ./build5.sh $N $C $S'
