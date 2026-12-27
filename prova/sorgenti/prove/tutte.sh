cd /home/claude/sz
for i in ita1934 ita2000 cls2000 sma2001 int2002 jvn2007 ctn2009 udn2013 lei2016 crn2017 cnf2018 int2025 scl2026 rig2026 smr2030 frz2004 msr2002; do timeout 80 python3 par/imm.py $i 360 640 2>&1 | tail -1 | cut -c1-300; done; echo FINE
