import hashlib,subprocess,urllib.parse,os,time
F=dict(carso="Castello di Miramare (Trieste) (7).jpg|Castello di Miramare - Trieste 14.jpg",collio="Frioul-Vénétie-Julienne banner.jpg",aosta="Castello di Fenis in Valle d'Aosta.jpg|Fenis, il castello.jpg",risaie="RisaieVercellesi Panorama2.jpg|Vercelli risaie.jpg",
valtellina="Valtellina banner.jpg|Panorama sondrio.jpg",prosecco="Hillside View of Valdobbiadene.jpg|Pentagono del Cartizze 01.jpg",riviera="Beach of Rimini (14-07-2012).jpg|Riviera romagnola banner.jpg",bologna="Bologna - Santuario della Madonna di San Luca.jpg|Santuario della Madonna di San Luca - Bologna.jpg",
crete="Crete senesi - Asciano (Siena).jpg|Crete Senesi da Asciano.jpg",apuane="Carrara - Cave di marmo.JPG|La cava di marmo di carrara - panoramio.jpg",umbria="Assisi panorama.jpg|Il Monte Subasio sopra Assisi.jpg",agro="Roma Parco degli Acquedotti.jpg|Roma - acquedotto Claudio - 202109301444.jpg",
ciociaria="Arpino panorama.jpg|Alatri panorama da Civita.jpg",gargano="Pizzomunno (Vieste).jpg|Vieste16.jpg",tavoliere="Puglia - particolare del Tavoliere.JPG",cilento="Santa Maria di Castellabate (panorama).jpg|Cilento-Coast.JPG",
matera="Panoramica sui Sassi di Matera.jpg|Matera banner.jpg",stretto="Castello Ruffo di Scilla, Italy.jpg|Scilla (RC) - la chjanalèa e il castello.jpg",sicilia="Sicily-landscape.jpg|Calascibetta (1356823894).jpg",saline="Saline di Trapani - Mulino.jpg|Saline di trapani.jpg",
ragusa="Panorama Ragusa Ibla.JPG|Ragusa Ibla, Sicily.jpg",gallura="Gallura, Sardinia July 2016 (5).JPG|Tempio Pausania - SS 133 (01).JPG",nuraghe="Nuraghe Losa.jpg|Nuraghe Santu Antine.jpg",
u_genova="Boccadasse Genova Liguria.jpg|Boccadasse, Genova, Italia, 4.jpg",u_cagliari="Castello (Cagliari).jpg",u_bari="Appuntamento al n.16 di Piazza Mercantile a Bari vecchia.jpg|449 Piazza Mercantile (Bari), Colonna della Giustizia, al fons el Palazzo della Dogana.jpg")
UA='SerieZ-game/1.0 (https://github.com/lorenzosciallato/gioco)'
for g in range(6):
    man=0
    for k,L in F.items():
        for i,n in enumerate(L.split('|')):
            o=f'nuovi/foto/{k}{i}.jpg'
            if os.path.exists(o) and os.path.getsize(o)>9000:continue
            u=n.replace(' ','_');m=hashlib.md5(u.encode()).hexdigest();q=urllib.parse.quote(u)
            r=subprocess.run(['curl','-sS','-m','25','-A',UA,'-o',o,'-w','%{http_code}',f'https://upload.wikimedia.org/wikipedia/commons/thumb/{m[0]}/{m[:2]}/{q}/960px-{q}'],capture_output=True,text=True).stdout
            if r=='404' or r=='400':r=subprocess.run(['curl','-sS','-m','25','-A',UA,'-o',o,'-w','%{http_code}',f'https://upload.wikimedia.org/wikipedia/commons/{m[0]}/{m[:2]}/{q}'],capture_output=True,text=True).stdout
            print(g,k,i,r,flush=True);man+=r!='200';time.sleep(5 if r=='200' else 12)
    if not man:break
print('FINE',flush=True)
