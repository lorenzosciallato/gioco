# il gatto da solo sul prato, a fotogrammi esatti: banco.py uscita t1,t2,... [colonne]
import sys,base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
T=[float(x) for x in sys.argv[2].split(',')];N=int(sys.argv[3]) if len(sys.argv)>3 else 4
X0,Y0,W,H,K=1040,1790,420,250,2
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':W*K,'height':H*K});pg.on('pageerror',lambda x:print('ERR',str(x)[:300]))
    pg.goto('http://localhost:8133/f1.mp3') if 0 else pg.set_content('<body style="margin:0"><canvas id=c width=%d height=%d></canvas>'%(W*K,H*K));pg.add_script_tag(path='../g102/pub/gatto.js')
    pg.evaluate("([x,y,k])=>{window.A=ZGATTO(document.getElementById('c'),{k,d:1,ox:-x*k,oy:-y*k,dx:2400,basso:2125,grande:1.35,passo:1,vol:()=>0,ok:()=>true,fine:()=>{}});A.fermo=true;}",[X0,Y0,K]);pg.wait_for_timeout(900)
    bg=cv2.resize(cv2.imread('/tmp/m1.png')[Y0:Y0+H,X0:X0+W],(W*K,H*K)).astype(float);fs=[]
    for t in T:
        d=pg.evaluate("t=>{let n=0;while(A.T<t&&n++<9000)A.muovi(1/240);A.disegna();return document.getElementById('c').toDataURL()}",t);i=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1);a=i[...,3:]/255.;f=(bg*(1-a)+i[...,:3]*a).astype(np.uint8);cv2.putText(f,'%.2f'%t,(8,24),0,.7,(255,255,255),2);fs.append(f)
    np.save('/tmp/fs.npy',np.array(fs));w=1880//N;fs=[cv2.resize(f,(w,int(w*H/W)),interpolation=cv2.INTER_AREA) for f in fs]
    while len(fs)%N:fs.append(fs[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(fs[i:i+N]) for i in range(0,len(fs),N)]))
