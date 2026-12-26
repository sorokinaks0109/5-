cd /tmp/claude-0/s/087486114843/scratchpad/b3d
bash s5/r.sh 1920 1080 24
for z in "A 0 76" "E 0 92" "I 0 134" "H 0 98" "B 0 148" "F 0 98"; do v/bin/python s5/anim.py $z 2>&1 | grep --line-buffered -E "^к |Trace|Error:|line .* in <"; done
for q in "A 76" "E 92" "I 134" "H 98" "B 148" "F 98"; do set -- $q; [ $(ls s5/pf/$1 | wc -l) = $2 ] || { echo НЕ ХВАТАЕТ $1; exit 1; }; done
rm -f s5/dv/*.jpg
bash s5/sbor.sh
