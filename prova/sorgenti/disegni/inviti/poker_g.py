exec(open('cuci.py').read().split('largo(28')[0])
largo(74,'pokA.png');largo(70,'pokB.png')
s=open('taglia.py').read();exec(s[:s.index("G,SK,CR")])
for a,q in(('pokA','pm'),('pokB','pn')):
    A=np.asarray(Image.open(a+'.png')).copy();I=A.astype(int);m=(I[...,1]>222)&(I[...,0]<45)&(I[...,2]<45);A[m]=[0,255,0]
    C=chiave(A,4)
    for k,(x0,x1) in enumerate(((0,829),(829,1727),(1727,2529))):
        P=C[60:1412,x0:x1].copy();l,n=nd.label(P[...,3]>30);z=nd.sum(P[...,3]>30,l,range(1,n+1))
        for i,v in enumerate(z):
            if v<9000:P[l==i+1]=0
        salva(P,q+str(k+1),1000)
