# trasforma una pagina minigioco in un pezzo che il gioco carica quando serve
import re,sys
def modulo(src,nome,dst):
    s=open(src,encoding='utf8').read()
    css=re.search(r'<style>(.*?)</style>',s,re.S)[1];js=re.search(r'<script>(.*)</script>',s,re.S)[1];html=re.search(r'</style>\s*(<div id="st">.*?</div></div>)',s,re.S)[1]
    ids=set(re.findall(r'id="(\w+)"',html))
    for i in ids:html=html.replace(f'id="{i}"',f'data-z="{i}"');css=re.sub(rf'#{i}\b',f'[data-z={i}]',css)
    css=re.sub(r'html,body\{[^}]*\}\n?','',css);css=re.sub(r':root\{(--|color-scheme:light;)','.zmini{',css) if False else css.replace(':root{color-scheme:light;','.zmini{')
    out=[];d=0;buf=''
    for ch in css: # ogni regola vale solo dentro al minigioco
        buf+=ch
        if ch=='{':d+=1
        if ch=='}':
            d-=1
            if d==0:
                r=buf.strip();buf=''
                if r.startswith('@keyframes') or r.startswith('.zmini') or r.startswith('@font'):out.append(r)
                else:
                    a,b=r.split('{',1);out.append(','.join('.zmini '+q.strip() for q in a.split(','))+'{'+b)
    css='\n'.join(out)
    n=css.count('position:fixed;inset:0;margin:0 auto;max-width:64vh');assert n==1;css=css.replace('position:fixed;inset:0;margin:0 auto;max-width:64vh','position:absolute;inset:0')
    js=js.strip();assert js[0]=='{' and js[-1]=='}';js=js[1:-1]
    js=js.replace("const $=i=>document.getElementById(i)","const $=i=>root.querySelector('[data-z=\"'+i+'\"]')")
    js=re.sub(r'(?<![.\w])addEventListener\(','AL(window,',js);js=js.replace('document.addEventListener(','AL(document,')
    js=re.sub(r'window\.__g=\{','const __g={',js);js=js.replace('__g.fermo','fermo_()') 
    js=js.replace("requestAnimationFrame(giro);}","if(vivo)requestAnimationFrame(giro);}",1)
    assert "if(vivo)" in js
    pre="""const s0=document.createElement('style');s0.textContent=CSS;root.className='zmini';root.innerHTML=HTML;root.prepend(s0);let vivo=true,ZGU=null;const ZVV=[],taglia=new AbortController(),AL=(w,t,f,o)=>w.addEventListener(t,f,Object.assign({signal:taglia.signal},typeof o==='object'?o:{capture:!!o})),fermo_=()=>false;
const chiudi=()=>{if(!vivo)return;vivo=false;taglia.abort();if(A&&!opz.ctx)try{A.close();}catch(e){}else if(A&&opz.ctx){const g=ZGU;setTimeout(()=>{for(const n of ZVV)try{n.stop();}catch(e){}if(g)g.disconnect();},60);}opz.esci&&opz.esci();};
"""
    js=js.replace("carica.then(()=>{","carica.then(()=>{if(!vivo)return;const es=$('es');es.hidden=false;es.addEventListener('click',chiudi);opz.pronto&&opz.pronto();",1)
    if 'colpi=0;mj=0;mg=0' in js:js=js.replace("attesa();scenario();fiorisci();","attesa();scenario();fiorisci();dire('');audio();stato='rincorsa';Ti=0;mj=.55;if(opz.da){PON=opz.da(H);RIN=1.6;}",1);assert "stato='rincorsa';Ti=0;" in js
    if 'function film(){' in js:
        n=js.count('prepara();attesa();');assert n==1;js=js.replace('prepara();attesa();',"prepara();attesa();dire('');audio();if(opz.da){const v=opz.da(H);DA={z:v.k/k,y:BASSO-(H/2+v.d)/v.k};C.z=DA.z;C.y=DA.y;}film();")
    assert len(re.findall(r'A=new \(window\.AudioContext\|\|window\.webkitAudioContext\)\(\)',js))==1
    js=re.sub(r'A=new \(window\.AudioContext\|\|window\.webkitAudioContext\)\(\)','A=opz.ctx||new (window.AudioContext||window.webkitAudioContext)()',js)
    js=js.replace("ug.connect(A.destination);","{const gv=A.createGain();gv.gain.value=opz.vol?opz.vol():1;ug.connect(gv).connect(opz.uscita||A.destination);ZGU=gv;}")
    js=js.replace("ug.connect(A.destination);","{const gv=A.createGain();gv.gain.value=opz.vol?opz.vol():1;ug.connect(gv).connect(A.destination);}")
    js=js.replace("mot={o,o2,g};","mot={o,o2,g};ZVV.push(o,o2);").replace("cupo={g,o};","cupo={g,o};ZVV.push(...o);")
    o="window."+nome+"=(root,opz)=>{opz=opz||{};const HTML="+repr_js(html)+",CSS="+repr_js(css)+";\n"+pre+js+"\nreturn {chiudi,prova:__g};};\n"
    open(dst,'w',encoding='utf8').write(o);return len(o),sorted(ids)
import json
repr_js=lambda x:json.dumps(x,ensure_ascii=False)
if __name__=='__main__':print(modulo(*sys.argv[1:4]))
