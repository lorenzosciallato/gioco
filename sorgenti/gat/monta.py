import json
h=open('gatto_src.js').read();m=json.load(open('misure.json'))
for a,b in(('/*ARTE*/',json.dumps({**json.load(open('arte.json')),**json.load(open('cane.json'))})),('/*MIS*/',json.dumps(m)),('/*SUONI*/',open('suoni.json').read())):assert h.count(a)==1;h=h.replace(a,b)
open('../g102/pub/gatto.js','w').write(h);print(len(h))
