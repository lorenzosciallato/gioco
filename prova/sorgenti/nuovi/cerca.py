import json,subprocess,urllib.parse,time,os,sys
from PIL import Image,ImageDraw
UA='SerieZ-game/1.0 (https://github.com/lorenzosciallato/gioco)'
Q=dict(carso='Carso triestino landolina OR altopiano panorama|Trieste Carso Costiera|Duino castello scogliera',collio='Collio vigneti panorama|Collio Goriziano vineyards',aosta="Castello di Fénis panorama|Castel Savoia OR Fénis Valle d'Aosta montagne",risaie='risaie allagate Vercelli Monte Rosa|risaia vercellese cascina',
valtellina='Valtellina terrazzamenti vigneti|Valtellina vineyards terraces',prosecco='Valdobbiadene colline vigneti panorama|Conegliano Valdobbiadene hills',riviera='Cesenatico porto canale|Rimini spiaggia ombrelloni panorama',bologna='San Luca Bologna colle santuario panorama|Santuario Madonna di San Luca colli bolognesi',
crete='Crete senesi Asciano cipressi|Crete Senesi landscape',apuane='Alpi Apuane cave marmo Carrara panorama|Carrara marble quarries mountains',umbria='Assisi panorama Subasio|Trevi Umbria panorama uliveti',agro="Parco degli Acquedotti Roma|Aqua Claudia parco acquedotti",
molise='Molise colline panorama paese|Pietracupa OR Frosolone OR Trivento panorama',gargano='Vieste faraglione Pizzomunno|Vieste panorama scogliera',tavoliere='Tavoliere delle Puglie campi grano|Tavoliere masseria grano',cilento='Cilento costa panorama Palinuro|Castellabate panorama mare',
matera='Matera Sassi panorama|Sassi di Matera view',stretto='Stretto di Messina panorama Scilla|Scilla Calabria panorama',ciociaria='Ciociaria panorama paese collina|Alatri OR Arpino panorama',sicilia='Enna campi grano colline Sicilia interna|Sicily wheat hills interior',
saline='Saline Trapani mulino|Marsala saline mulini',modica='Ragusa Ibla panorama|Modica panorama',gallura='Gallura graniti paesaggio|Gallura rocce granito sughere',nuraghe='Nuraghe paesaggio pascolo Sardegna|Nuraghe Losa OR Santu Antine panorama',
u_bologna='Bologna portici case via facciate|Bologna Via Santo Stefano portici',u_genova='Genova Boccadasse case|Camogli case facciate|Genova case centro storico facciate',u_bari='Bari vecchia case bianche|Bari Vecchia vicolo case',u_cagliari='Cagliari Castello case colorate|Cagliari quartiere Villanova OR Stampace case')
os.makedirs('nuovi/cand',exist_ok=True)
def api(q):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=8,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=640))
    for a in range(8):
        r=subprocess.run(['curl','-sS','-m','25','-A',UA,u],capture_output=True,text=True).stdout
        try:
            j=json.loads(r)
            if 'error' not in j:return j.get('query',{}).get('pages',{})
        except Exception:pass
        time.sleep(3+a*2)
    return {}
I=json.load(open('nuovi/cand/i.json')) if os.path.exists('nuovi/cand/i.json') else {}
for k,q in Q.items():
    if len(sys.argv)>1 and k not in sys.argv[1:]:continue
    if len(I.get(k,[]))>=3 and len(sys.argv)==1:continue
    L=I[k]=[]
    for x in q.split('|'):
        P=sorted(api(x).values(),key=lambda p:p.get('index',9))
        for p in P:
            i=p['imageinfo'][0]
            if i['width']>=1000 and 1.2<i['width']/i['height']<3.4 and i['thumburl'] not in [a[0] for a in L] and len(L)<6:L.append([i['thumburl'],p['title']])
        time.sleep(1)
    N=[]
    for n,(u,t) in enumerate(L):
        o=f'nuovi/cand/{k}_{n}.jpg'
        for a in range(4):
            r=subprocess.run(['curl','-sS','-m','25','-A',UA,'-o',o,'-w','%{http_code}',u],capture_output=True,text=True).stdout
            if r=='200':break
            time.sleep(4+a*4)
        N.append(r);time.sleep(.6)
    print(k,N,flush=True);json.dump(I,open('nuovi/cand/i.json','w'))
