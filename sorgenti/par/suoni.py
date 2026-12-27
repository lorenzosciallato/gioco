from playwright.sync_api import sync_playwright
import sys,json
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for cat in ['Terza Categoria','Eccellenza','Serie D','Serie A']:
        pg=b.new_page(viewport={'width':390,'height':844});e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));pg.on('console',lambda m:m.type=='error' and 'fonts' not in m.text and 'ERR_' not in m.text and e.append(m.text[:200]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
        pg.add_init_script("""window.LOG=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(t,d){LOG.push([+(this.buffer.duration).toFixed(2),+(t-this.context.currentTime).toFixed(2),+(d||0).toFixed(2)]);return o.apply(this,arguments)};""")
        pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
        ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(2600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';CAR.cap=1;cpEntra(CAR,g,home,home?g.a:g.h);return 0})()")
        pg.wait_for_timeout(1500);ev(f"CATEGORIA='{cat}';0");pg.wait_for_timeout(3000);print(cat,ev("ZTIFO.stato"),ev("SND.ctx.state"))
        ev("LOG.length=0;sfx('fischio');MATCH.started=true;MATCH.away=false;MATCH.hold=99;0")
        for esito in ['gol','fuori','parato','palo']:
            ev("LOG.length=0;MATCH.hold=99;st='comm';res=null;newMoment('A',false);st='aim';0");pg.wait_for_timeout(500)
            ev("(()=>{aim={sx:0,sy:0,cx:0,cy:0,power:.85,ang:Math.atan2(-M.ball.y,GX-M.ball.x),dPow:.8,dAng:null,maxed:false,active:false};M.cat='Conclusioni';M.pressing=false;startStrike();return 0})()");pg.wait_for_timeout(900);a=ev("ZTIFO.stato.st0+' '+ZTIFO.stato.sw")
            ev("(()=>{M.defs.length=0;strike.hit={u:0,v:.1,px:0,py:0,t:.4};st='hit';doKick(0,.1,false);const q='%s';if(q==='gol'){M.keeper.x=GX+30;}else if(q==='fuori')M.ball.vx+=9*Math.sign(M.ball.x-GX||1)+ (M.ball.x>GX?14:-14);else if(q==='parato'){M.ball.y=M.keeper.y+.4;M.ball.x=M.keeper.x;M.weakShot=true;}else{M.keeper.x=GX+30;const t=M.ball.y/-M.ball.vy;M.ball.curve=0;M.ball.vx=(GX+POST-M.ball.x)/t;}return 0})()"%esito);pg.wait_for_timeout(2300)
            print('  ',esito,a,'->',ev("st+' '+(res&&(res.sub||res.kind))"),pg.evaluate('JSON.stringify(LOG)'));ev("LOG.length=0;res=res||{kind:'fail',t:0};backToComm();0");pg.wait_for_timeout(150)
        ev("LOG.length=0;score.a++;MATCH.hold=99;addLine('GOL!','a',null,true);0");pg.wait_for_timeout(500);print('   subito',pg.evaluate('JSON.stringify(LOG)'))
        ev("LOG.length=0;carHome();0");pg.wait_for_timeout(1500);print('   fuori partita',ev("ZTIFO.stato"),e);pg.close()
