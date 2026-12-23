import struct
T={0:'B',1:'b',2:'H',3:'h',4:'I',5:'i',6:'q',7:'f'}
def read(path):
    b=open(path,'rb').read()
    assert b[:5]==b'MLVLG'
    ver=struct.unpack('>H',b[6:8])[0]
    if ver==1:
        _,begin,rlen,n=struct.unpack('>HIHH',b[12:22]); off,fl=22,55
    else:
        _,begin,rlen,n=struct.unpack('>IIHH',b[12:24]); off,fl=24,89
    F=[]
    for i in range(n):
        p=off+i*fl; t=b[p]
        name=b[p+1:p+35].split(b'\0')[0].decode('latin1')
        scale,tr=struct.unpack('>ff',b[p+46:p+54])
        F.append((name,T[t] if t in T else 'B',scale,tr))
    fmt='>'+''.join(f[1] for f in F); assert struct.calcsize(fmt)==rlen
    cols=[[] for _ in F]; p=begin
    while p+4<=len(b):
        if b[p]==1: p+=54; continue
        if b[p]!=0 or p+4+rlen+1>len(b): break
        for c,v,f in zip(cols,struct.unpack_from(fmt,b,p+4),F): c.append((v+f[3])*f[2])
        p+=4+rlen+1
    return {f[0]:c for f,c in zip(F,cols)}
