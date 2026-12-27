from PIL import Image,ImageDraw
L='laguna delta sibillini maremma vesuvio lucania trulli salento tuscia castel istanbul leicester sanmarino coffs torino londra'.split();S=Image.new('RGB',(4*410,4*190),(201,229,241));d=ImageDraw.Draw(S)
for n,k in enumerate(L):
    a=Image.open(f'zone/t_{k}.png');a=a.resize((406,int(a.height*406/a.width)));S.paste(a,(n%4*410,n//4*190+16),a);d.text((n%4*410+3,n//4*190+2),k,fill='black')
S.save('cat/o.png')
