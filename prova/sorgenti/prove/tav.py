import sys
from PIL import Image
I=sys.argv[2:];S=Image.new('RGB',(4*250*2,((len(I)+1)//2)*545))
for r,i in enumerate(I):
    for n in range(4):
        try:S.paste(Image.open(f'par/im/{i}_{n+1}.png').convert('RGB').resize((248,537)),(n*250+(r%2)*1000,r//2*545))
        except Exception as x:pass
S.save(sys.argv[1],quality=85)
