import sys
from PIL import Image
o=sys.argv[1];h=int(sys.argv[2]);I=[Image.open(x).convert('RGB') for x in sys.argv[3:]];I=[i.resize((i.width*h//i.height,h)) for i in I]
c=Image.new('RGB',(sum(i.width+6 for i in I),h));x=0
for i in I:c.paste(i,(x,0));x+=i.width+6
c.save(o)
