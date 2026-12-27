cd /home/claude/sz; while ! grep -q FINE par/tutte.log; do sleep 3; done
for i in sas1914 ita1934 zai1974 mln1983 rmn1984 smd1992 vcz1998 ita2000 col1999 cls2000 msr2002 mln2005 ctn2009 udn2013 int2025 scl2026 lei2016; do timeout 240 python3 par/esitimatrice.py $i 2>&1 | cut -c1-260; done; echo FINITO
