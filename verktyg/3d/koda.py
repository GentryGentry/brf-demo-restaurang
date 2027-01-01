# Kodar filmrutorna. Kör: python koda.py <sol|bord|kebab> <mapp på sajten>   (NED=1 tar bara de rutor som finns, för test)
import sys,os,json,struct,gzip,io,hashlib
import cv2,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/tmp/k3d'); from flode import flode,mitt
N,P=sys.argv[1:3]; U='/tmp/k3d/ut/'; FB,FH=96,54; KV=int(os.environ.get('KVALITET','52')); FART=int(os.environ.get('FART','6'))
BG=np.array([242,197,0]); LJUS=np.array([1.,.965,.90]); VAG=json.load(open(f'/tmp/k3d/{N}-vag.json'))
os.makedirs(P+'/film',exist_ok=True); os.makedirs(P+'/bilder',exist_ok=True)
def las(f):
    i=np.asarray(Image.open(f)).astype(np.float32)
    if N=='kebab': a=i[...,3:]/255; i=255*np.clip(i[...,:3]/255*LJUS,0,1)**1.04*a+BG*(1-a) # en aning varmare ljus på maten, fonden är orörd
    return i[...,:3].clip(0,255).round().astype(np.uint8)
def avif(b,q=KV): o=io.BytesIO(); Image.fromarray(b).save(o,'AVIF',quality=q,speed=FART,subsampling='4:4:4' if N=='kebab' else '4:2:0'); return o.getvalue()
def par(q):
    a,b=(x[...,::-1].copy() for x in q); f,r=flode(a,b); M=cv2.resize(cv2.medianBlur(mitt(f,r),5),(FB,FH),interpolation=cv2.INTER_AREA)
    sk=max(float(np.abs(M).max()),1e-3); return struct.pack('<f',sk)+np.clip(np.round(M/sk*127)+128,0,255).astype(np.uint8).tobytes()
D=dict(fond=BG.tolist() if N=='kebab' else [13,12,13],tider={},matt={},vag=VAG); H=hashlib.sha1()
for f in 'lp':
    T=json.load(open(f'/tmp/k3d/{N}-{f}.json')); L=[(t,f'{U}{N}-{f}{i:03d}.png') for i,t in enumerate(T)]; L=[x for x in L if os.path.exists(x[1])]; n=len(L)
    with ThreadPoolExecutor(4) as ex: I=list(ex.map(las,[x[1] for x in L])); B=list(ex.map(avif,I)); R=list(ex.map(par,zip(I,I[1:])))
    h,w=I[0].shape[:2]; D['tider'][f]=[t for t,_ in L]; D['matt'][f]=[w,h]
    tagna=set()
    for k,s in enumerate((10,2,1)):
        d=b''
        for i in ([*range(10)] if k==0 else [])+[*range(0,n,s)]:
            if i in tagna: continue
            tagna.add(i); d+=struct.pack('<HI',i,len(B[i]))+B[i]
        open(f'{P}/film/{f}{k}.bin','wb').write(d); H.update(d)
    d=gzip.compress(b''.join(R),9,mtime=0); open(f'{P}/film/{f}-rorelse.bin','wb').write(d); H.update(d)
    j=Image.fromarray(I[0]); j.save(f'{P}/bilder/start-{f}.avif',quality=64,speed=4); j.save(f'{P}/bilder/start-{f}.jpg',quality=82,progressive=True,optimize=True)
    print(f,n,'rutor',sum(map(len,B))//1000,'kB')
D['ver']=H.hexdigest()[:8]; open(P+'/film/data.js','w').write('// Skrivs av verktyg/3d/koda.py\nwindow.FILM='+json.dumps(D,separators=(',',':'))+';\n')
