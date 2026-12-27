from playwright.sync_api import sync_playwright
import re,base64,numpy as np
t=open('g102/g102.html',encoding='utf8').read();f=t[t.index("const zNota="):];f=f[:f.index("const zTin=")];g=t[t.index("const zGnam="):];g=g[:g.index("const zCrok=")]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();x=pg.evaluate("""async s=>{const O=new OfflineAudioContext(1,44100*.5,44100);const SND={ctx:new Proxy(O,{get:(o,k)=>k==='state'?'running':typeof o[k]==='function'?o[k].bind(o):o[k]}),efx:O.destination};new Function('SND',s+';zGnam(1)')(SND);const r=await O.startRendering();return [...r.getChannelData(0)]}""",f+g);b.close()
a=np.array(x);print('picco',abs(a).max())
for s in range(0,18):
    w=a[int(s*.02*44100):int((s*.02+.03)*44100)];S=abs(np.fft.rfft(w*np.hanning(len(w))));q=np.fft.rfftfreq(len(w),1/44100);print(round(s*.02,2),round(float(np.sqrt((w**2).mean())),3),[int(q[i]) for i in np.argsort(-S)[:3]],end=' | ')
import wave;W=wave.open('par/o/gnam.wav','wb');W.setparams((1,2,44100,0,'NONE',''));W.writeframes((a/abs(a).max()*.9*32767).astype('<i2').tobytes())
