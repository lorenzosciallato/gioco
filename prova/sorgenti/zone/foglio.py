from PIL import Image
import sys
S=Image.new('RGB',(1640,900),(140,196,228))
for n,k in enumerate(sys.argv[1:7]):
    a=Image.open(f'zone/t_{k}.png');a=a.resize((540,int(a.height*540/a.width)));S.paste(a,(n%3*547,n//3*230+10),a)
x=0
for i in (3,4,2):
    q=Image.open(f'zone/f{i}.png');q=q.resize((540,int(q.height*540/q.width)));S.paste(q,(x,480),q);x+=547
S.save('cat/o.png')
