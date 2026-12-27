import sys;sys.path.insert(0,'par')
from tuo import *
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,390,844)
    print(ev("JSON.stringify({w:ZWHERE,e:ZPAE})")[:6000]);print(ev("(()=>{const o={};for(const k of ['CH_TEAMS','DB','TEAMS','ALLT','SQUADRE'])try{const v=eval(k);o[k]=Array.isArray(v)?v.map(t=>t.name+(t.reg||t.sud||'')):Object.keys(v)}catch(e){}return JSON.stringify(o)})()")[:5000]);b.close()
