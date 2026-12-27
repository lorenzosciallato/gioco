from PIL import Image,ImageDraw,ImageFont
import os
if not os.path.exists('fonts/anton.ttf'):
    from fontTools.ttLib import TTFont
    f=TTFont('fonts/node_modules/@fontsource/anton/files/anton-latin-400-normal.woff2');f.flavor=None;f.save('fonts/anton.ttf')
F=ImageFont.truetype('fonts/anton.ttf',24);a=Image.open('par/im/o.jpg');S=Image.new('RGB',(1650,1130),(20,69,45));d=ImageDraw.Draw(S)
N=['Terza · Caldarola','Prima · Treia','Serie D · Recanati','Alpi · campetto','Alpi · neve','Pianura · primavera','Pianura · nebbia','Puglia · campetto','Puglia · tribunetta','Puglia · Serie B']
for i,n in enumerate(N):
    x,y=i%5*330,i//5*565;S.paste(a.crop((x,i//5*570+14,x+326,i//5*570+521)),(x+2,y+44));d.text((x+8,y+5),n,font=F,fill=(247,243,227))
S.save('/mnt/user-data/outputs/Quattro paesaggi ridisegnati.jpg',quality=92)
