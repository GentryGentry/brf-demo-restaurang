# Gatukökets film: en kebab i bröd som sprängs isär lager för lager och sätts ihop igen.
from mat import *
random.seed(11); S=ren(); S.view_settings.look='AgX - Punchy'; S.view_settings.exposure=.42
S.cycles.denoising_prefilter='ACCURATE'; S.cycles.adaptive_threshold=.04
LAG=[tom('lag%d'%i) for i in range(8)]
# ---- Bröd: jäst degbröd med fingerhål, bruna åsar, blåsor, sesam och svartkummin ----
SK=R((0,'#f3dfb4'),(.28,'#ecc98c'),(.46,'#d99a4e'),(.62,'#b56a28'),(.8,'#7c3d15'),(1,'#33170a'))
skorpa=vmat('skorpa',.52,.14,sss=.12,sssr=(1,.5,.25),sssk=.05,coat=.12,crough=.35,koord='o',variation=.16,vskala=38,bumps=[(26,.016,8),(95,.006,4)])
inkram=vmat('inkram',.85,.1,sss=.4,sssr=(1,.75,.5),sssk=.07,koord='o',variation=.08,vskala=20,bumps=[(24,.03,6),(70,.012,4)])
def brod(upp,par):
    seg,ri=420,210; V=[];C=[];s0=3 if upp else 9; Rb=1.62; H=[]
    for i in range(ri+1):
        fi=math.pi*i/ri; rr=math.sin(fi); c=math.cos(fi)
        for j in range(seg):
            t=2*math.pi*j/seg; x,y=rr*math.cos(t),rr*math.sin(t); kant=1+.03*math.sin(3*t+1+s0)+.018*math.sin(5*t+s0)+.02*nz(2*math.cos(t),2*math.sin(t),s0)
            X,Y=x*Rb*kant,y*Rb*kant; ute=(c>0)==upp; pl=abs(c)**(.72 if upp else .8)
            stor=nz(X*1.15,Y*1.15,s0); mel=nz(X*3.1,Y*3.1,s0+4); fin=nz(X*9,Y*9,s0+c*2); d=0
            if ute:
                if upp:
                    a=.62*X+.79*Y+.10*stor; b=.79*X-.62*Y+.12*mel; g=(abs(math.sin(a*2.9))*abs(math.sin(b*2.9)))**.55; d=.085*(g-.6)*kl((1-rr)*3.2+.15) # intryckta fingerhål med åsar emellan
                v=noise.voronoi(Vector((X*4.2,Y*4.2,s0)))[0][0]; bl=kl((.30-v)/.30)*kl(nz(X*2,Y*2,s0+20)*3); d+=.035*bl+.055*stor+.022*mel+.007*fin
                z=pl*(.60 if upp else .50)+d
                br=.45+.42*stor+.30*mel+.16*fin+3.0*d*(1 if upp else .4)+.42*bl**2+.12*kl(1-rr)
                br-=(.34*kl(1-abs(c)*3.2) if upp else -.10)  # ljus rand runt sidan
                br+=.9*kl(nz(X*5,Y*5,s0+40)-.25)*kl(abs(c)*3-.9)
                mjol=kl(nz(X*14,Y*14,s0+60)*2-.35)*kl(nz(X*1.6,Y*1.6,s0+70)*2.4); f=blanda(ramp(br,SK),lin('#f6ead0'),.55*mjol)
            else:
                v=noise.voronoi(Vector((X*7,Y*7,s0+5)))[0][0]; v2=noise.voronoi(Vector((X*17,Y*17,s0+5)))[0][0]; inne=kl((1-rr)*9)
                por=kl((.34-v)/.34)*kl(nz(X*2.4,Y*2.4,s0+9)*2+.5); z=.06*pl+(.025*stor-.075*por-.018*kl((.4-v2)/.4))*inne; f=blanda(blanda(lin('#f3e0b6'),lin('#d9b77c'),kl(.9*por+.3*mel)),ramp(.4+.4*mel,SK),1-kl(inne*1.4-.1))
            V.append((X,Y,z if (c>0) else -z)); C.append(f); H.append(ute)
    F=[(i*seg+j,(i+1)*seg+j,(i+1)*seg+(j+1)%seg,i*seg+(j+1)%seg) for i in range(ri) for j in range(seg)]
    me=satt(nat('brod',V,F),C); me.materials.append(skorpa); me.materials.append(inkram)
    for p in me.polygons: p.material_index=0 if H[p.vertices[0]] else 1
    o=obj('brod',me,None,par=par); me.update()
    if upp:
        Z=[v for v in me.vertices if v.normal.z>.35 and v.co.z>.12]; 
        for n,antal,m,form in ((0,330,sesam,(.5,.33,.2)),(1,95,kummin,(.42,.26,.24))):
            for v in random.sample(Z,antal):
                if n==0 and nz(v.co.x*1.4,v.co.y*1.4,8)<-.22: continue
                obj('fro',m,None,v.co+v.normal*.006,(v.normal.to_track_quat('Z','Y').to_matrix()@Matrix.Rotation(random.random()*6.28,3,'Z')).to_euler(),par,sk=random.uniform(.72,1.0))
    return o
sm=vmat('sesam',.45,sss=.4,sssr=(1,.7,.4),sssk=.02,coat=.2,koord='o',farg='#e3bd7c',variation=.3,vskala=14); km=vmat('kummin',.55,sss=0,koord='o',farg='#15110f',variation=.5,vskala=60)
sesam=klot('sesam',1,14,8,lambda v:(v.x*.047*(1+.35*v.x),v.y*.027,v.z*.014)); sesam.materials.append(sm)
kummin=klot('kummin',1,10,6,lambda v:(v.x*.034,v.y*.017*(1-.4*v.x),v.z*.017)); kummin.materials.append(km)
# ---- Kött: tunna skivor från spettet, fibrer på längden, brända kanter, saft ----
KR=R((0,'#260d06'),(.2,'#5c2710'),(.42,'#96501f'),(.64,'#b8753a'),(.84,'#c79266'),(1,'#dcb792'))
kott=vmat('kott',.42,.2,sss=.14,sssr=(1,.35,.2),sssk=.05,coat=.45,crough=.18,variation=.24,vskala=(9,30,1),bumps=[((4,34,1),.014,7),((34,46,1),.014,6)])
def kottlager(par,n,R0,seed):
    random.seed(seed)
    for k in range(n):
        liten=random.random()<.3; L=random.uniform(.28,.5) if liten else random.uniform(.5,1.05); B=random.uniform(.14,.26) if liten else random.uniform(.2,.38); ph=random.uniform(0,90); kr=random.uniform(.25,1.0)*random.choice((-1,1)); vr=random.uniform(-.9,.9); ton=random.uniform(-.16,.14)
        def f(u,v,L=L,B=B,ph=ph,kr=kr,vr=vr,ton=ton):
            a,b=u-.5,(v-.5)*2; bredd=B*(1-.45*(2*a)**4)*(1+.45*nz(u*3.4*L,ph)); riv=.022*nz(u*17*L,ph+3+b*2)*abs(b)**3+.11*nz(u*5*L,ph+(5 if b>0 else 11))*abs(b)**4
            y=b*bredd/2+riv; x=a*L+.05*nz(v*4,ph+7)*(abs(a)*2)**6+.03*nz(v*9,ph+17)*(abs(a)*2)**5
            z=kr*.75*a*a*L+.13*nz(u*2.6*L,b*.7,ph)+.05*nz(u*8*L,b*2.6,ph)+.018*nz(u*19*L,b*6,ph)+.10*b*b*bredd*math.sin(ph)+.014*nz(b*9,u*1.5,ph)
            q=vr*a; y,z=y*math.cos(q)-z*math.sin(q),y*math.sin(q)+z*math.cos(q)
            kant=max(abs(b)**5,(abs(a)*2)**9); fib=nz(b*7,u*2.2*L,ph); fet=kl(nz(b*2.4,u*1.1,ph+30)*3-1.0)
            t=.60+ton+.66*nz(u*2.9*L,b*1.2,ph+9)+.05*fib+.42*nz(u*9*L,b*3.5,ph+60)-.42*kant*kl(.55+1.4*nz(u*4*L,b,ph+44)); c=blanda(ramp(t,KR),lin('#e6c9a0'),.65*fet*(1-kant))
            return (x,y,z),c,(u*L+ph,v*B*2+ph,0)
        a=random.uniform(0,6.28); r=R0*math.sqrt(random.random())*(1.06 if liten else 1); h=(1-(r/R0)**2)*.36
        rut('kott',10 if liten else 30,9 if liten else 13,f,kott,par,(r*math.cos(a),r*math.sin(a),random.uniform(-.03,1)*h+.02),(random.uniform(-.4,.4),random.uniform(-.4,.4),random.uniform(0,6.28)),tj=random.uniform(.02,.042))
# ---- Sallad: krusig kant, ljus mittnerv ----
SR=R((0,'#f2f5d6'),(.3,'#d8e9a0'),(.55,'#a9d257'),(.8,'#78b033'),(1,'#4c8a20'))
sallad=vmat('sallad',.36,.1,sss=.45,sssr=(.45,1,.12),sssk=.05,coat=.3,crough=.2,variation=.14,vskala=16,bumps=[((9,16,1),.03,5),(40,.008,3)])
def salladlager(par,n,R0,seed):
    random.seed(seed)
    for k in range(n):
        L=random.uniform(.8,1.45); B=random.uniform(.5,.85); ph=random.uniform(0,60)
        def f(u,v,L=L,B=B,ph=ph):
            a=u-.5; w=B*(math.sin(math.pi*kl(.12+.82*u))**.6); kant=v**3; rys=.10*kant*math.sin(u*19*L+ph+4*nz(u*4,ph))*(.6+nz(u*7,ph+3))+.035*kant*math.sin(u*47*L+ph+3*nz(u*9,ph))
            ner=kl(1-abs(((u*7*L+v*2.1)%1)-.5)*9)*(1-v)*.5; x=a*L+.05*kant*nz(u*22,ph); y=(v-.25)*w+.05*kant*nz(u*30,ph+5); z=rys+.13*nz(u*3,v*2,ph)+.05*nz(u*9,v*8,ph)+.22*v*v-.02*ner
            return (x,y,z),ramp(.10+.62*v+.24*nz(u*4,v*4,ph)-.45*ner+.22*kant,SR),(u*L+ph,v*B+ph,0)
        a=random.uniform(0,6.28); r=R0*math.sqrt(random.uniform(.12,1)); rut('sallad',72,16,f,sallad,par,(r*math.cos(a),r*math.sin(a),random.uniform(-.05,.09)),(random.uniform(-.25,.2),random.uniform(-.2,.2),a-1.57+random.uniform(-.7,.7)),tj=.012)
# ---- Tomat och gurka: snittytor med kammare, gelé och kärnor ----
tomat=vmat('tomat',.22,.12,sss=.35,sssr=(1,.22,.1),sssk=.07,coat=.55,crough=.08,koord='o',variation=.12,vskala=26,bumps=[(34,.010,4)])
tskal=vmat('tskal',.16,.05,sss=.2,sssr=(1,.15,.08),sssk=.05,coat=.6,koord='o',farg='#a81206',variation=.12,vskala=8)
gele=vmat('gele',.08,.04,sss=.3,sssr=(1,.4,.15),sssk=.05,coat=1,koord='o',farg='#d9843c',variation=.2,vskala=20); tk=klot('tk',1,12,8,lambda v:(v.x*.029,v.y*.019*(1-.35*v.x),v.z*.010)); tk.materials.append(gele)
def tomatskiva(par,x,y,z,r,rot):
    n=random.choice((4,5,5,6)); ph=random.uniform(0,6); s=random.uniform(0,50); G=[]
    def kam(rr,t):
        w=t+.16*nz(rr*3,t,s); q=abs(math.sin(n/2*w+ph)); return kl((q-.42)*5)*kl((rr-.27-.06*nz(math.cos(t)*2,math.sin(t)*2,s))*11)*kl((.83-rr+.04*nz(math.cos(t)*3,math.sin(t)*3,s+4))*13)
    def f(rr,t):
        g=kam(rr,t); str_=nz(rr*4,t*13,s); k=1+.03*math.sin(3*t+ph)+.02*math.sin(5*t+2*ph)
        c=blanda(ramp(.55+.5*str_-.35*kl((.24-rr)*5)+.4*kl((rr-.9)*10),R((0,'#f0b79a'),(.4,'#e8745a'),(.7,'#d8412b'),(1,'#b61f10'))),blanda(lin('#c63a14'),lin('#d9701f'),kl(.5+nz(rr*7,t*3,s+8))),g)
        return k,-.026*g+.006*str_+.02*math.sin(2*t+ph)*rr,c
    o=polar('tomat',r,34,150,f,tomat,tskal,.075,par,(x,y,z),(random.uniform(-.1,.1),random.uniform(-.1,.1),rot))
    for _ in range(55):
        rr=random.uniform(.3,.8); t=random.uniform(0,6.283)
        if kam(rr,t)>.75: obj('tk',tk,None,(r*rr*math.cos(t),r*rr*math.sin(t),.024),(random.uniform(-.3,.3),random.uniform(-.3,.3),t+random.uniform(-.7,.7)),o,sk=random.uniform(.75,1.1))
gurka=vmat('gurka',.2,.1,sss=.5,sssr=(.7,1,.35),sssk=.08,coat=.5,crough=.08,koord='o',variation=.07,vskala=30,bumps=[(38,.008,4)])
gskal=vmat('gskal',.32,.1,sss=.1,sssr=(.4,1,.2),sssk=.03,coat=.35,koord='o',farg='#1d4a14',variation=.45,vskala=(9,9,2),bumps=[(16,.02,4)])
def gurkskiva(par,x,y,z,r,rot):
    s=random.uniform(0,50)
    def f(rr,t):
        c=ramp(rr,R((0,'#dfe9ae'),(.5,'#d3e39a'),(.62,'#e3edc0'),(.88,'#cfe39a'),(.96,'#93bf4c'),(1,'#5c9330'))); fro=0
        for l in range(3):
            w=((t/(2*math.pi)*18+l*.33)%1-.5); q=rr-(.24+.12*l); fro=max(fro,kl(1-((w/.30)**2+(q/.055)**2)))
        c=blanda(c,lin('#f3f0cf'),.9*fro**.5) if fro else blanda(c,lin('#b9cf6c'),.45*kl(1-abs(rr-.36)*4.5)); return 1+.02*math.sin(3*t+s),.007*fro-.010*kl(1-abs(rr-.36)*4)+.012*math.sin(2*t+s)*rr,c
    polar('gurka',r,34,144,f,gurka,gskal,.055,par,(x,y,z),(random.uniform(-.14,.14),random.uniform(-.14,.14),rot))
# ---- Rödlök: tunna strimlor med lila skal ----
lok=vmat('lok',.2,.08,sss=.5,sssr=(1,.6,.8),sssk=.05,coat=.5,crough=.1,variation=.12,vskala=(3,24,1),bumps=[((2,60,1),.006,3)])
def lokring(par):
    q=random.uniform(.24,.5); b=random.uniform(2.2,5.4); h=random.uniform(.06,.12); ph=random.uniform(0,60); a0=random.uniform(0,6.28)
    def f(u,v):
        t=a0+b*u; r=q*(1+.10*nz(u*2.2,ph)); s=math.sin(math.pi*kl(u*1.0,.02,.98))**.25; z=(v-.5)*h*s+.07*nz(u*2.6,ph+5); r+=.03*(v-.5)
        return (r*math.cos(t),r*.9*math.sin(t),z),ramp(v+.25*nz(u*9,v*2,ph),R((0,'#f3e6ea'),(.45,'#e9cfdb'),(.72,'#b9668f'),(1,'#6d1c4c'))),(u*b*q+ph,v*h*3,0)
    a=random.uniform(0,6.28); r=random.uniform(.1,1.0); rut('lok',52,7,f,lok,par,(r*math.cos(a),r*math.sin(a),random.uniform(-.02,.16)),(random.uniform(-.7,.7),random.uniform(-.7,.7),0),tj=.022)
FR=R((0,'#7f8f18'),(.5,'#b9c23a'),(1,'#dcd96c')); fefm=vmat('fef',.26,.1,sss=.35,sssr=(.9,1,.2),sssk=.07,coat=.45,crough=.12,variation=.12,vskala=12,bumps=[((5,18,1),.02,4)]); stj=vmat('stj',.5,koord='o',farg='#5d7426',variation=.3)
def feferoni(par,loc,rz):
    ph=random.uniform(0,50)
    def f(u,v):
        t=2*math.pi*v; r=.115*(math.sin(math.pi*kl(.1+u*.88))**.5)*(1-.5*u)*(1+.16*nz(u*7,math.cos(t),math.sin(t)+ph)+.05*math.sin(3*t+u*4)); x=(u-.5)*1.15
        return (x,r*math.cos(t)+.16*math.sin(u*3.2),r*math.sin(t)*.85+.05*math.sin(u*5)),ramp(.55+.6*nz(u*3,math.cos(t),ph)+.2*math.sin(t),FR),(u*3+ph,v*3,0)
    o=rut('fef',40,18,f,fefm,par,loc,(0,.1,rz)); ror('stj',[(-.55,.03,0),(-.68,-.02,.03),(-.82,0,.08)],.026,stj,o,taper=[1.5,.9,1.1])
# ---- Såser: ringlade för hand, med örter och chiliflingor ----
vits=vmat('vits',.3,.08,sss=.35,sssr=(1,.85,.7),sssk=.05,coat=.35,crough=.15,koord='o',farg='#efe6d2',variation=.05,vskala=10,bumps=[(13,.018,4)])
rods=vmat('rods',.2,.1,sss=.15,sssr=(1,.15,.05),sssk=.04,coat=.7,crough=.08,koord='o',farg='#c21c08',variation=.35,vskala=26,bumps=[(30,.02,5)])
ort=vmat('ort',.6,koord='o',farg='#3c5a1c',variation=.4); flinga=vmat('flinga',.4,coat=.3,koord='o',farg='#c43a0c',variation=.4); frok=vmat('frok',.5,koord='o',farg='#e5b868',variation=.2)
fl=lambda m,a,b:(lambda q:(q.materials.append(m),q)[1])(nat('fl',[(-a,-b*.6,0),(a*.7,-b,.004),(a,b*.5,0),(-a*.4,b,.006)],[(0,1,2,3)],False))
def ringla(par,m,r,seed,n,R0,specks):
    random.seed(seed); P=[]; x0=random.uniform(0,9)
    for i in range(n*26):
        t=i/(n*26-1); x=-R0+2*R0*t; b=math.sqrt(max(0,R0*R0*1.05-x*x)); y=b*math.sin(t*n*math.pi+.4)*.92; x+=.12*nz(t*18,x0); y+=.10*nz(t*22,x0+5); k=r*(1+.55*nz(t*30,x0+9)); P.append((x,y,.05*nz(t*26,x0+2)-.10*(x*x+y*y)/R0**2,k))
        if random.random()<.10: P+= [(x+random.uniform(-.05,.05),y+random.uniform(-.05,.05),P[-1][2]-.05*q,k*(1-.12*q)) for q in range(1,random.randint(2,5))]
    for _ in range(3): a=random.uniform(0,6.28); q=random.uniform(.2,1.05)*R0; P.append((q*math.cos(a),q*math.sin(a),-.05,r*random.uniform(.5,1.1)))
    bollar('sas',P,m,par,.03,lambda v:(v.x,v.y,v.z*.8),specks)
# 0 bröd nere, 1 sallad, 2 kött, 3 vit sås, 4 tomat och gurka, 5 lök och feferoni, 6 röd sås, 7 bröd uppe
brod(False,LAG[0]); salladlager(LAG[1],19,1.20,3); kottlager(LAG[2],330,1.32,5); ringla(LAG[3],vits,.085,7,7,1.12,[(fl(ort,.02,.011),70,.02)])
random.seed(2)
for i in range(5): a=i*1.257+.3; tomatskiva(LAG[4],.86*math.cos(a),.86*math.sin(a),.03*(i%2),.50+.03*(i%3),i*1.1)
for i in range(6): a=i*1.047+.9; gurkskiva(LAG[4],.62*math.cos(a)*(1 if i%2 else 1.75),.62*math.sin(a)*(1 if i%2 else 1.75),.14+.03*(i%3),.33+.02*(i%2),i*.7)
for i in range(24): lokring(LAG[5])
for i in range(3): a=[-.5,1.9,3.9][i]; feferoni(LAG[5],(.62*math.cos(a),.62*math.sin(a),.2),a+1.2)
ringla(LAG[6],rods,.07,9,6,1.05,[(fl(flinga,.022,.015),90,.02),(fl(frok,.014,.012),50,.02)]); brod(True,LAG[7])
IHOP=[.07,.16,.28,.60,.80,.93,1.08,1.10]; ISAR=[-2.35,-1.80,-1.10,-.36,.12,.72,1.28,1.75]
# Studio: ett hårt sidoljus bakifrån som visar strukturen, svag fyllning framifrån
S.render.film_transparent=True; S.render.image_settings.color_mode='RGBA'
w=S.world.node_tree.nodes['Background']; w.inputs[0].default_value=(1,.84,.52,1); w.inputs[1].default_value=.30
yta((-4.6,1.6,5.2),(0,0,.1),1.1,820,'#fff0d8'); yta((-2.5,-6.5,3.4),(0,0,0),2.2,620,'#fff1de'); yta((5.5,3.5,3.2),(0,0,0),1.6,520,'#ffe2b0'); yta((2,-6.5,-3),(0,0,0),5,150,'#ffe08a')
VR=tom('vrid')
for l in LAG: l.parent=VR
def stall(t,port):
    o=mj(-.10,.30,t)*(1-mj(.70,.93,t)); o0=mj(-.10,.30,0); o=max(0,(o-o0)/(1-o0)) if t<.5 else o
    tryck=mj(.90,.95,t)*(1-mj(.95,1.0,t))
    for i,l in enumerate(LAG):
        l.location.z=IHOP[i]*(1-.10*tryck)+(ISAR[i]-IHOP[i]+.55)*o-.55; l.rotation_euler.z=o*(.22*(i%2*2-1))+t*.35
    VR.rotation_euler=(0,.10*(1-o)-.05,-.25+t*1.1)
    z=mj(-.1,.3,t)*(1-mj(.7,.95,t)); av=9.2+5.0*z-1.0*mj(.8,1,t); h=2.0+.7*z
    if port: kamera((0,-av*.86,h),(0,0,-.3*z),50,(0,-.10)); 
    else: kamera((0,-av,h),(0,0,-.32*z),50,(-.19,0))
def lista(port,N):
    return [round(i/(N-1),4) for i in range(N)]
if __name__=='__main__':
    import sys,time,json,os
    a=sys.argv[1:]
    if a[0]=='allt':
        for f,N,w_,h_ in (('l',110,1120,630),('p',90,576,1024)):
            L=lista(f=='p',N); json.dump(L,open(f'/tmp/k3d/kebab-{f}.json','w'))
            for steg in (4,2,1):
                for i in range(0,N,steg):
                    fil=f'/tmp/k3d/ut/kebab-{f}{i:03d}.png'
                    if os.path.exists(fil): continue
                    stall(L[i],f=='p'); rendera(fil,w_,h_,24)
    else:
        for t in map(float,a[1].split(',')): T=time.time(); stall(t,a[0]=='p'); rendera(f'/tmp/k3d/kprov-{a[0]}{int(t*1000):04d}.png',*((800,450) if a[0]=='l' else (360,640)),20); print('TID',round(time.time()-T,1),flush=True)
