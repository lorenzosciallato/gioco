import hashlib,subprocess,urllib.parse,os,time
from PIL import Image
F=dict(laguna="Burano Venice 4.jpg",delta="Valli di Comacchio - Casone Serilla 170815.jpg",garda="Lago di Garda Malcesine Panorama 001.JPG",sibillini="Monti Sibillini da Smerillo.jpg",
trasimeno="Castiglione del Lago (37).jpg",maremma="Maremma Coast-Toskana-Italy.jpg",calanchi="Panorama di Civita di Bagnoregio (VT) - agosto 2019.jpg",vesuvio="Napoli vista dall'alto. 0009.jpg",
costiera="Amalfi Coast, Italy Panoramic.jpg",lucania="CRACO VECCHIO PANORAMA DSC 0403.jpg",trulli="Valle d'Itria Locorotondo.jpg",salento="Torre Sant'Andrea.jpg",
sila="Lago cecita.jpg",tufo="01665 ITA Tuscany Pitigliano S from viewpoint V-P.jpg",
istanbul="Istanbul Atatürk Olympic Stadium 1.jpg",leicester="Leicester City Skyline - geograph.org.uk - 514032.jpg",sanmarino="Passo delle Streghe - Monte Titano - San Marino - GT 05 - 2024 04 30.jpg",coffs="Coffs Harbour Jetty - panoramio.jpg",
crotone="Crotone, Calabria, Italy. Castello di Carlo V. - panoramio.jpg",torino="Gabinio.Le Alpi Da Superga. Torino-Panorama Dal Cupolino Della Basilica Di Superga Con Le Alpi Sullo Sfondo 22A11.jpg",castel="Castel di Sangro, Panoramica.jpg",londra="Hoxton skyline - geograph.org.uk - 870312.jpg",
udine="Udine - Castello di Udine - 202209132336.jpeg",catania="Etna, Catania (Italy).jpg",amsterdam="Skyline Amsterdam Zuidas.jpg",firenze="Fiesole, panorama (01).jpg")
for k,n in F.items():
    o=f'nuovi/foto/{k}.jpg'
    if os.path.exists(o) and os.path.getsize(o)>9000:continue
    u=n.replace(' ','_');m=hashlib.md5(u.encode()).hexdigest();q=urllib.parse.quote(u);b=f'https://upload.wikimedia.org/wikipedia/commons'
    for x in (f'{b}/thumb/{m[0]}/{m[:2]}/{q}/960px-{q}',f'{b}/{m[0]}/{m[:2]}/{q}'):
        r=subprocess.run(['curl','-sS','-m','25','-A','SerieZ-game/1.0 (reference photos)','-o',o,'-w','%{http_code}',x],capture_output=True,text=True).stdout
        if r=='200':break
    print(k,r,end=' ');time.sleep(6 if r=="200" else 14)
T=dict(h='laguna delta garda sibillini',i='trasimeno maremma calanchi vesuvio',l='costiera lucania trulli salento',m='sila tufo',n='istanbul leicester sanmarino coffs',o='crotone torino castel londra',p='udine catania amsterdam firenze')
Z=Image.new('RGB',(7*230,408))
for j,(t,L) in enumerate(T.items()):
    S=Image.new('RGB',(1080,1920),(255,255,255))
    for i,k in enumerate(L.split()):
        try:a=Image.open(f'nuovi/foto/{k}.jpg').convert('RGB')
        except Exception as e:print('manca',k);continue
        s=max(1080/a.width,470/a.height);a=a.resize((int(a.width*s)+1,int(a.height*s)+1));x=(a.width-1080)//2;y=max(0,(a.height-470)//3);S.paste(a.crop((x,y,x+1080,y+470)),(0,i*480+5))
    S.save(f'nuovi/foto_{t}.jpg',quality=88);Z.paste(S.resize((228,405)),(j*230,0))
Z.save('cat/o.png')
