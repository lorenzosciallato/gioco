exec(open('cuci.py').read().split('largo(28')[0])
alto(57,'sgA.png');alto(63,'sgB.png');alto(67,'sgC.png')
s=open('taglia.py').read();exec(s[:s.index("G,SK,CR")])
for a,k in(('sgA','sg1'),('sgB','sg4'),('sgC','sg5')):
    A=np.asarray(Image.open(a+'.png')).copy();A[:,1410:]=[0,255,0]
    # il verde del secondo e' un filo diverso: lo riporto pieno
    I=A.astype(int);m=(I[...,1]>222)&(I[...,0]<45)&(I[...,2]<45);A[m]=[0,255,0]
    C=chiave(A[50:1764],6);salva(C,k,1500)
