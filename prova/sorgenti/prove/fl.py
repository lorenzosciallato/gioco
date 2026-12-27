import sys
from PIL import Image
o,W,H,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);L=sys.argv[5:];w=1800//c;h=w*H//W
S=Image.new('RGB',(c*(w+4),((len(L)+c-1)//c)*(h+4)))
for i,n in enumerate(L):
    try:S.paste(Image.open(f'par/im/{n}.png').convert('RGB').resize((w,h)),(i%c*(w+4),i//c*(h+4)))
    except Exception:print('manca',n)
S.save(o,quality=88)
