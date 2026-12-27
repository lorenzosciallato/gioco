import json,re
from PIL import Image
M=json.load(open('tmp/masch.json'));f=open('sor/locandine.js').read();i=f.index('const ZLOK=');j=f.index('};',i);t=f[i:j]
for k,m in M.items():
    a=Image.open(f'pub/e_{k}.jpg');H=round(a.height*1080/a.width);tb=m['tb']
    if k=='zaire':tb=round(m['y0']+.012,4)
    if k=='wembley':tb=round(min(m['tb'],m['y0']+.09),4)
    if re.search(r'\b'+k+r':\[',t):t=re.sub(r'\b'+k+r':\[[^\]]*\]',f"{k}:[{H},{m['y0']},{tb},{m['y2']}]",t)
open('sor/locandine.js','w').write(f[:i]+t+f[j:])
