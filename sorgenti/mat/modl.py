# la scena della matta come pezzo del gioco: g102/pub/locura.js
import re,json,base64
s=open('corsa_v1.js',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r("const $=i=>document.getElementById(i),","const $=i=>root.querySelector('[data-z=\"'+i+'\"]'),")
# la testa e' quella vera del menu, che ride
r("if(IM.testa)X.drawImage(IM.testa,-345,-735,820,950);","if(!P.nt)X.drawImage(opz.testa,-345,-735,820,950);")
r("if(IM.testa)X.drawImage(IM.testa,-8,-82+Math.sin(ora*.05)*1.200,38,44);","X.drawImage(opz.testa,-8,-82+Math.sin(ora*.05)*1.200,38,44);")
r("carica('testa',D.testa),","")
# suoni e musica sono quelli del gioco
i=s.index("let AC=null,BU=null");j=s.index("// ---------- regia");s=s[:i]+"const suono=(v,r)=>opz.suona(v,r);\n"+s[j:]
r("XI=9200;","XI=opz.breve?5400:9200;")
r("let fase='attesa'","let vivo=true,mE=1,XO=0,cresce=1,fase='attesa'")
i=s.index("function inizia(){");j=s.index("function scena(){")
s=s[:i]+"""// si parte dal campo del menu: stessa inquadratura, poi la telecamera scende piano sul prato
const M0=opz.menu,camMenu=()=>-(M0.oriz/sc+74-HH*.5-ST*.4)/.2;
function parti(){go('attesa');x=XI;P={...FERMA,nt:1};hy=-alto(P);altro=1;scu_=barre=fili=taglio=fx=0;reg=sel=-1;po=null;mE=1;cresce=0;cam={x:x-40,y:camMenu(),z:.2,r:0};al=PI;vel=1;titolo('');bott();$('in').hidden=true;$('pa').hidden=true;}
// dove va a finire la testa sul prato, in misure dello schermo
function testa(){const a=FERMA.inc*gr,b=(FERMA.inc+FERMA.te)*gr,z=.215,p=[61*.6,-243*.6],h=-alto(FERMA);let u=10*Math.cos(a)+704*Math.sin(a),v=10*Math.sin(a)-704*Math.cos(a);u+=p[0]*Math.cos(b)-p[1]*Math.sin(b);v+=p[0]*Math.sin(b)+p[1]*Math.cos(b);return{x:(XO+195+(u+40)*z)*sc,y:(HH*.5+ST*.4+(h+v-CY())*z)*sc,h:855*.6*z*sc,r:FERMA.inc+FERMA.te};}
const nasci=()=>{if(fase==='attesa'){go('nasce');mE=0;cam.y=CY();cam.z=.215;suono(.45,1.550);}};
"""+s[j:]
r("$('in').hidden=true;$('ri').hidden=false;taglio=0;reg=sel=-1;","$('in').hidden=false;taglio=0;reg=sel=-1;")
r("$('ri').hidden=true;$('pa')","$('pa')",0) if 0 else None
s=s.replace("$('ri').hidden=true;","")
r(" if(fase==='ferma'){"," if(fase==='attesa'||fase==='nasce'){if(fase==='attesa'){const q=ss(0,.75,tk);mE=1-q;cam.y=mx(camMenu(),CY(),q);cam.z=mx(.2,.215,q);}else{const u=cl(tk/.5,0,1);cresce=1-Math.exp(-6.5*u)*Math.cos(u*11);if(u>=1){cresce=1;go('ferma');}}P={...FERMA,nt:1};hy=-alto(P);}\n else if(fase==='ferma'){")
r("if(tk>1.100)go('corsa')","if(tk>(opz.breve?.35:1.250))go('corsa')")
r("cam.x+=(x-150-cam.x)*dt*2;","cam.x+=(x-150-cam.x)*dt*2*ss(.1,.8,tk);")
r("Math.abs(s(tk*8.6))","Math.abs(s(tk*8.6))*ss(0,.12,tk)")
r("go('taglia');titolo","opz.ridi();go('taglia');titolo")
# il cielo e le colline combaciano col menu
r("let l=195-cxb-(cam.x-3000)*0;l=cl(195-w*.42-(cam.x-4500)*.05,W-w+4,-4);","let l=cl(195-w*.42-(cam.x-4500)*.05,W+XO-w+4,-4-XO);")
r("const s=.40*(1+(k-1)*.42)*Math.max(1,HH/800),w=2450*s,h=1246*s,cxb=1225*s+(cam.x-3000)*-.028*(1+(k-1)*.42);","const s=mx(.40*(1+(k-1)*.42)*Math.max(1,HH/800),M0.s/sc,mE),w=2450*s,h=1246*s;")
r("X.drawImage(IM.fondo,l,oz-h,w,h);\n","X.drawImage(IM.fondo,mx(l,M0.l/sc-XO,mE),oz-h,w,h);\n")
# finche' il corpo non e' spuntato si vede solo il prato; poi si allunga dalla testa in giu'
r("matta(P,T,altro);X.restore();","if(fase!=='attesa'){if(cresce!==1){const a=P.inc*gr,n=[-6*Math.cos(a)+640*Math.sin(a),-6*Math.sin(a)-640*Math.cos(a)];X.save();X.translate(n[0],n[1]);X.scale(1+(1-cresce)*.25,Math.max(.02,cresce));X.translate(-n[0],-n[1]);matta(P,T,altro);X.restore();}else matta(P,T,altro);if(P.nt){X.save();X.rotate(P.inc*gr);X.translate(10,-704);X.rotate(P.te*gr);X.scale(.6,.6);X.drawImage(opz.testa,-345,-735,820,950);X.restore();}}X.restore();")
r("X.globalAlpha=altro;ombra(","X.globalAlpha=altro*(fase==='attesa'?0:cl(cresce,0,1));ombra(")
# schermi larghi
r("X.setTransform(dp,0,0,dp,0,0);if(","X.setTransform(dp,0,0,dp,XO*dp,0);if(")
s=s.replace("X.fillRect(-20,","X.fillRect(-70,").replace(",430,HH+40)",",530,HH+40)").replace(",430,h+20)",",530,h+20)").replace(",Y0-1,430,4)",",Y0-1,530,4)").replace("X.lineTo(420,t);X.lineTo(420,t+11)","X.lineTo(460,t);X.lineTo(460,t+11)").replace("X.fillRect(42,t+7.500,370,3.500)","X.fillRect(42,t+7.500,420,3.500)").replace("X.rect(px+4,t+4,370,Y0-t-3)","X.rect(px+4,t+4,420,Y0-t-3)").replace("u<420;u+=rx","u<470;u+=rx").replace("X.fillRect(34,t,376,Y0-t)","X.fillRect(34,t,426,Y0-t)").replace("X.fillRect(0,0,390,h);X.fillRect(0,HH-h,390,h)","X.fillRect(-70,0,530,h);X.fillRect(-70,HH-h,530,h)").replace("X.fillRect(-60,-60,510,HH+120)","X.fillRect(-80,-60,550,HH+120)")
s=s.replace("X.fillRect(-40,-40,W+80","X.fillRect(-80,-40,W+160").replace("X.fillRect(-40,oz-1,W+80","X.fillRect(-80,oz-1,W+160").replace("X.moveTo(-40,oz+16*k);X.lineTo(W+40,","X.moveTo(-80,oz+16*k);X.lineTo(W+80,")
r("X.drawImage(IM.fondo,-420,Y0","X.drawImage(IM.fondo,-440,Y0")
# tocchi
r("function calcia(i){if(fase!=='gelo'||i<0)return;","function calcia(i){if(fase!=='gelo'||i<0)return;opz.tasto();$('in').hidden=true;")
r("sel=+b.dataset.i;selT=ora;suono(.3,1.500);","sel=+b.dataset.i;selT=ora;opz.tasto();opz.scelta(R[reg].n,CA[sel]);")
r("if(fase==='ferma'||fase==='corsa'){","if(fase==='nasce'){cresce=1;go('ferma');}if(fase==='ferma'||fase==='corsa'){")
r("$('vo').addEventListener('pointerdown',e=>{","$('vo').addEventListener('pointerdown',e=>{if(fase==='corsa'&&x<GP.x+1500)return;")
r("$('in').onclick=()=>{if(fase!=='scelta'&&fase!=='taglia')return;go('indietro');","$('in').onclick=()=>{opz.tasto();if(fase==='gelo'){$('in').hidden=true;titolo('');opz.esci();return;}if(fase!=='scelta'&&fase!=='taglia')return;go('indietro');")
r("$('ri').onclick=inizia;","")
r("const dt=Math.min(.034,ora?(t-ora)/1000:.016);ora=t;for(let i=0;i<2;i++)passo(dt/2);","const dt=Math.min(.08,ora?(t-ora)/1000:.016),n=Math.max(2,Math.ceil(dt/.009));ora=t;for(let i=0;i<n;i++)passo(dt/n);")
r("disegna();if(!window.__fermo)requestAnimationFrame(giro);}","if(!quieto()||++salta%(fase==='gelo'?2:3)===0)disegna();if(vivo&&!opz.fermo)requestAnimationFrame(giro);}")
# quando non si muove quasi niente si ridisegna meno spesso: il telefono riposa
r("function giro(t){","let salta=0;const quieto=()=>tocco<=0&&sco<.01&&(fase==='gelo'?tk>.6:fase==='scelta'&&!pre&&!nuovo&&attesaAp<=0&&(liv==='cat'?ape===0:ape===1&&tl>1.200)&&ora-selT>320&&ora-squT>320&&Math.hypot(...om)<.02);\nfunction giro(t){")
s=s.replace("const CY=()=>-(HH*.27-ST*.4)/.2;","const Z0=()=>.2*Math.min(1,(HH-ST)/800),CY=()=>-(HH*.27-ST*.4)/Z0();")
r("(M0.oriz/sc+74-HH*.5-ST*.4)/.2;","(M0.oriz/sc+74*Z0()/.2-HH*.5-ST*.4)/Z0();")
r("y:camMenu(),z:.2,","y:camMenu(),z:Z0(),");r("z=.215,p=[","z=1.075*Z0(),p=[");r("cam.z=.215;","cam.z=1.075*Z0();");r("cam.z=mx(.2,.215,q)","cam.z=Z0()*mx(1,1.075,q)")
r("cam.z+=(.2+.012*Math.sin(tk*5)-cam.z)","cam.z+=(Z0()*(1+.06*Math.sin(tk*5))-cam.z)")
i=s.index("function misura(){");j=s.index("dp=Math.min(2,",i)
s=s[:i]+"function misura(){const W=root.clientWidth,H=root.clientHeight;if(!W)return;sc=Math.min(W/390,H/600);HH=Math.round(H/sc);XO=(W/sc-390)/2;ST=opz.alto()/sc;const Q=$('t');Q.style.setProperty('--st',ST+'px');Q.style.height=HH+'px';Q.style.left=XO*sc+'px';Q.style.transform='scale('+sc+')';cv.style.left=-XO+'px';cv.style.width=W/sc+'px';$('vo').style.left=$('vo').style.right=-XO+'px';"+s[j:]
r("cv.width=Math.round(390*dp)","cv.width=Math.round((390+XO*2)*dp)")
r("let tm=0;addEventListener('resize',()=>{clearTimeout(tm);tm=setTimeout(misura,90);});misura();","let tm=0;const rid=()=>{clearTimeout(tm);tm=setTimeout(misura,90);};addEventListener('resize',rid);misura();")
# ---- gironi e squadre
s=s.replace("let selT=0;","let selT=0;\n"+open('squadre.js',encoding='utf8').read())
r("const bordoS=y=>54-84*(y-Y0)/(HH-Y0);","const bordoS=y=>mx(54-84*(y-Y0)/(HH-Y0),-64,ape);")
r("TA.forEach(([a,b],i)=>{if(i<fatto)return;","TA.forEach((_,i)=>{const[a,b]=fas(i),H0=TA[i][1]-TA[i][0],sq=Math.min(1,(b-a)/H0);if(i<fatto||b-a<1.500)return;")
r("X.fillStyle=i===sel?TE:i%2?'#496b45':'#628659';","X.fillStyle=i===sel?mis(TE,i%2?'#4d7049':'#5c8054',ape):i%2?'#496b45':'#628659';")
r("if(i===sel){X.fillStyle='#97442a';","if(i===sel&&ape<.3){X.fillStyle='#97442a';")
i=s.index("  const k=20+i*.95+(i?0:3),m=(a+b)/2");j=s.index("X.restore();});",i)
q=s[i:j]
q=q.replace("(a+b)/2","(a+Bs)/2").replace("Math.min(b-6,","Math.min(Bs-6,").replace("(b-a)/50","(Bs-a)/50").replace("const nome=CA[i].toUpperCase()","const nome=CA[i].toUpperCase()+(i===sel&&gir>=0&&(liv==='squ'||nuovo==='squ')?' · '+'ABCDEFGHI'[gir]:'')").replace("  const k=20+i*.95+(i?0:3)","  const Bs=i===sel?a+mx(H0,54,ape):b;if(sq<1){X.translate(0,(a+b)/2);X.scale(1,sq);X.translate(0,-(a+b)/2);}\n  const k=mx(20+i*.95+(i?0:3),25,i===sel?ape:0)")
q=q.replace("Math.min(1,(Bs-a)/50)","Math.min(1,(i===sel?Bs-a:H0)/50)").replace("(a+Bs)/2+pw*alt","(a+Bs)/2+pw*alt")
s=s[:i]+q+s[j:]
r(" X.fillStyle='rgba(20,44,24,.28)';" ,"",0) if 0 else None
r(" // il pallone: arriva da vicino"," if(fase==='scelta')dentro();\n // il pallone: arriva da vicino")
r(" else if(fase==='scelta')gira(dt);"," else if(fase==='scelta'){gira(dt);livelli(dt);}")
r("taglio=0;reg=sel=-1;al=PI;bott();","taglio=0;reg=sel=-1;liv='cat';nuovo='';ape=ap0=apV=0;apt=9;gir=squ=-1;attesaAp=0;al=PI;bott();")
r("sel=+b.dataset.i;selT=ora;opz.tasto();opz.scelta(R[reg].n,CA[sel]);","if(nuovo||attesaAp>0)return;const n=+b.dataset.i;opz.tasto();if(liv==='cat'){sel=n;selT=ora;attesaAp=.3;}else if(liv==='gir'){gir=n;squT=ora;livello('squ');us=.3;}else{squ=n;squT=ora;}opz.scelta(R[reg].n,CA[sel],gir<0?'':'ABCDEFGHI'[gir],squ<0?'':SQ[squ]);")
i=s.index("function bott(){");j=s.index("const p=$('pa');",i)
s=s[:i]+"""function bott(){const on=fase==='scelta'&&!nuovo&&attesaAp<=0,C=$('ca'),L=!on?[]:liv==='cat'?TA.map(([a,b],i)=>[CA[i],0,a,390,b-a]):(liv==='gir'?postiG():postiS()).map((p,i)=>[liv==='gir'?'Girone '+'ABCDEFGHI'[i]:SQ[i],p.x,p.y,p.w,p.h]);C.innerHTML=L.map((l,i)=>'<button class="r" data-i="'+i+'" aria-label="'+l[0]+'" style="right:auto;left:'+l[1]+'px;top:'+l[2]+'px;width:'+l[3]+'px;height:'+l[4]+'px"></button>').join('');"""+s[j:]
r("const p=$('pa');p.hidden=!on;","const p=$('pa');p.hidden=fase!=='scelta';")
r("if(fase!=='scelta'&&fase!=='taglia')return;go('indietro');","if(fase!=='scelta'&&fase!=='taglia')return;if(nuovo||attesaAp>0)return;if(liv==='squ'){livello(nG()?'gir':'cat');return;}if(liv==='gir'){livello('cat');return;}go('indietro');")
s=s.replace("get fase(){return fase;},prova:{","get fase(){return fase;},prova:{get liv(){return nuovo?'':liv;},")
i=s.index("Promise.all([");s=s[:i]+"""const pronta=Promise.all([carica('fondo',D.fondo),carica('para',D.calze.para),...Object.keys(D.calze).filter(k=>/^[vl]\\d$/.test(k)).map(k=>carica(k,D.calze[k]))]).then(()=>{pronto=true;});
const chiudi=()=>{vivo=false;clearTimeout(tm);removeEventListener('resize',rid);root.remove();};
return{pronta,avvia(){parti();if(calmo)scena();disegna();if(!opz.fermo)requestAnimationFrame(giro);},testa,nasci,chiudi,get fase(){return fase;},prova:{get liv(){return nuovo?'':liv;},calcia,quale,R,get tk(){return tk;},centri:()=>PUN.map((L,i)=>{if(i===iS)return pallaP();if(i===iP)return paraP();const c=D.cen[i],p=Sq(c[0],c[1]);return[sx(x+p[0]),sy(hy+p[1])];}),dove:(u,v)=>{const r=$('t').getBoundingClientRect();return[r.left+u*sc,r.top+v*sc];},pas(n){for(let i=0;i<n;i++){ora+=1000/60;passo(1/120);passo(1/120);}disegna();}}};"""
exec(open('montac.py').read().split("js=open('corsa.js')")[0]);O.pop('testa');O.pop('z')
h=open('corsa.html',encoding='utf8').read();css=re.search(r'<style>(.*?)</style>',h,re.S)[1];html=re.search(r'</style>\s*<div id="f">(<div id="t">.*?</div>)</div>\s*<script>',h,re.S)[1];html=re.sub(r'<button class="b" id="ri".*?</button>','',html,flags=re.S)
for k in set(re.findall(r'id="(\w+)"',html)):html=html.replace(f'id="{k}"',f'data-z="{k}"');css=re.sub(rf'#{k}\b(?=[ {{,.:\[])',f'[data-z={k}]',css)
out=[]
for m in re.finditer(r'([^{}]+)\{([^}]*)\}',css):
    q=m[1].strip()
    if q.startswith((':root','html','body','#')):continue
    out.append(','.join('.zlc '+a.strip() for a in q.split(','))+'{'+m[2]+'}')
css='.zlc{position:absolute;inset:0;overflow:hidden;color:#fff6e2;font:400 16px/1.2 Anton,Impact,sans-serif;user-select:none;-webkit-user-select:none}.zlc *{box-sizing:border-box;-webkit-tap-highlight-color:transparent}\n'+'\n'.join(out)
css=css.replace('width:390px;transform-origin:0 0;overflow:hidden','width:390px;transform-origin:0 0')
t="window.ZLOCURA=(root,opz)=>{const s0=document.createElement('style');s0.textContent="+json.dumps(css)+";root.className='zlc';root.innerHTML="+json.dumps(html)+";root.prepend(s0);\nconst D=ZLDATI;\n"+pal+"\n"+s+"\n};\nconst ZLDATI="+json.dumps(O)+";\n"
open('../g102/pub/locura.js','w',encoding='utf8').write(t);print('locura.js',len(t))
