cd /tmp/claude-0/s/087486114843/scratchpad/b3d
for s in bylo stalo; do v/bin/python s5/uch.py $s s5/o/$s.png $1 $2 $3 2>&1 | grep -E 'Traceback|line [0-9]+, in <m|Error|нет модели' | grep -v CUEW & done; wait; montage s5/o/bylo.png s5/o/stalo.png -tile 1x -geometry +4+4 s5/o/v.png
