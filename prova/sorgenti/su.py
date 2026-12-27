# carica file su Canva usando gli indirizzi di caricamento ricevuti in questo registro e non ancora usati
import re,subprocess,sys,json,os
t=open(open('tmp/trascritto.txt').read().strip()).read()
U=[];[U.append(u) for u in re.findall(r'https://www\.canva\.com/_blob/upload/ingress/upload/file/agent-tool\?_sat=[\w.\-]+',t) if u not in U]
us=json.load(open('tmp/usati.json')) if os.path.exists('tmp/usati.json') else []
ids=json.load(open('tmp/ids.json')) if os.path.exists('tmp/ids.json') else {}
L=[u for u in U if u not in us]
for f in sys.argv[1:]:
    u=L.pop(0);us.append(u);r=subprocess.run(['curl','-sS','-m','90','-X','POST','-H','Content-Type: application/octet-stream','--data-binary','@'+f,u],capture_output=True,text=True).stdout;k=os.path.basename(f).rsplit('.',1)[0]
    try:ids[k]=json.loads(r)['mediaId'];print(k,ids[k])
    except Exception:print('ERR',f,r[:300])
json.dump(us,open('tmp/usati.json','w'));json.dump(ids,open('tmp/ids.json','w'));print('liberi',len(L))
