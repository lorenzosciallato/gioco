from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);e=[];pg.on('pageerror',lambda x:e.append(str(x)[:300]));ev=lambda q:pg.evaluate('(c)=>window.__ev(c)',q)
    pg.goto('http://localhost:8133/dbg.html');pg.wait_for_timeout(1500);pg.locator('#zTap').click();pg.wait_for_timeout(8500);pg.locator('#mCar').click();pg.wait_for_timeout(1000)
    ev("carNew('Mario','Rossi');CAR.club='FIASTRA';carSeason();carSave();zPro(zFix(CAR));0");ev("carHome()");pg.wait_for_timeout(600);ev("carPreMatch()");pg.wait_for_timeout(300);ev("(()=>{const g=carMyGame(),mine=cpMe(),home=g.h===mine;CAR.status='titolare';CAR.cap=1;cpEntra(CAR,g,home,home?g.a:g.h);return 0})()");pg.wait_for_timeout(3000)
    ev("MATCH.started=true;newMoment('A',false);while(!M.mates.some(m=>{const x=wx(m.x),y=wy(m.y);return x>130&&x<300&&y>200&&y<600&&m.y>6}))newMoment('A',false);st='aim';M.presser=null;0");pg.wait_for_timeout(500)
    q=ev("(()=>{const m=M.mates.find(m=>{const x=wx(m.x),y=wy(m.y);return x>130&&x<300&&y>200&&y<600&&m.y>6});return [wx(m.x),wy(m.y)-S]})()");n=0
    def sh():
        global n;pg.screenshot(path=f'par/n{n}.png');n+=1
    x,y=q;d=-1 if x>195 else 1
    sh();pg.mouse.move(x,y);pg.mouse.down();pg.mouse.move(x+d*30,y-20,steps=4);pg.mouse.move(x+d*95,y-55,steps=6);pg.wait_for_timeout(150);sh();pg.mouse.up();pg.wait_for_timeout(1500);sh()
    pg.mouse.move(195,650);pg.mouse.down();pg.mouse.move(195,700,steps=4);pg.mouse.move(150,760,steps=6);pg.wait_for_timeout(400);sh();print('mira',ev("[aim.power,aim.far,aim.ann]"));pg.mouse.move(192,655,steps=8);pg.wait_for_timeout(400);sh();print('dentro',ev("[aim.power,aim.far,aim.ann]"));pg.mouse.up();pg.wait_for_timeout(200);print('annullato',ev("[st,aim]"))
    pg.mouse.move(195,650);pg.mouse.down();pg.mouse.move(150,760,steps=8);pg.wait_for_timeout(200);pg.mouse.up();pg.wait_for_timeout(200);print('tiro vero',ev("st"));print(e)
o=Image.new('RGB',(5*390,844));[o.paste(Image.open(f'par/n{i}.png').resize((390,844)),(i*390,0)) for i in range(5)];o.save('par/ann.png')
