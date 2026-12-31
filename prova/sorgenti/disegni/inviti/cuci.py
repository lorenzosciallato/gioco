import glob,numpy as np
from PIL import Image
D='/tmp/claude-chrome-screenshots-m34Ck5/'
g=lambda n:Image.open(glob.glob(D+'*-%d.png'%n)[0]).convert('RGB')
s=1568/1280
def largo(n,o):
    W=Image.new('RGB',(2529,1412),(0,255,0))
    for i,(x,y) in enumerate(((0,0),(1,0),(0,1),(1,1))):W.paste(g(n+i),(round(x*784*s),round(y*576*s)))
    W.save(o)
def alto(n,o):
    W=Image.new('RGB',(1421,1764),(0,255,0))
    for i in range(3):W.paste(g(n+i),(0,round(i*432*s)))
    W.save(o)
largo(28,'sagra.png');largo(32,'radio.png');largo(36,'poker.png');alto(41,'cibi.png');alto(45,'stanza.png');alto(48,'studio.png');alto(51,'piazza.png')
alto(54,'varie.png')
