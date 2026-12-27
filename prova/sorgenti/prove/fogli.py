import sys
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('fonts/anton.ttf',20);o=sys.argv[1];I=sys.argv[2:]
S=Image.new('RGB',(4*206*2,(len(I)+1)//2*400),(20,69,45));d=ImageDraw.Draw(S)
for j,i in enumerate(I):
    for n in range(4):
        try:a=Image.open(f'par/im/{i}_{n+1}.png').convert('RGB').resize((202,359))
        except Exception:continue
        S.paste(a,(j%2*824+n*206+2,j//2*400+30))
    d.text((j%2*824+6,j//2*400+2),i,font=F,fill=(255,255,255))
S.save(o,quality=90)
