# Restaurangens film: kameran går längs bordet, från silverklockan till den sista rätten.
from mat import *
random.seed(4); S=ren(); S.view_settings.look='AgX - Medium High Contrast'; S.cycles.denoising_prefilter='ACCURATE'; S.cycles.adaptive_threshold=.05
S.world.node_tree.nodes['Background'].inputs[0].default_value=(.016,.011,.008,1)
AV=3.8; X=[0,AV,2*AV,3*AV]
ek=mat('ek','#2b1a10',.42,ram=[(.3,'#1a0f09'),(.55,'#38220f'),(.75,'#4a2f18')],skala=1.6,bump=.006,bskala=9,rrough=(.42,.66))
n=ek.node_tree.nodes; mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(13,5.5,1.5); tc=[x for x in n if x.type=='TEX_COORD'][0]
ek.node_tree.links.new(tc.outputs['Object'],mp.inputs['Vector']); [ek.node_tree.links.new(mp.outputs['Vector'],x.inputs['Vector']) for x in n if x.type=='TEX_NOISE']
b=bmesh.new(); bmesh.ops.create_cube(b,size=1); me=D.meshes.new('bord'); b.to_mesh(me); b.free()
for i in range(9): o=obj('bord',me if not i else me.copy(),ek,(6,-10.88+1.82*i,-.2),sk=(40,1.80,.4)); q=o.modifiers.new('b','BEVEL'); q.width=.02; q.segments=3
porslin=mat('porslin','#e9e4da',.3,sss=.1,sssk=.04,coat=.45,ram=[(.255,'#7d6a50'),(.285,'#e6e0d5'),(.7,'#ebe6dc')],skala=34,det=2,bump=.0025,bskala=5)
morkt=mat('morkt','#1c2426',.35,coat=.6,ram=[(.35,'#12181a'),(.65,'#2b3638')],skala=7,bump=.006,bskala=18)
def genom(m,c):
    # klart ljus genom glaset i stället för en svart skugga
    N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; ut=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]
    lp=N.new('ShaderNodeLightPath'); t=N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=lin(c); x=N.new('ShaderNodeMixShader'); L.new(lp.outputs['Is Shadow Ray'],x.inputs[0]); L.new(b.outputs[0],x.inputs[1]); L.new(t.outputs[0],x.inputs[2]); L.new(x.outputs[0],ut.inputs['Surface']); return m
stal=mat('silver','#d8d6d2',.07,metal=1); massing=mat('mass','#b88a4a',.2,metal=1)
glas=genom(mat('glas','#ffffff',.0,trans=1,ior=1.45),'#e9ece9'); vin=genom(mat('vin','#f3d27a',.0,trans=1,ior=1.33),'#f0d9a0'); vax=mat('vax','#f4dcae',.4,sss=.6,sssk=.12,emit=.10)
def ojamn(a,r,z): return r*(1+.006*math.sin(3*a+1)+.004*math.sin(7*a)),z
def tallrik(x,sort,m):
    P={'flat':[(0,.10),(.9,.10),(1.25,.13),(1.52,.24),(1.56,.26),(1.55,.22),(1.2,.05),(.8,0),(0,0)],'skal':[(0,.16),(.55,.18),(.82,.36),(1.0,.56),(1.45,.62),(1.62,.66),(1.62,.61),(1.1,.5),(.85,.2),(.6,0),(0,0)]}[sort]
    return obj('tallrik',svarv('t',spline(P,6),160,ojamn),m,(x,0,0))
# ---- Gemensamt: örter, oljedroppar, smul ----
bladm=vmat('blad',.42,.1,sss=.35,sssr=(.5,1,.15),sssk=.03,coat=.15,crough=.3,variation=.16,vskala=9,bumps=[((7,7,1),.01,4)])
stjm=vmat('stjalk',.4,sss=.4,sssr=(.6,1,.3),sssk=.03,koord='o',farg='#9db45a',variation=.15,vskala=20); stjr=vmat('stjalkr',.4,sss=.4,sssk=.03,koord='o',farg='#9a3a5c',variation=.15,vskala=20)
GR=R((0,'#c3d18a'),(.35,'#7fa23f'),(.7,'#4f7d27'),(1,'#33591b')); RO=R((0,'#c86a8c'),(.35,'#8a2f50'),(.7,'#5e1c38'),(1,'#3f6a26'))
def lov(par,p,rot,s,K,flik=3,smal=.42):
    ph=random.uniform(0,50); bg=random.uniform(.1,.45); vik=random.uniform(.1,.5)
    def f(u,v):
        b=(v-.5)*2; w=smal*(math.sin(math.pi*kl(.03+.95*u))**.7)*(1-.25*u)*(1+.16*abs(math.sin(u*flik*math.pi))**.6*(u>.12)); x=u; y=b*w
        ner=kl(1-abs(b)*11)+.55*kl(1-abs(((u*6-abs(b)*1.6)%1)-.5)*8)*(1-abs(b)); z=bg*math.sin(u*2.6)*.5+vik*abs(b)**1.5*w+.05*nz(u*4,b*2,ph)-.012*ner
        return (x,y,z),ramp(.62+.35*nz(u*2.5,b*1.5,ph)-.42*ner+.2*abs(b)**3,K),(u+ph,v,0)
    return rut('lov',22,13,f,bladm,par,p,rot,tj=.012,sk=s)
def kvist(x,y,z,s,rz,rod=False,lut=.5,n=3):
    # späd ört: böjd stjälk med ett par blad i toppen och ett längre ned
    e=tom('kvist',(x,y,z)); e.rotation_euler=(0,0,rz); e.scale=(s,)*3; K=RO if rod else GR; bo=random.uniform(.2,.45)
    P=[(0,0,0),(.12+lut*.1,.02,.18),(.22+lut*.4,bo*.2,.42),(.3+lut*.8,bo*.35,.6)]; ror('stj',P,.017,stjr if rod else stjm,e,taper=[1.2,1,.9,.7]); T=Vector(P[-1])
    for i in range(n): v=(i-(n-1)/2)*1.25+random.uniform(-.2,.2); lov(e,T-Vector((.01,0,.01)),(random.uniform(-.3,.3),-.35-random.uniform(0,.5),v),random.uniform(.42,.6),K)
    lov(e,Vector(P[1]),(.2,-.5,random.choice((-1.2,1.3))),.28,K)
def dill(x,y,z,s,rz,m=None):
    e=tom('dill',(x,y,z)); e.rotation_euler=(random.uniform(-.2,.2),-.25,rz); e.scale=(s,)*3; m=m or dilm; ror('d',[(0,0,0),(.3,.03,.09),(.65,.0,.13),(1,-.05,.1)],.013,m,e,taper=[1.3,1,.8,.4])
    for i in range(9):
        u=.18+.09*i; S_=1 if i%2 else -1; L=.40*(1-u*.62); b=Vector((u,.02,.10)); d=Vector((.55,S_*.85,.18)).normalized()
        ror('d',[b,b+d*L*.5+Vector((0,0,.03)),b+d*L],.009,m,e,taper=[1,.9,.4])
        for q in (.3,.5,.7,.88):
            for s2 in (-1,1): c=b+d*L*q; dd=(d+Vector((.75*s2*S_*.7,-.75*s2*.5,random.uniform(-.1,.5)))).normalized(); ror('d',[c,c+dd*L*.2,c+dd*L*.36+Vector((0,0,-.01))],.0065,m,e,taper=[1,.8,.3],ute=4)
dilm=vmat('dill',.5,sss=.3,sssr=(.5,1,.2),sssk=.02,koord='o',farg='#4b7a26',variation=.25,vskala=9)
olja=genom(mat('orolja','#5f9a1e',.03,trans=.85,ior=1.45),'#b9d27a')
def droppe(x,y,z,r,m):
    p=random.uniform(0,9); return obj('p',klot('p',r,24,14,lambda v:(v.x*(1+.10*math.sin(2*math.atan2(v.y,v.x)+p)),v.y,max(v.z*.42,-.004))),m,(x,y,z))
def smulor(n,K,rm,variation=.35,antal=5):
    m=vmat(n,.78,.12,sss=.15,sssk=.02,koord='o',farg=K,variation=variation,vskala=70,bumps=[(60,.012,5),(190,.004,3)]); L=[]
    for i in range(antal):
        o_=Vector((i*7.3,i*3.1,1)); q=klot(n+str(i),rm,20,12,lambda v:v*(1+.55*noise.noise(v*(1.25/rm)+o_)+.28*noise.noise(v*(3.4/rm)+o_)+.10*noise.noise(v*(8/rm)+o_))); q.materials.append(m); L.append(q)
    return L
def stro(L,x,y,z,s,): obj('sm',random.choice(L),None,(x,y,z),(random.random()*6,random.random()*6,random.random()*6),sk=s)
def yta_(n,Q,P,f,m,loc,par=None,sub=1):
    """rotationsform med färg: f(s,a)->(r,z,färg), s i 0..1 från mitten och ut"""
    V=[];C=[];K=[]
    for q in range(Q+1):
        for j in range(P): a=2*math.pi*j/P; r_,z,c=f(q/Q,a); V.append((r_*math.cos(a),r_*math.sin(a),z)); C.append(c); K.append((a*2,q/Q*2,0))
    F=[(q*P+j,(q+1)*P+j,(q+1)*P+(j+1)%P,q*P+(j+1)%P) for q in range(Q) for j in range(P)]
    me=satt(nat(n,V,F),C,K); me.materials.append(m); return obj(n,me,None,loc,par=par)
fint=vmat('gradde',.38,.1,sss=.5,sssr=(1,.85,.7),sssk=.05,coat=.2,crough=.25,variation=.03,vskala=9,koord='o',farg='#efe6d3',bumps=[(9,.03,4),(46,.006,4)]); gr=fint
def quenelle(x,y,z,l,b,rz,m):
    p=random.uniform(0,30); return obj('q',klot('q',1,64,40,lambda v:(v.x*l*(1-.04*abs(v.x)),v.y*b*(1-.25*v.x*v.x)*(1+.03*math.sin(math.atan2(v.z,v.y)*7+p)),max(-.35,v.z)*b*.86*(1-.25*v.x*v.x)*(1+.03*math.sin(math.atan2(v.z,v.y)*7+p)+.05*nz(v.x*3,v.y*3,p)))),m,(x,y,z),(0,0,rz))
# 1. Löjrom i mörk skål med syrad grädde, gräslök och rödlök
tallrik(X[0],'skal',morkt)
def f(s_,a): k=1+.05*math.sin(3*a)+.035*math.sin(5*a+2)+.02*nz(math.cos(a)*4,math.sin(a)*4,2); r_=.84*s_**.8*k; h=.46-.24*s_**2.6+.03*nz(r_*math.cos(a)*4,r_*math.sin(a)*4,3)+.018*math.sin(r_*24+a); return r_,h if s_<1 else .16,lin('#ffffff')
yta_('gradde',40,140,f,fint,(X[0],0,0))
rom=[vmat('rom%d'%i,.08,.04,sss=.6,sssr=(1,.38,.08),sssk=.03,coat=.8,crough=.04,koord='o',farg=c,variation=.15,vskala=20) for i,c in enumerate(('#e2621a','#ea7a26','#d9520f'))]; RK=[]
for m in rom: q=klot('rom',.027,12,8,lambda v:(v.x,v.y*.96,v.z*.92)); q.materials.append(m); RK.append(q)
for i in range(4200):
    rr=math.sqrt(random.random()); a=random.uniform(0,6.283); R_=.50*(1+.09*math.sin(2*a+.5)+.07*math.sin(5*a)); topp=.45+.27*(1-rr**2.3)*(1+.22*nz(rr*math.cos(a)*2.5,rr*math.sin(a)*2.5,7)); z=topp-random.random()**1.6*.06; q=rr*R_
    obj('r',random.choice(RK),None,(X[0]+q*math.cos(a),q*math.sin(a),z),(random.random()*3,random.random()*3,0),sk=random.uniform(.8,1.12))
for i in range(60): a=random.uniform(0,6.283); q=random.uniform(.5,.78); obj('r',random.choice(RK),None,(X[0]+q*math.cos(a),q*math.sin(a),.46-.24*(q/.84)**3.2+.012),sk=random.uniform(.8,1.1))
gls=vmat('graslok',.35,sss=.3,sssr=(.5,1,.2),sssk=.02,coat=.2,koord='o',farg='#4f7f28',variation=.2,vskala=30); gl_=nat('gl',*(lambda n:([(rr*math.cos(6.283*j/n),rr*math.sin(6.283*j/n),z) for rr,z in ((.026,-.02),(.026,.02),(.019,.02),(.019,-.02)) for j in range(n)],[(k*n+j,k*n+(j+1)%n,((k+1)%4)*n+(j+1)%n,((k+1)%4)*n+j) for k in range(4) for j in range(n)]))(14)); gl_.materials.append(gls)
for i in range(46): a=random.uniform(0,6.283); q=random.choice((random.uniform(.05,.4),random.uniform(.5,.76))); z=(.45+.27*(1-(q/.5)**2.3)+.03) if q<.45 else .46-.24*(q/.84)**3.2+.03; obj('gl',gl_,None,(X[0]+q*math.cos(a),q*math.sin(a),z),(random.uniform(-1.3,1.3),random.uniform(-1.3,1.3),0),sk=random.uniform(.75,1.1))
rlm=vmat('rlok',.25,sss=.5,sssr=(1,.5,.8),sssk=.03,coat=.4,koord='o',farg='#a9527f',variation=.45,vskala=9)
for i in range(38): a=random.uniform(0,6.283); q=random.uniform(.54,.77); o=obj('rl',klot('rl',.03,4,3),rlm,(X[0]+q*math.cos(a),q*math.sin(a),.46-.24*(q/.84)**3.2+.02),(random.random()*6,random.random()*6,0),sk=(random.uniform(.6,1.2),.8,.55))
for i in range(3): dill(X[0]+[-.12,.1,.02][i],[-.1,.02,.12][i],.72,.36,[2.6,.5,1.6][i])
# 2. Pilgrimsmussla: brynt smör, blomkålskräm, rostad hasselnöt, örtolja
tallrik(X[1],'flat',porslin)
smor=genom(mat('smor','#e6aa4c',.03,trans=1,ior=1.42,bump=.002,bskala=9),'#efc67c'); prick=vmat('prick',.6,koord='o',farg='#4a2208',variation=.5,vskala=30)
yta_('smor',26,160,lambda s_,a:(s_*.86*(1+.09*math.sin(2*a+.6)+.06*math.sin(5*a)+.05*nz(math.cos(a)*3,math.sin(a)*3,4)),.103+.017*(1-s_**9),lin('#ffffff')),smor,(X[1],0,0))
pk=klot('pk',.012,7,5); pk.materials.append(prick); bub=genom(mat('bub','#f3d9a4',.02,trans=.9,ior=1.2),'#f6e6c4')
for i in range(260): a=random.uniform(0,6.283); q=.78*math.sqrt(random.random()); obj('pk',pk,None,(X[1]+q*math.cos(a),q*math.sin(a),.128),(0,0,a),sk=(random.uniform(.4,1.5),random.uniform(.4,1.1),.45))
bb=klot('bb',.02,14,8); bb.materials.append(bub)
for k in range(9):
    a0=random.uniform(0,6.283); q0=random.uniform(.55,.76)
    for i in range(16): a=a0+random.gauss(0,.12); q=q0+random.gauss(0,.05); obj('bb',bb,None,(X[1]+q*math.cos(a),q*math.sin(a),.129),sk=random.uniform(.25,.95)*(1,1,.6)[0])
def f(s_,a): q=s_**.75*(.62+.05*math.sin(3*a+1)+.04*math.sin(7*a)); return q,.13+.085*(1-s_**3)+.02*nz(q*math.cos(a)*5,q*math.sin(a)*5,1)+.012*math.sin(q*30+a),lin('#ffffff')
o=yta_('kram',36,120,f,fint,(X[1]-.02,.02,0)); o.scale=(1,.86,1)
STEK=R((0,'#2f1206'),(.2,'#6a300e'),(.42,'#a85f20'),(.62,'#cf9040'),(.82,'#e6bd78'),(1,'#f3dfb4')); KOTT=R((0,'#d9b98a'),(.35,'#ecd9b6'),(1,'#f6ecd6'))
mussm=vmat('mussla',.34,.12,sss=.45,sssr=(1,.72,.45),sssk=.07,coat=.35,crough=.16,variation=.10,vskala=(8,5,1),bumps=[((26,2.2,1),.016,5),((60,9,1),.007,4)])
stekm=vmat('stekyta',.40,.16,sss=.15,sssr=(1,.5,.2),sssk=.03,coat=.4,crough=.18,variation=.26,vskala=42,koord='o',bumps=[(26,.018,8),(85,.010,5)])
def mussla(x,y,z,r0,h,rot,lut):
    p=random.uniform(0,50); e=tom('mu',(x,y,z)); e.rotation_euler=(*lut,rot)
    kon=lambda a:1+.045*math.sin(2*a+p)+.03*math.sin(3*a+2*p)+.035*nz(math.cos(a)*2.4,math.sin(a)*2.4,p)
    def sida(s_,a): # uppifrån och ned: fibrer, spruckna kanter, stekrand upptill
        c,q=math.cos(a),math.sin(a); fib=nz(a*9,s_*1.2,p)+.6*nz(c*26,q*26,p+s_*.6); buk=1+.055*math.sin(math.pi*s_)-.05*s_**8-.045*(1-s_)**10; spr=kl(nz(c*9,q*9,p+9)-.32)*3*kl(1-s_*1.9)
        rr=r0*kon(a)*buk+.007*fib-.028*spr; brand=kl(1-(s_-.03+.06*nz(c*5,q*5,p+3))*8.5); t=.75+.35*nz(c*7,q*7,s_*2+p)+.18*fib-.4*spr
        return rr,h*(1-s_)-.006*spr,blanda(ramp(t,KOTT),ramp(.52+.4*nz(c*6,q*6,p)-.2*brand,STEK),brand**.8)
    yta_('mu',34,220,sida,mussm,(0,0,0),e)
    def topp(s_,a):
        c,q=math.cos(a),math.sin(a); rr=r0*kon(a)*.957*s_; X_,Y_=rr*c,rr*q; g=nz(X_*15,Y_*15,p); st=nz(X_*4.5,Y_*4.5,p+4); v=noise.voronoi(Vector((X_*13,Y_*13,p)))[0]; spr=kl(1-(v[1]-v[0])*9)*kl(nz(X_*3,Y_*3,p+7)*2.6+.15); kant=kl((s_-.80)*6)
        z_=h+.020*(1-s_**2)+.012*st+.007*g-.012*spr*(1-kant)-.018*kl((s_-.93)*14)**2
        return rr,z_,ramp(.50+.55*st+.30*g-.24*spr-.24*kant+.12*nz(X_*40,Y_*40,p),STEK)
    yta_('st',44,200,topp,stekm,(0,0,0),e); return e
for i,(dx,dy,s_) in enumerate([(-.34,.10,1),(.33,.20,.93),(.03,-.36,.97)]): mussla(X[1]+dx,dy,.195,.315*s_,.25*s_,i*2.1,[(.05,-.06),(-.03,.07),(.09,.02)][i])
notm=vmat('not',.5,.1,sss=.2,sssr=(1,.6,.3),sssk=.03,coat=.12,koord='o',farg='#d3a566',variation=.3,vskala=14,bumps=[(26,.014,5)]); notk=vmat('notk',.6,koord='o',farg='#7a4318',variation=.4,vskala=26,bumps=[(40,.01,4)])
def not_(x,y,z,r_,rot): # halv hasselnöt, snittytan uppåt
    k=klot('n',r_,32,20,lambda v:(v.x*1.12,v.y,min(v.z,0) if v.z>-.0 else v.z)); obj('n',k,notk,(x,y,z),rot); 
    e=yta_('ns',12,48,lambda s_,a:(r_*.97*s_*(1.06+.06*math.cos(2*a)),.003-.012*kl(1-s_*3.2),lin('#ffffff')),notm,(x,y,z)); e.rotation_euler=rot
for x_,y_,r_ in ((-.70,-.24,.075),(-.60,-.38,.07),(.66,-.16,.075),(.55,.55,.07),(-.12,.52,.075)): not_(X[1]+x_,y_,.17,r_,(random.uniform(-.7,.5),random.uniform(-.5,.5),random.uniform(0,6)))
FL=smulor('notkross','#b9803f',.03)
for i in range(70): a=random.uniform(0,6.283); q=random.uniform(.3,.8); stro(FL,X[1]+q*math.cos(a),q*math.sin(a),.155,random.uniform(.35,1))
for i in range(22): a=random.gauss(-.9,.9) if i%3 else random.uniform(0,6.28); q=random.uniform(.84,1.06); droppe(X[1]+q*math.cos(a),q*math.sin(a),.106,random.uniform(.012,.042),olja)
for x_,y_,z_,s_,v,ro in ((-.34,.12,.46,.30,.4,False),(.31,.2,.44,.27,2.3,True),(.04,-.34,.45,.30,-.5,False),(0,.05,.2,.36,1.8,True),(-.62,-.05,.16,.24,3.5,False)): kvist(X[1]+x_,y_,z_,s_,v,ro)
# 3. Betor som en ros: papperstunna skivor virade runt mitten
tallrik(X[2],'skal',porslin)
betm=vmat('beta',.24,.08,sss=.4,sssr=(1,.18,.25),sssk=.045,coat=.4,crough=.14,variation=.10,vskala=(14,14,1),bumps=[((30,30,1),.006,4)])
B1=R((0,'#3d0618'),(.5,'#6c0f2c'),(1,'#96203f')); B2=R((0,'#b8305a'),(.42,'#d9698a'),(.58,'#f0d5d3'),(1,'#f6e6df')); B3=R((0,'#c9781a'),(.5,'#e09a2e'),(1,'#f0bf5c'))
def kronblad(a0,ro,z0,H_,W_,lut,K,ring,ph):
    def f(u,v):
        b=(u-.5)*2; top=max(0,1-abs(b)**2.3)**.5; h=v*top*H_; d=math.hypot(b*W_,h)/max(W_,H_); rf=ro+.045*b+lut*(v*top)**1.7*(1+.25*nz(b*2,v,ph))+.020*nz(b*3.5,v*2,ph+4)*v+.05*lut*kl(v*top-.72)*3.5
        t=a0+b*W_/max(.09,ro+.35*lut*v); w=.5+.5*math.sin(d*ring+.7*nz(b*2,v*2,ph)); t_=w*(.75 if K is B2 else .38)+.28+.22*nz(b*3,v*3,ph)-.15*(v*top>.93)
        return (rf*math.cos(t),rf*math.sin(t),z0+h),ramp(t_ if K is not B2 else kl(w*1.2-.1),K),(b*W_+ph,h,0)
    rut('kb',30,15,f,betm,None,(X[2],0,0),tj=.011)
n=40
for i in range(n):
    q=i/(n-1); K=B1 if i<9 else (B2 if i%5 in (1,) else B3 if i%7==3 else B1); kronblad(i*2.399+random.uniform(-.12,.12),.035+.50*q**.85,.27-.03*q,.50-.24*q+random.uniform(-.02,.02),.15+.17*q,.05+.30*q**1.3,K,30 if K is B2 else 24,random.uniform(0,80))
saft=genom(mat('saft','#7d0f2c',.03,trans=.6,ior=1.36),'#8a2038'); yta_('saft',20,140,lambda s_,a:(s_*.76*(1+.04*math.sin(3*a)+.03*math.sin(5*a+1)),.215+.03*(1-s_**9),lin('#ffffff')),saft,(X[2],0,0))
for i in range(6): a=i*1.047+.5; o=quenelle(X[2]+.70*math.cos(a),.70*math.sin(a),.265,.085,.06,a+1.2+random.uniform(-.4,.4),fint)
VN=smulor('valnot','#9a6433',.05)
for i in range(46): a=random.uniform(0,6.283); q=random.uniform(.58,.80); stro(VN,X[2]+q*math.cos(a),q*math.sin(a),.265,random.uniform(.3,1.05))
for i in range(5): a=i*1.257+.1; dill(X[2]+.66*math.cos(a),.66*math.sin(a),.29,.30,a+random.uniform(-.8,.8))
for i in range(4): a=i*1.57+.85; kvist(X[2]+.62*math.cos(a),.62*math.sin(a),.25,.27,a,True)
for i in range(16): a=random.uniform(0,6.28); q=random.uniform(.70,.80); droppe(X[2]+q*math.cos(a),q*math.sin(a),.25,random.uniform(.010,.026),olja)
# 4. Solen: spegelglaserad havtorn och vit choklad på smul
tallrik(X[3],'flat',morkt)
sol=mat('sol','#f08a12',.05,sss=.45,sssr=(1,.4,.06),sssk=.12,coat=.9,ram=[(.35,'#e8760a'),(.65,'#f29a1c')],skala=1.1,det=3,bump=.004,bskala=3)
def f(v):
    a=math.atan2(v.y,v.x); z=v.z; q=math.hypot(v.x,v.y); w=1
    if z<-.12: w=1+.05*kl((-.12-z)*5)*(1+.9*math.sin(5*a+1)*nz(math.cos(a)*2,math.sin(a)*2,3)) # glasyren samlas nedtill
    return (v.x*w,v.y*w,max(z*.93,-.40))
obj('sol',klot('sol',.47,128,80,f),sol,(X[3],0,.565))
SM=smulor('smul','#a8713a',.05)+smulor('smul2','#7c4a20',.045,antal=3)+smulor('smul3','#d2a566',.035,antal=3)
for i in range(900): q=.72*random.random()**.6; a=random.uniform(0,6.28); q*=1+.12*math.sin(3*a+.5); stro(SM,X[3]+q*math.cos(a),q*math.sin(a),.125+random.random()*.085*kl(1.25-q/.72),random.uniform(.25,1.15))
for i in range(40): q=random.uniform(.75,1.15); a=random.uniform(0,6.28); stro(SM,X[3]+q*math.cos(a),q*math.sin(a),.115,random.uniform(.12,.45))
bar=vmat('havtorn',.22,.08,sss=.5,sssr=(1,.45,.08),sssk=.04,coat=.5,crough=.1,koord='o',farg='#e8820f',variation=.22,vskala=26,bumps=[(70,.003,3)]); hk=klot('hk',.075,28,18,lambda v:(v.x*.86,v.y*.86,v.z*1.12*(1-.10*kl((abs(v.z)-.055)*40)))); hk.materials.append(bar); hs=klot('hs',.012,8,5); hs.materials.append(prick)
for i,(a,q) in enumerate(((-.5,.74),(-.72,.80),(-.55,.90),(2.5,.76),(2.75,.82),(3.6,.80),(1.1,.78),(4.5,.86),(4.72,.80))):
    rot=(random.uniform(.9,1.6),0,random.uniform(0,6)); s_=random.uniform(.85,1.1); o=obj('hk',hk,None,(X[3]+q*math.cos(a),q*math.sin(a),.185),rot,sk=s_); obj('hs',hs,None,(0,0,.082),par=o)
choklad=vmat('vit',.36,.06,sss=.4,sssr=(1,.8,.5),sssk=.04,coat=.15,koord='o',farg='#f3e2b6',variation=.03,vskala=6)
for i,(a,q,s_,hj) in enumerate(((.30,.60,.20,.46),(2.25,.58,.18,.40),(5.35,.62,.13,.28))):
    ph=i*13.1 # tunna, brutna flagor med ojämn kant och svag böj
    def f(u,v): b=(v-.5)*2; w=s_*(1-.80*u**1.2)*(1+.35*nz(u*3,ph)+.10*nz(u*11,ph+2)); y=b*w+.25*s_*u*math.sin(ph); return (.55*b*b*s_*.5+.10*math.sin(u*2.5+ph)*hj+.006*nz(u*9,b*4,ph),y,u*hj*(1+.12*b*math.sin(ph*2)+.06*nz(b*3,ph))),lin('#ffffff'),(u,v,0)
    rut('flaga',26,16,f,choklad,None,(X[3]+q*math.cos(a),q*math.sin(a),.15),(0,.22,a),tj=.016)
for i in range(9): a=2*math.pi*i/9+.2; q=1.02+.03*(i%3); o=obj('kram',klot('kr',1,32,20,lambda v:(v.x*(1-.55*kl(v.z)),v.y*(1-.55*kl(v.z)),max(v.z,-.2)*1.05)),fint if i%3 else sol,(X[3]+q*math.cos(a),q*math.sin(a),.125),sk=.035+.012*(i%3))
guld=mat('guld','#d9a441',.22,metal=1,bump=.03,bskala=22); me=nat('g',[((i/7-.5)*.2+random.uniform(-.012,.012),(j/5-.5)*.13+random.uniform(-.012,.012),.012*random.random()-.9*(((i/7-.5)*.2)**2+((j/5-.5)*.13)**2)) for i in range(8) for j in range(6)],[(i*6+j,(i+1)*6+j,(i+1)*6+j+1,i*6+j+1) for i in range(7) for j in range(5) if (i,j) not in ((0,0),(6,4),(0,4),(6,0),(3,4))]); obj('g',me,guld,(X[3]-.03,-.10,1.0),(.21,-.05,.4)); kvist(X[3]+.02,.05,.99,.22,.8)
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
    yta((x-1.8,2.2,5.2),(x,0,.3),1.1,205,'#ffdcb4').data.shape='DISK'; fyll=yta((x+2.6,-3.0,4.2),(x,0,.3),2.4,66,'#ffe9d2'); fyll.visible_glossy=False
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
                    stall(L[i],f=='p'); rendera(fil,w,h,24)
    else:
        for t in map(float,a[1].split(',')): stall(t,a[0]=='p'); rendera(f'/tmp/k3d/prov-{a[0]}{int(t*1000):04d}.png',*((800,450) if a[0]=='l' else (360,640)),24)
