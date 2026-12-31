# Restaurangens film: kameran går längs bordet, från silverklockan till den sista rätten.
from bas import *
random.seed(4); S=ren(); S.view_settings.look='AgX - Medium High Contrast'
S.world.node_tree.nodes['Background'].inputs[0].default_value=(.016,.011,.008,1)
AV=3.8; X=[0,AV,2*AV,3*AV]
ek=mat('ek','#2b1a10',.42,ram=[(.3,'#1a0f09'),(.55,'#38220f'),(.75,'#4a2f18')],skala=1.6,bump=.006,bskala=9,rrough=(.32,.5))
n=ek.node_tree.nodes; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35,5,5); tc=[x for x in n if x.type=='TEX_COORD'][0]
ek.node_tree.links.new(tc.outputs['Object'],mp.inputs['Vector']); [ek.node_tree.links.new(mp.outputs['Vector'],x.inputs['Vector']) for x in n if x.type=='TEX_NOISE']
b=bmesh.new(); bmesh.ops.create_cube(b,size=1); me=D.meshes.new('bord'); b.to_mesh(me); b.free()
for i in range(9): o=obj('bord',me if not i else me.copy(),ek,(6,-10.88+1.82*i,-.2),sk=(40,1.80,.4)); q=o.modifiers.new('b','BEVEL'); q.width=.02; q.segments=3
porslin=mat('porslin','#e9e4da',.28,sss=.15,sssk=.05,coat=.5,ram=[(.35,'#ddd6c9'),(.6,'#ece7dd')],skala=5,bump=.004,bskala=14)
morkt=mat('morkt','#1c2426',.35,coat=.6,ram=[(.35,'#12181a'),(.65,'#2b3638')],skala=7,bump=.006,bskala=18)
stal=mat('silver','#d8d6d2',.07,metal=1); massing=mat('mass','#b88a4a',.2,metal=1)
glas=mat('glas','#ffffff',.0,trans=1,ior=1.45); vin=mat('vin','#f3d27a',.0,trans=1,ior=1.33); vax=mat('vax','#f6ead2',.4,sss=1,sssk=.3)
def ojamn(a,r,z): return r*(1+.006*math.sin(3*a+1)+.004*math.sin(7*a)),z
def tallrik(x,sort,m):
    P={'flat':[(0,.10),(.9,.10),(1.25,.13),(1.52,.24),(1.56,.26),(1.55,.22),(1.2,.05),(.8,0),(0,0)],'skal':[(0,.16),(.55,.18),(.82,.36),(1.0,.56),(1.45,.62),(1.62,.66),(1.62,.61),(1.1,.5),(.85,.2),(.6,0),(0,0)]}[sort]
    return obj('tallrik',svarv('t',spline(P,6),160,ojamn),m,(x,0,0))
def punkt(x,y,z,r,m,h=.45): return obj('p',klot('p',r,20,10,lambda v:(v.x,v.y,max(v.z*h,-.01))),m,(x,y,z))
def blad(x,y,z,s,m,rz,rx=.5):
    V=[];F=[]
    for i in range(9):
        t=i/8; w=.34*math.sin(math.pi*min(1,t*1.02+.02))**.8*(1-.3*t)
        for j in range(5): u=(j-2)/2; V.append((u*w,t,.18*math.sin(t*2.4)+.1*u*u*w*3))
    for i in range(8):
        for j in range(4): k=i*5+j; F.append((k,k+1,k+6,k+5))
    o=obj('blad',nat('blad',V,F),m,(x,y,z),(rx,random.uniform(-.3,.3),rz),sk=s); return solid(o,.02)
grn=mat('gront','#4d7a2a',.45,sss=.3,sssk=.05,ram=[(.3,'#345a1c'),(.7,'#7ba23c')],skala=6); lila=mat('skott','#5b2140',.4,sss=.3,sssk=.05)
olja=mat('orolja','#3f7d18',.05,trans=.55,ior=1.4,coat=1)
# 1. Löjrom i mörk skål med syrad grädde
tallrik(X[0],'skal',morkt); gr=mat('gradde','#fbf6ea',.32,sss=.6,sssk=.1,coat=.3)
obj('gradde',svarv('g',spline([(0,.42),(.35,.40),(.62,.34),(.78,.26),(.8,.18),(0,.16)],6),96,lambda a,r,z:(r*(1+.03*math.sin(4*a)+.02*math.sin(9*a+2)),z)),gr,(X[0],0,0))
rom=mat('rom','#ff7a1c',.08,sss=.55,sssr=(1,.4,.1),sssk=.05,coat=1); rk=klot('rom',.047,14,8); rk.materials.append(rom)
for i in range(1500):
    r=.52*math.sqrt(random.random()); a=random.uniform(0,2*math.pi); topp=.44+.34*(1-(r/.52)**2)**.8; z=topp-random.random()*.09
    obj('r',rk,None,(X[0]+r*math.cos(a),r*math.sin(a),z),sk=random.uniform(.86,1.1))
for i in range(9): a=random.uniform(0,6.28); r=random.uniform(.05,.4); p=Vector((X[0]+r*math.cos(a),r*math.sin(a),.82-.5*r)); q=Vector((random.uniform(-1,1),random.uniform(-1,1),.25)).normalized()*.17; ror('gr',[p-q,p,p+q],.016,grn)
# 2. Pilgrimsmussla, brynt smör, örtolja
tallrik(X[1],'flat',porslin)
stekt=mat('stekt','#c98a45',.35,sss=.3,sssk=.08,coat=.5,ram=[(.28,'#7a3f14'),(.45,'#b8732c'),(.62,'#dfa961'),(.8,'#f0d09a')],skala=7,det=9,bump=.03,bskala=16); kott=mat('kott','#f6ead6',.35,sss=.8,sssr=(1,.8,.6),sssk=.15,coat=.4,bump=.012,bskala=25)
smor=mat('smor','#b8741c',.04,trans=.6,ior=1.4,coat=1)
obj('smor',svarv('s',spline([(0,.165),(.7,.16),(.95,.145),(1.0,.11),(0,.1)],6),128,lambda a,r,z:(r*(1+.05*math.sin(3*a+.6)+.03*math.sin(5*a)),z)),smor,(X[1],0,0))
for i,(dx,dy,s) in enumerate([(-.38,.16,1),(.36,.28,.92),(.08,-.4,.96)]):
    f=lambda a,r,z:(r*(1+.035*math.sin(2*a+i)+.02*math.sin(5*a+i*2)),z+.012*math.sin(3*a+i))
    obj('m',svarv('m',spline([(.0,.10),(.31,.11),(.36,.2),(.365,.36),(.34,.46)],6),96,f),kott,(X[1]+dx,dy,.03),sk=s)
    obj('m',svarv('m',spline([(.342,.455),(.33,.49),(.28,.515),(.12,.53),(0,.53)],6),96,f),stekt,(X[1]+dx,dy,.03),sk=s)
    blad(X[1]+dx+.03,dy-.05,.53*s+.03,.3,[grn,lila,grn][i],random.uniform(0,6),.9); blad(X[1]+dx-.06,dy+.04,.53*s+.03,.24,lila if i!=1 else grn,random.uniform(0,6),.7)
for i in range(16): a=random.uniform(0,6.28); r=random.uniform(.62,.94); punkt(X[1]+r*math.cos(a),r*math.sin(a),.165,random.uniform(.025,.07),olja,.4)
for i in range(3): blad(X[1]+[-.75,.8,.5][i],[-.45,-.25,.75][i],.19,.24,grn,i*2,.35)
# 3. Betor som en ros
tallrik(X[2],'skal',porslin)
beta=[mat('beta%d'%i,c,.22,sss=.55,sssr=(1,.12,.2),sssk=.12,coat=.7,ram=[(.3,c),(.7,d)],skala=5) for i,(c,d) in enumerate([('#5e0a26','#86173a'),('#7d1236','#b0244c'),('#c2502a','#e07a3a')])]
kr=mat('creme','#f3ead9',.35,sss=.6,sssk=.1,coat=.2); obj('creme',svarv('c',spline([(0,.3),(.5,.29),(.72,.24),(.74,.17),(0,.16)],6),96),kr,(X[2],0,0))
k=0
for ring,(rr,nn,lut,hj) in enumerate([(.56,11,1.0,.36),(.42,9,.78,.44),(.29,7,.52,.52),(.17,5,.3,.58),(.06,3,.12,.6)]):
    for i in range(nn):
        a=2*math.pi*(i+.5*(ring%2))/nn+random.uniform(-.08,.08); V=[(0,0,0)];F=[]
        for q in range(1,6):
            for j in range(28):
                t=2*math.pi*j/28; r=.29*q/5*(1+.03*math.sin(3*t+k)); x,y=r*math.cos(t),r*math.sin(t); V.append((x,y,-.9*x*x+.05*math.sin(4*t+k)*(q/5)**2))
        F+=[(0,1+j,1+(j+1)%28) for j in range(28)]
        for q in range(4): F+=[(1+q*28+j,1+(q+1)*28+j,1+(q+1)*28+(j+1)%28,1+q*28+(j+1)%28) for j in range(28)]
        o=obj('b',nat('b',V,F),beta[2 if ring==0 and i%4==0 else (ring+i)%2],(X[2]+rr*math.cos(a),rr*math.sin(a),hj)); o.rotation_euler=(Matrix.Rotation(a,4,'Z')@Matrix.Rotation(math.pi/2-lut*.72,4,'Y')@Matrix.Rotation(math.pi/2,4,'Z')).to_euler(); solid(o,.022); k+=1
for i in range(5): a=i*1.26+.3; blad(X[2]+.74*math.cos(a),.74*math.sin(a),.33,.2,[lila,grn][i%2],a+1.2,.35)
for i in range(12): a=random.uniform(0,6.28); r=random.uniform(.68,.8); punkt(X[2]+r*math.cos(a),r*math.sin(a),.32,random.uniform(.02,.045),olja,.5)
# 4. Solen: havtorn och vit choklad
tallrik(X[3],'flat',morkt)
sol=mat('sol','#ff9a10',.03,sss=.5,sssr=(1,.45,.08),sssk=.25,coat=1,ram=[(.35,'#f58208'),(.65,'#ffb021')],skala=1.3,det=2)
sm=mat('smul','#a9743a',.8,ram=[(.3,'#6e431b'),(.7,'#d3a263')],skala=12); sk=klot('sm',.05,8,5,lambda v:v*(1+.35*noise.noise(v*31))); sk.materials.append(sm)
for i in range(520): r=.62*math.sqrt(random.random()); a=random.uniform(0,6.28); obj('s',sk,None,(X[3]+r*math.cos(a),r*math.sin(a),.12+random.random()*.09*(1-r)),(random.random()*6,random.random()*6,0),sk=random.uniform(.4,1.15))
obj('sol',klot('sol',.5,96,48),sol,(X[3],0,.62))
guld=mat('guld','#e0b04a',.25,metal=1,bump=.02,bskala=30); V=[(random.uniform(-.09,.09),random.uniform(-.07,.07),random.uniform(0,.02)) for _ in range(4)]; g=obj('g',nat('g',[(-.08,-.05,0),(.07,-.07,.03),(.09,.05,0),(-.05,.07,.04)],[(0,1,2,3)]),guld,(X[3]-.02,-.09,1.125),(.15,0,.4))
for i in range(11): a=2*math.pi*i/11+.2; r=.98+.03*(i%3); punkt(X[3]+r*math.cos(a),r*math.sin(a),.115,.035+.05*(i%4)/3,sol if i%2 else gr,.6)
# Klockan
KL=tom('klocka'); obj('kupa',svarv('k',spline([(1.36,0),(1.37,.03),(1.33,.05),(1.32,.12),(1.29,.5),(1.12,.92),(.78,1.22),(.36,1.36),(0,1.39)],8),160),stal,(0,0,.0),par=KL); obj('knopp',svarv('kn',spline([(.0,1.38),(.09,1.39),(.06,1.45),(.07,1.5),(.17,1.58),(.19,1.67),(.12,1.76),(0,1.78)],8),64),stal,par=KL)
KL.location=(0,0,.60)
# Glas, ljus, bestick och kvällens ljuspunkter i bakgrunden
def vinglas(x,y,full=True,sk=1):
    P=spline([(0,.03),(.35,.03),(.62,.02),(.63,.0)],5)[::-1]+spline([(.06,.08),(.035,.3),(.035,1.3),(.09,1.45),(.45,1.75),(.6,2.15),(.56,2.7),(.44,3.2)],8); I=spline([(.425,3.2),(.545,2.7),(.585,2.15),(.43,1.77),(.08,1.5),(0,1.47)],8)
    obj('glas',svarv('gl',P+I,72),glas,(x,y,0),sk=sk)
    if full: obj('vin',svarv('v',spline([(0,1.48),(.08,1.51),(.425,1.78),(.575,2.1),(.578,2.12),(0,2.12)],6),64),vin,(x,y,0),sk=sk)
eld=mat('laga','#ffb35a',1,emit=22)
def ljus_(x,y,h):
    obj('hall',svarv('h',spline([(0,.04),(.3,.04),(.33,.1),(.3,.13),(.17,.13),(.17,.3),(.0,.3)],4),64),massing,(x,y,0)); obj('vax',svarv('v',[(0,.2),(.115,.2),(.11,h),(.07,h-.02),(0,h-.03)],40),vax,(x,y,0))
    obj('l',klot('l',.05,16,16,lambda v:(v.x*(1-.55*max(0,v.z*16)/1),v.y*(1-.55*max(0,v.z*16)),v.z*(3.2 if v.z>0 else 1.2))),eld,(x,y,h+.1))
    p=D.lights.new('p','POINT'); p.energy=26; p.color=(1,.62,.28); p.shadow_soft_size=.06; o=D.objects.new('p',p); S.collection.objects.link(o); o.location=(x,y,h+.35)
for i,x in enumerate(X): vinglas(x+1.75,1.75,i%2==0); vinglas(x+2.35,1.35,i%2==1,.82)
ljus_(-1.9,2.3,2.6); ljus_(X[1]+.2,2.9,2.1); ljus_(X[2]-.9,2.6,2.8); ljus_(X[3]-1.7,2.7,2.3)
bok=[mat('bokeh%d'%i,c,1,emit=e) for i,(c,e) in enumerate([('#ff9a40',7),('#ff7a28',5),('#ffc070',9)])]; bk=klot('bk',.16,12,8)
for i in range(120): m=bk.copy(); m.materials.clear(); m.materials.append(bok[i%3]); obj('bk',m,None,(random.uniform(-14,28),random.uniform(12,24),random.choice([random.uniform(-.6,1.6),random.uniform(1,7)])),sk=random.uniform(.35,.95))
for i,x in enumerate(X):
    yta((x-1.8,2.2,5.2),(x,0,.3),1.3,150,'#ffdcb4'); yta((x+2.6,-3.0,4.2),(x,0,.3),2.4,36,'#cfe0ff')
yta((-7,-9,8),(0,0,1),9,170,'#ffd9b0',sy=5); yta((8,-10,5),(0,0,1),3,60,'#ffe9d2',sy=9)
yta((-4,-2.5,3.5),(0,0,1),2.2,55,'#ffe6cc',sy=.6)
vagg=mat('vagg','#3a2116',.9); o=obj('vagg',nat('v',[(-30,30,-30),(45,30,-30),(45,30,16),(-30,30,16)],[(0,1,2,3)]),vagg); [yta((x,27,9),(x,30,2),3,900,'#ff9a50') for x in (-6,8,22)]
def flyt(t,K):
    i=max(k for k in range(len(K)-1) if K[k][0]<=t); a,b=K[i],K[i+1]; u=mj(a[0],b[0],t); return [p+(q-p)*u for p,q in zip(a[1:],b[1:])]
def stall(t,port):
    KL.location.z=.60+5.2*mj(-.09,.2,t)-5.2*mj(-.09,.2,0); KL.location.y=.7*mj(.05,.2,t); KL.rotation_euler=(-.25*mj(.04,.2,t),0,0)
    #  t, xmål, xkam, ykam, zkam, zmål, lens
    P=[(0,X[0],-.9,-7.6,2.0,.85),(.2,X[0],-.5,-5.9,3.0,.45),(.26,X[0],-.3,-5.8,3.0,.4),(.45,X[1],X[1]-.3,-5.5,3.5,.3),(.51,X[1],X[1]-.1,-5.4,3.5,.3),(.69,X[2],X[2]+.1,-5.5,3.3,.4),(.75,X[2],X[2]+.3,-5.4,3.3,.4),(.91,X[3],X[3]+.3,-5.6,2.7,.5),(1.0001,X[3],X[3]+.1,-3.6,4.6,.55)]
    m,x,y,z,zm=flyt(t,P); 
    if port: k=1.28; y*=k; z=z*1.2; p=(x,y,z); kamera(p,(m,0,zm),50,(0,-.13),((Vector(p)-Vector((m,-.25,zm))).length,2.0))
    else: p=(x,y,z); kamera(p,(m,0,zm),50,(-.17,0),((Vector(p)-Vector((m,-.25,zm))).length,2.0))
PROV='''
    for t in map(float,a[1].split(',')):
        T=time.time(); stall(t,a[0]=='p'); rendera(f'/tmp/k3d/prov-{a[0]}{int(t*1000):04d}.png',*((800,450) if a[0]=='l' else (360,640)),int(a[2]) if len(a)>2 else 40); print('TID',t,round(time.time()-T,1),flush=True)
'''

def lista(port,N):
    from bpy_extras.object_utils import world_to_camera_view as wc
    S.render.resolution_x,S.render.resolution_y=(576,1024) if port else (1280,720); T=[i/600 for i in range(601)]; ref=[Vector((x+a,b,c)) for x in X for a,b,c in ((0,0,.4),(1.2,0,.2),(-1,.6,.2))]; F=[]
    for t in T:
        stall(t,port); bpy.context.view_layer.update(); u=[wc(S,S.camera,q) for q in ref]; k=wc(S,S.camera,KL.location+Vector((0,0,.7))); F.append([(v.x,v.y) if -.1<v.x<1.1 and v.z>0 else None for v in u]+[(k.x,k.y) if k.y<1.4 else None])
    W,H=S.render.resolution_x,S.render.resolution_y; C=[0]
    for a,b in zip(F,F[1:]): C.append(C[-1]+max([math.hypot((p[0]-q[0])*W,(p[1]-q[1])*H) for p,q in zip(a,b) if p and q]+[0])+.35)
    ut=[];j=0
    for i in range(N):
        m=C[-1]*i/(N-1)
        while j<600 and C[j+1]<m: j+=1
        ut.append(round(T[j]+(T[min(j+1,600)]-T[j])*((m-C[j])/max(1e-9,C[min(j+1,600)]-C[j])),4))
    print('steg px',C[-1]/(N-1)); return ut

if __name__=='__main__':
    import sys,time,json,os
    a=sys.argv[1:]
    if a[0]=='allt':
        for f,N,w,h in (('l',146,1120,630),('p',108,576,1024)):
            L=lista(f=='p',N); json.dump(L,open(f'/tmp/k3d/bord-{f}.json','w'))
            for steg in (4,2,1):
                for i in range(0,N,steg):
                    fil=f'/tmp/k3d/ut/bord-{f}{i:03d}.png'
                    if os.path.exists(fil): continue
                    stall(L[i],f=='p'); rendera(fil,w,h,20)
    else:
        for t in map(float,a[1].split(',')): stall(t,a[0]=='p'); rendera(f'/tmp/k3d/prov-{a[0]}{int(t*1000):04d}.png',*((800,450) if a[0]=='l' else (360,640)),20)
        print(lista(a[0]=='p',116)[:12])
