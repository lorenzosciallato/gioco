import re,base64
s=open('g102/g102.html',encoding='utf8').read()
from PIL import Image;import io
for m in re.finditer(r'data:image/(webp|jpeg|png);base64,([A-Za-z0-9+/=]{20000,})',s):
    d=base64.b64decode(m.group(2));im=Image.open(io.BytesIO(d))
    if im.size[0]*im.size[1]>400000:
        print(m.start(),im.size,len(d),s[m.start()-40:m.start()].replace('\n',' '));im.convert('RGB').resize((im.size[0]*400//im.size[1],400)).save(f'par/o/bg{m.start()}.png')
