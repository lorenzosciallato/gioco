import subprocess,hashlib,urllib.parse,time,os
F=dict(u_torino="Torino, via Villar, le Case Popolari (Fab18 set16).jpg",u_genova="Palazzi del quartiere del Carmine a Genova, dicembre 2012.jpg",u_palermo="Building in the Ballarò market area, Palermo, Sicily, Italy.jpg",u_catania="Palazzo San Giuliano, Catania 2024.jpg")
for giro in range(9):
    for k,n in F.items():
        o=f'nuovi/foto/{k}.jpg'
        if os.path.exists(o) and os.path.getsize(o)>9000:continue
        u=n.replace(' ','_');m=hashlib.md5(u.encode()).hexdigest();q=urllib.parse.quote(u)
        print(k,subprocess.run(['curl','-sS','-m','20','-A','SerieZ-game/1.0 (reference photos)','-o',o,'-w','%{http_code}',f'https://upload.wikimedia.org/wikipedia/commons/thumb/{m[0]}/{m[:2]}/{q}/960px-{q}'],capture_output=True,text=True).stdout,flush=True);time.sleep(11)
