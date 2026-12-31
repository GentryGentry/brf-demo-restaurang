# Gatukökets film: en kebab i bröd som sprängs isär lager för lager och sätts ihop igen.
from bas import *
random.seed(11); S=ren(); S.view_settings.look='AgX - Punchy'
BG='#f2c500'
br=mat('brod','#e2b77a',.62,sss=.25,sssr=(1,.6,.3),sssk=.08,ram=[(.30,'#7a3c12'),(.40,'#c07a35'),(.52,'#e3b070'),(.70,'#f1d3a0')],skala=1.7,det=9,bump=.022,bskala=11)
smula=mat('smula','#f4e2bd',.8,sss=.4,sssk=.1,ram=[(.3,'#e6c994'),(.65,'#f8ebcf')],skala=6,bump=.03,bskala=20)
S.view_settings.exposure=.35
kott=mat('kott','#9a5a2a',.5,sss=.2,sssr=(1,.45,.25),sssk=.06,coat=.18,ram=[(.30,'#35150a'),(.41,'#7d3e17'),(.54,'#b8713a'),(.72,'#dda566')],skala=2.6,det=10,bump=.03,bskala=14)
sallad=mat('sallad','#8fc03a',.35,sss=.5,sssr=(.4,1,.1),sssk=.08,coat=.25,ram=[(.3,'#4f8a1d'),(.5,'#8fc53a'),(.75,'#dcecA0')],skala=1.5,bump=.02,bskala=9)
lok=mat('lok','#b04a7c',.2,sss=.5,sssr=(1,.4,.7),sssk=.08,coat=.5,ram=[(.35,'#8a2a5c'),(.6,'#e2b3cc')],skala=2.5)
gurka=mat('gurka','#cfe39a',.25,sss=.6,sssr=(.6,1,.3),sssk=.1,coat=.5,ram=[(.35,'#b4d06c'),(.65,'#e4f0bd')],skala=5); skal=mat('skal','#2f5f1c',.3,coat=.5)
fef=mat('fef','#c6d23a',.22,sss=.4,sssr=(.8,1,.2),sssk=.08,coat=.7,ram=[(.35,'#a3b522'),(.65,'#dde36a')],skala=2)
vits=mat('vits','#fbf6ea',.22,sss=.6,sssk=.08,coat=.6); rods=mat('rods','#c3200c',.12,sss=.25,sssr=(1,.2,.1),sssk=.06,coat=.9,ram=[(.35,'#a01406'),(.65,'#d8391a')],skala=8)
skalt=mat('tskal','#d3210f',.12,sss=.3,sssr=(1,.2,.1),sssk=.08,coat=.8)
# tomatskivans snitt: kött, kammare med gelé och kärnor
def tomatmat():
    m=mat('tomat','#e0402a',.16,sss=.45,sssr=(1,.25,.12),sssk=.1,coat=.7); N=m.node_tree.nodes; L=m.node_tree.links; at=N.new('ShaderNodeVertexColor'); at.layer_name='f'; L.new(at.outputs['Color'],N['Principled BSDF'].inputs['Base Color']); return m
tomat=tomatmat()
LAG=[tom('lag%d'%i) for i in range(8)]
def brodform(upp):
    def f(v):
        x,y,z=v; r=math.hypot(x,y); n=noise.noise(Vector((x*1.1,y*1.1,3 if upp else 9)))*.07+noise.noise(Vector((x*3,y*3,z*2)))*.028
        if upp: z=(z*.44 if z>0 else z*.10)+n*(1 if z>0 else .25)
        else: z=(z*.16 if z>0 else z*.34)+n*(.25 if z>0 else 1)
        k=1+.035*math.sin(3*math.atan2(y,x)+1)
        return x*k,y*k,z
    return f
def brod(upp,par):
    me=klot('brod',1.62,120,60,brodform(upp)); me.materials.append(br); me.materials.append(smula); o=obj('brod',me,None,par=par)
    for p in me.polygons:
        c=p.center; p.material_index=1 if ((p.normal.z<-.75) if upp else (p.normal.z>.75)) and math.hypot(c.x,c.y)<1.5 else 0
    return o
def blad(par,z,n,R,seed):
    random.seed(seed)
    for k in range(n):
        L=random.uniform(.9,1.5); B=random.uniform(.35,.6); V=[];F=[]; ph=random.uniform(0,9); nx,ny=26,12
        for i in range(nx):
            for j in range(ny):
                u=i/(nx-1)-.5; v=j/(ny-1)-.5; kant=(abs(v)*2)**2
                V.append((u*L,v*B*(1-.5*(2*u)**4),.10*kant*math.sin(u*26+ph)+.06*math.sin(u*9+v*5+ph)+.05*noise.noise(Vector((u*4,v*4,ph)))+.10*abs(v)))
        F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]
        a=random.uniform(0,6.28); r=R*math.sqrt(random.uniform(.15,1)); o=obj('blad',nat('b',V,F),sallad,(r*math.cos(a),r*math.sin(a),z+random.uniform(-.05,.09)),(random.uniform(-.25,.25),random.uniform(-.2,.2),a+random.uniform(-.7,.7)+1.57),par); solid(o,.018)
def skiva(par,x,y,z,r,rot,sort):
    V=[(0,0,0)];F=[];Q=26;P=96;C=[]
    def farg(rr,t):
        if sort!='t': return (0,0,0,1)
        k=abs(math.sin(2.5*t+.4)); kam=.30<rr<.80 and k>.38
        if rr>.955: return lin('#c4200e')
        if kam:
            fr=noise.noise(Vector((rr*22*math.cos(t),rr*22*math.sin(t),1))); return lin('#f0b070') if fr>.33 else lin('#c23016')
        return lin('#e2553c') if rr>.8 else lin('#ea7a5c')
    C.append(farg(0,0))
    for q in range(1,Q+1):
        for j in range(P):
            t=2*math.pi*j/P; rr=q/Q; w=r*rr*(1+.03*math.sin(3*t+rot)); kam=sort=='t' and .30<rr<.80 and abs(math.sin(2.5*t+.4))>.38
            V.append((w*math.cos(t),w*math.sin(t),(-.018 if kam else 0)+.02*math.sin(2*t+rot)*rr)); C.append(farg(rr,t))
    F=[(0,1+j,1+(j+1)%P) for j in range(P)]+[(1+q*P+j,1+(q+1)*P+j,1+(q+1)*P+(j+1)%P,1+q*P+(j+1)%P) for q in range(Q-1) for j in range(P)]
    me=nat('s',V,F)
    if sort=='t':
        l=me.color_attributes.new('f','FLOAT_COLOR','POINT'); l.data.foreach_set('color',[c for q in C for c in q])
    o=obj('skiva',me,tomat if sort=='t' else gurka,(x,y,z),(random.uniform(-.12,.12),random.uniform(-.12,.12),rot),par); mo=o.modifiers.new('s','SOLIDIFY'); mo.thickness=.10 if sort=='t' else .07; mo.offset=0
    ror('kant',[(r*1.0*(1+.03*math.sin(3*t+rot))*math.cos(t),r*(1+.03*math.sin(3*t+rot))*math.sin(t),.02*math.sin(2*t+rot)) for t in [2*math.pi*i/40 for i in range(41)]],.052 if sort=='t' else .037,skalt if sort=='t' else skal,o)
def kottlager(par,n,z,R,seed):
    random.seed(seed)
    for k in range(n):
        L=random.uniform(.55,1.25); B=random.uniform(.2,.42); ph=random.uniform(0,50); nx,ny=24,9; V=[]; kr=random.uniform(.15,.75)*random.choice((-1,1))
        for i in range(nx):
            for j in range(ny):
                u=i/(nx-1)-.5; v=j/(ny-1)-.5; n1=noise.noise(Vector((u*3.2,v*2,ph))); n2=noise.noise(Vector((u*9,v*6,ph)))
                V.append((u*L,(v+.18*noise.noise(Vector((u*5,ph,0))))*B*(1-.55*(2*u)**2*(.6+n1)),kr*u*u*L+.13*n1+.055*n2+.12*v*v))
        F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]
        a=random.uniform(0,6.28); r=R*math.sqrt(random.random()); h=(1-(r/R)**2)*.34
        o=obj('kott',nat('k',V,F),kott,(r*math.cos(a),r*math.sin(a),z+random.uniform(-.02,1)*h),(random.uniform(-.45,.45),random.uniform(-.45,.45),random.uniform(0,6.28)),par); mo=o.modifiers.new('s','SOLIDIFY'); mo.thickness=random.uniform(.045,.08); y=o.modifiers.new('b','SUBSURF'); y.levels=y.render_levels=1
def ringla(par,z,m,r,seed,n=7,R=1.15):
    random.seed(seed); P=[]
    for i in range(n*10):
        t=i/(n*10-1); x=-R+2*R*t; b=math.sqrt(max(0,R*R*1.05-x*x)); P.append((x+.06*math.sin(i*1.7),b*math.sin(t*n*math.pi*1.0+.4)*.92,z+.03*math.sin(i*.9)-.10*(x*x+(b*math.sin(t*n*math.pi+.4))**2)/R**2))
    ror('ringla',P,r,m,par,taper=[random.uniform(.8,1.2) for _ in P])
# 0 bröd nere, 1 sallad, 2 kött, 3 vit sås, 4 tomat och gurka, 5 lök och feferoni, 6 röd sås, 7 bröd uppe
brod(False,LAG[0]); blad(LAG[1],0,17,1.12,3); kottlager(LAG[2],120,0,1.32,5); ringla(LAG[3],0,vits,.062,7)
random.seed(2)
for i in range(5): a=i*1.257+.3; skiva(LAG[4],.86*math.cos(a),.86*math.sin(a),.03*(i%2),.50,i*1.1,'t')
for i in range(6): a=i*1.047+.9; skiva(LAG[4],.62*math.cos(a)*(1 if i%2 else 1.75),.62*math.sin(a)*(1 if i%2 else 1.75),.14+.03*(i%3),.34,i*.7,'g')
for i in range(11):
    a=random.uniform(0,6.28); r=random.uniform(.1,1.0); q=random.uniform(.26,.46); o=ror('lok',[(q*math.cos(t),q*math.sin(t)*.9,.03*math.sin(3*t+i)) for t in [2*math.pi*k/24*random.choice([1,1]) for k in range(25)]],.034,lok,LAG[5],loc=(r*math.cos(a),r*math.sin(a),random.uniform(0,.16))); o.rotation_euler=(random.uniform(-.4,.4),random.uniform(-.4,.4),0)
for i in range(3):
    a=[-.5,1.9,3.9][i]; P=[(-.55+1.1*k/7,.16*math.sin(k*.45),.05*math.sin(k*.8)) for k in range(8)]; o=ror('fef',P,.105,fef,LAG[5],loc=(.62*math.cos(a),.62*math.sin(a),.2),taper=[.55,.95,1.05,1,.88,.68,.42,.12]); o.rotation_euler=(0,.1,a+1.2)
    ror('stjalk',[(-.55,0,0),(-.66,-.03,.02),(-.78,-.02,.07)],.028,skal,o)
ringla(LAG[6],0,rods,.055,9,6,1.05); brod(True,LAG[7])
IHOP=[0,.16,.30,.72,.80,.93,1.08,1.10]; ISAR=[-2.35,-1.80,-1.10,-.36,.12,.72,1.28,1.75]
# Studio: enfärgad fond i sidans färg, så att filmen går ihop med sidan
f=D.materials.new('fond'); f.use_nodes=True; f.node_tree.nodes.clear(); N=f.node_tree.nodes; ut=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=lin(BG); f.node_tree.links.new(e.outputs[0],ut.inputs[0])
S.render.film_transparent=True; S.render.image_settings.color_mode='RGBA'
w=S.world.node_tree.nodes['Background']; w.inputs[0].default_value=(1,.86,.55,1); w.inputs[1].default_value=.62
yta((-5,-5,7),(0,0,0),2.6,1150,'#fff3e0'); yta((6,-3,2.5),(0,0,0),4,330,'#ffe3b0'); yta((2.5,6,5),(0,0,.3),3,900,'#fff0d0'); yta((0,-6,-4),(0,0,0),5,170,'#ffd54a')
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
