cd /home/claude/sz; for i in "$@"; do timeout 75 python3 par/imm.py $i 2>&1 | tail -1 | cut -c1-300; done
