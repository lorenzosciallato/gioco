# costruisce i file suoni*.js coi suoni approvati (S/el4). Da lanciare in S/alt4: python3 sb/banchi.py
import sys,os;sys.path.insert(0,'sb')
from lib import *
def bordi(x,a=.004,b=.35):
    x=x.copy();n=max(2,int(a*S));m=min(int(b*S),len(x)//2);x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=(np.cos(np.linspace(0,np.pi,m))*.5+.5)[:,None];return x
def attacco(x,s=.02,pre=.004):
    m=abs(x).max(1);i=np.argmax(m>s*m.max());return x[max(0,i-int(pre*S)):]
def finisci(x,s=.0012):         # via il silenzio in coda
    m=abs(x).max(1);i=len(m)-np.argmax(m[::-1]>s*m.max());return x[:min(len(x),i+int(.05*S))]
def porta(x,M,p=.89,f=mmax):    # porta alla sonorita' voluta senza mai superare il tetto
    for _ in range(3):x=x*db(M-f(x));x=limite(x,p) if tp(x)>p else x
    return x
def colpo(k,M,d=1.4,b=.35):return bordi(porta(finisci(attacco(L(k)))[:int(d*S)],M),.001,b)
def uno(k,M,d=99,a=.006,b=.6,s=.02):return bordi(porta(finisci(attacco(L(k),s))[:int(d*S)],M),a,b)
def anello(k,M,c=1.0,p=.89):    # due giri dello stesso suono, il secondo a specchio e spostato, incrociati: la ripetizione non si sente. margine .15 per l'engine
    A=L(k);n=len(A);q=int(c*S);C=np.roll(A[:,::-1],-int(.43*n),0);j=abs(A[0]-A[-1]).mean()/abs(np.diff(A,axis=0)).mean();r=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
    if j>3 or abs(r(A[:4410])-r(A[-4410:]))>3:C=A[:,::-1]           # il giro non si chiude pulito: niente spostamento, la giunta resta nascosta sotto l'incrocio
    s,t=np.sin(np.linspace(0,np.pi/2,q))[:,None],np.cos(np.linspace(0,np.pi/2,q))[:,None];T=2*(n-q);y=np.zeros((T,2))
    for i,x in enumerate((A,C)):
        x=x.copy();x[:q]*=s;x[-q:]*=t;o=i*(n-q);w=np.arange(o,o+n)%T;y[w]+=x
    D=round(T/S);assert abs(T/S-D)<.002,(k,T/S);y=y[:D*S];y=porta(np.concatenate([y]*2),M,p,media)[:D*S];m=int(.15*S);return np.concatenate([y[-m:],y,y[:m]])
def mp3(x,kb,rate=44100):
    os.makedirs('sb/t',exist_ok=True);x=np.asarray(x);mo=np.sqrt(((x[:,0]-x[:,1])**2).mean()/((x.sum(1)**2).mean()+1e-15))<.08;wavfile.write('sb/t/a.wav',S,((x.mean(1,keepdims=True) if mo else x).clip(-1,1)*32767).astype('i2'))
    if mo:kb=64 if kb<112 else 80;x=np.repeat(x.mean(1,keepdims=True),2,1)
    subprocess.run(f'ffmpeg -v error -y -i sb/t/a.wav -ar {rate} -c:a libmp3lame -b:a {kb}k {"" if mo else "-joint_stereo 1"} -map_metadata -1 sb/t/a.mp3',shell=1,check=1);return open('sb/t/a.mp3','rb').read()
TOT={}
def banco(nome,D,kb=96):
    R={}
    for k,x in D.items():
        q=kb
        if isinstance(x,tuple):x,q=x
        R[k]=x if isinstance(x,str) else base64.b64encode(mp3(x,q)).decode()
    f=f'g102/pub/suoni{nome}.js';open(f,'w').write('(window.ZSTAD=window.ZSTAD||{})["%s"]='%(nome or 'comuni')+json.dumps(R,separators=(',',':'))+';');TOT[nome]=os.path.getsize(f);print('suoni'+nome,TOT[nome]//1024,'KB',{k:len(v)//1024 for k,v in R.items()},flush=True)
soli=sys.argv[1:]
def fa(n):return not soli or n in soli
if fa('comuni'):
    v=banca('../g102/pub/suoni.js')
    banco('',{'c1':colpo('calcio1_0',-13.5,.9),'c2':colpo('calcio2_0',-12.5,1.1),'tc':colpo('tocco_1',-18,.8),'te':colpo('testa_3',-16,.9),'re':colpo('rete_0',-15,1.9,.5),'pa1':colpo('palo_1',-10.5,1.9,.6),'pa2':colpo('palo_2',-10.5,1.9,.6),'gu':colpo('guanto_3',-14,1),**{k:v[k] for k in('bum1','bum2','bum3')}})
if fa('cuo'):banco('cuo',{'c1':colpo('cuoio1_1',-14.5,1.1),'tc':colpo('cuoio2_1',-18,1)})
for n,v1 in(('N',0),('P',1),('M',0),('V',0),('A',2)):
    if fa('f'+n):banco('f'+n,{'uno':uno(f'fs{n}1_{v1}',-12.5 if n=='P' else -11.5,2.6,b=.7),'tre':uno(f'fs{n}3_c',-12.5 if n=='P' else -11.5,b=.5)})
if fa('0'):banco('0',{'fondo':anello('fondo0_0',-25.6),'caldo':anello('caldo0_2',-19.4),'gol1':uno('gol0_b_3',-7,b=2),'no1':uno('del0_b_0',-9.5,b=.8),'app':uno('app0_0',-14.5)})
if fa('1'):banco('1',{'fondo':anello('fondo1_1',-25.7),'caldo':anello('caldo1_0',-19.3),'gol1':uno('gol1_b_0',-6.6,b=1.5),'no1':uno('del1_b_0',-9.5,b=.8),'app':uno('app1_0',-14)})
if fa('2'):banco('2',{'fondo':anello('fondo2_0',-25.8),'caldo':anello('caldo2_0',-19.2),'gol1':uno('gol2_b_3',-6.2,b=2),'no1':uno('del2_0',-9),'app':uno('app2_0',-12.8)})
if fa('3'):banco('3',{'fondo':anello('fondo3_3',-25.8),'caldo':anello('caldo3_0',-19.2),'gol1':uno('gol3_b_2',-6,b=2.5),'no1':uno('del3_2',-8.6),'app':uno('app3_0',-12.5),'ins':uno('inspiro_1',-21,3.4,.05,.6)})
def tam(k):x=L(k);return bordi(porta(x,-23.5),1.2,2.4)
if fa('tam2'):banco('tam2',{'tam':tam('tam2_2')})
if fa('tam3'):banco('tam3',{'tam':tam('tam3_3')})
def det(k,M=-24.5):return uno(k,M,a=.25,b=1.2,s=.01)
A0,A3=lambda:uno('app0_0',-14.5),lambda:uno('app3_0',-13)
if fa('e34'):banco('e34',{'fondo':anello('hig_fondo_1',-25),'gol1':uno('hig_gol_b_0',-7,b=2.5),'no1':uno('hig_del_b_0',-10,b=1),'app':uno('hig_app_0',-13.5),'det':det('det_hig_1'),'det2':det('det_hig2_3')})
if fa('e14'):banco('e14',{'fondo':anello('tre_fondo_2',-25.5),'gol1':uno('tre_gol_2',-8.5),'no1':uno('tre_del_0',-11.5),'app':uno('tre_app_0',-13),'nev':uno('tre_neve_2',-19,b=.3),'arm1':uno('tre_arm_1',-19,b=1.2),'arm2':uno('tre_arm_2',-19,b=1.2),'det':det('det_tre_3'),'det2':det('det_tre2_2')})
if fa('sc'):banco('sc',{'fondo':anello('sci_fondo_0',-23.5),'gol1':uno('sci_gol_3',-8.5),'no1':uno('sci_del_0',-11),'app':A0(),'cor':uno('sci_corno_1',-22,a=.05,b=1.2),'det':det('det_sci_1'),'det2':det('det_sci2_1')})
if fa('e13'):banco('e13',{'fondo':anello('ver_fondo_1',-25.5),'gol1':uno('ver_gol_0',-8),'no1':uno('ver_del_0',-10.5),'app':uno('hig_app_0',-14.5),'pia':(bordi(porta(L('ver_piano_1'),-19),.05,2.2),96),'det':det('det_ver_1')})
if fa('e44'):banco('e44',{'fondo':anello('spe_fondo_0',-25.5),'gol1':uno('spe_gol_2',-8),'no1':uno('spe_del_1',-10.5),'app':uno('hig_app_0',-14.5),'sir':uno('spe_sir_3',-27,a=1.2,b=2),'cam':uno('spe_cam_0',-19,b=.8),'det':det('det_spe_3')})
if fa('nap'):banco('nap',{'fondo':anello('nap_fondo_3',-25.5),'gol1':uno('nap_gol_1',-7.5,b=1.2),'no1':uno('nap_del_0',-10),'app':uno('hig_app_0',-14),'acc':uno('nap_acc_0',-19),'sig':uno('nap_sig_1',-14.5),'spe':uno('nap_spe_0',-18),'det':det('det_nap_3',-26)})
if fa('cag'):banco('cag',{'fondo':anello('cag_fondo_b_0',-25.3),'gol1':uno('cag_gol_0',-7.2,b=1),'no1':uno('cag_del_0',-10),'app':uno('app2_0',-13.5),'pro':(bordi(porta(L('cag_pro_1'),-27.5,f=media),.3,1),80),'det':det('det_cag_0',-23.5)})
if fa('zai'):banco('zai',{'fondo':anello('zai_fondo_1',-25.3),'gol1':uno('zai_gol_b_0',-6.8,b=2.5),'no1':uno('zai_del_1',-9.5),'app':A3(),'att':anello('zai_att_b_0',-23),'sor':uno('zai_sor_b_2',-11.5,b=1.2),'det':det('det_zai_1',-26)})
if fa('ott'):banco('ott',{'fondo':anello('ott_fondo_3',-25.2),'gol1':uno('ott_gol_b_0',-6.4,b=2.5),'no1':uno('ott_del_0',-9.5),'app':A3(),'vhs':uno('ott_vhs_0',-21),'det':det('det_ott_3',-23)})
if fa('wem'):banco('wem',{'fondo':anello('wem_fondo_0',-25.2),'gol1':uno('ott_gol_b_0',-6.4,b=2.5),'no1':uno('wem_del_0',-9.5),'app':A3(),'det':det('det_wem_0')})
if fa('bhu'):banco('bhu',{'fondo':anello('bhu_fondo_0',-25.3),'gol1':uno('bhu_gol_3',-7.5),'no1':uno('bhu_del_2',-11),'app':A0(),'det':det('det_bhu_0')})
if fa('nev'):banco('nev',{'fondo':anello('ver_nev_1',-25.2)})
if fa('est'):banco('est',{'fondo':anello('laz_est_2',-29)})
if fa('fum'):banco('fum',{'fum':uno('rom_fum_0',-20,a=.05,b=1)})
if fa('rad'):banco('rad',{'rad':uno('laz_rad_b_3',-25,a=.1,b=.4)})
def giro1(k,M):           # un coro intero, chiuso a cerchio con un incrocio
    x=L(k);D=int(len(x)/S-1);n=D*S;q=min(len(x)-n,int(1.5*S));u=np.linspace(0,np.pi/2,q)[:,None];y=x[:n].copy();y[:q]=x[:q]*np.sin(u)+x[n:n+q]*np.cos(u);y=porta(y,M,f=media);m=int(.15*S);return np.concatenate([y[-m:],y,y[:m]])
if fa('rmn'):                # Roma 1984: i cori. Scelte: ROM={chiave:(file,versione 0-based)}; finche' mancano il banco e' vuoto
    ROM={'coro1':('rom_cor1',0),'coro2':('rom_cor2',0),'bolgia':('rom_bol',0)};banco('rmn',{k:giro1(f'{f}_{v}',-20) for k,(f,v) in ROM.items() if os.path.exists(f'../el4/{f}_{v}.wav')})
def mus(k):return bordi(porta(L(k),-17,f=media),.25,1.6)
if fa('mgram'):banco('mgram',{'m':(mus('ver_gram_3'),112)})
if fa('mrad'):banco('mrad',{'m':(mus('spe_rad_0'),96)})
if fa('mval'):banco('mval',{'m':(mus('spe_val_0'),96)})
if fa('fan'):
    for i,x in((1,uno('hig_fan_b_0',-11,b=.7)),(2,uno('hig_stac_1',-10.5,b=.4)),(3,uno('hig_fin_3',-11,b=1)),(4,uno('hig_giu_0',-13,b=.6))):
        open(f'g102/fan{i}.mp3','wb').write(mp3(x,96));print('fan',i,os.path.getsize(f'g102/fan{i}.mp3')//1024,'KB')
print('TOTALE',sum(TOT.values())//1024,'KB')
