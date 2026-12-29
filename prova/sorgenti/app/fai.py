# monta la cartella del sito-app: il gioco + icona + foglietto delle impronte
import json,os,shutil,hashlib,sys
W='/home/claude/sz/';D=sys.argv[1].rstrip('/')+'/';os.makedirs(D,exist_ok=True)
U=json.load(open(W+'cat/usati.json'));s=open(W+'pub/index.html',encoding='utf8').read()
T='<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icona-192.png"><link rel="apple-touch-icon" href="icona-180.png"><meta name="theme-color" content="#7d9c70"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Serie Z"><script>if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).catch(()=>{});</script>'
i=s.index('</head>');s=s[:i]+T+s[i:]
open(D+'index.html','w',encoding='utf8').write(s)
for n in U:shutil.copyfile(W+'pub/'+n,D+n)
A=['icona-180.png','icona-192.png','icona-512.png','icona-tonda-512.png','manifest.webmanifest']
for n in A+['sw.js']:shutil.copyfile(W+'app/'+n,D+n)
open(D+'.nojekyll','w').close()
V={n:hashlib.md5(open(D+n,'rb').read()).hexdigest()[:10] for n in ['index.html']+U+A};json.dump(V,open(D+'versione.json','w'),separators=(',',':'));print('sito',len(V),'file',round(sum(os.path.getsize(D+n) for n in V)/1e6,1),'MB')
