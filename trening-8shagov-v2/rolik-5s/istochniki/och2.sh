cd /tmp/claude-0/s/087486114843/scratchpad/b3d
bash s5/r.sh 1920 1080 24
for z in "A 0 76" "I 0 134" "H 0 98" "B 0 148"; do v/bin/python s5/anim.py $z 2>&1 | grep --line-buffered -E "^к |Trace|Error:|line .* in <"; done
for q in "A 76" "I 134" "H 98" "B 148"; do set -- $q; [ $(ls s5/pf/$1 | wc -l) = $2 ] || { echo НЕ ХВАТАЕТ $1; exit 1; }; done
python3 - <<'P'
import os
D='s5/dv/'
for a,b in((0,3.1),(11.5,16),(20,26.3),(52.4,58.6),(66.7,76.3),(78.4,81.8)):
    for n in range(int(a*150),int(b*150)+1):
        f=D+'%05d.jpg'%n
        if os.path.exists(f):os.remove(f)
P
bash s5/sbor.sh
