# python3 par/fin.py W H id:1 id:0 ...   (1 vinta, 0 persa)   t=ms nell'ambiente: quando scattare
import sys,os;sys.path.insert(0,'par')
from tuo import *
W,H=int(sys.argv[1]),int(sys.argv[2]);T=int(os.environ.get('t','5200'))
DR=['msr2002','sas1914','int2025','smd1992'];RG=['mln2005','ita1990','ita2000']
with sync_playwright() as p:
    b,c,pg,e,ev=apri(p,W,H);w=pg.wait_for_timeout
    for s in sys.argv[3:]:
        i,ok=s.split(':');ok=int(ok)
        if i in DR:
            sc={'msr2002':(4,0) if ok else (2,1),'sas1914':(3,2) if ok else (1,4),'int2025':(6,1) if ok else (0,2),'smd1992':(1,0) if ok else (0,1)}[i]
            js=f"hideUI();ZDR={{id:'{i}',Y:Object.assign({{}},ZDK['{i}'],{{wem:0,rg:0}})}};score={{h:{sc[0]},a:{sc[1]}}};zDrFine({ok});0"
        elif i=='zai1974':js=f"hideUI();score={{h:{3 if ok else 0},a:3}};zZaFine({ok});0"
        elif i=='sma2001':js=f"hideUI();M={{}};score={{h:{31 if ok else 12},a:0}};gol={31 if ok else 3};zJpFine({ok});0"
        elif i=='ctn2009':js=f"hideUI();M={{}};ZDC={{tg:0}};zMsDopo({{kind:'{'goal' if ok else 'miss'}',sub:''}});0"
        elif i in RG or i=='col1999':js=f"hideUI();ZRX={'null' if i=='col1999' else ('ZRXC.'+i+'()' if i!='ita2000' else '(typeof ZRX0!==\"undefined\"?ZRX0:ZRX)')};ZRG={{solo:{1 if i=='col1999' else 0},a:[1,1,1,0,1],b:[1,0,0,1],sv:{3 if ok else 1}}};score={{h:3,a:0}};zRgFine({ok});0"
        else:js=f"zLgApri('{i}',1);setTimeout(()=>{{hideUI();zLgFinale({ok});}},900);0"
        try:
            ev(js);w(T+(900 if i not in DR else 0));pg.screenshot(path=f"par/im/f_{i}_{ok}_{W}.png")
        except Exception as x:print(i,str(x)[:200])
        print(i,e[-2:]);e.clear()
        ev("{const o=document.getElementById('zZa');if(o)o.remove();try{zZaPulisci();}catch(e){}showModePicker();}0");w(700)
    b.close()
