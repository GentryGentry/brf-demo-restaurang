# Solkällans film: en tallrik. Solen går ner genom fönstret, kameran sjunker till bordskanten och ett ljus tänds.
# Kör: python sol.py allt | python sol.py prov <l|p> 0,0.5,1
import sys,os,time,json
src=open('/tmp/k3d/bord.py').read(); exec(src.split('# 1. Löjrom')[0]) # material och hjälpare från den äldre filmen
for o in list(D.objects):
    if o.name.startswith('bord'): D.objects.remove(o)
glt=src[src.index("eld=mat('laga'"):src.index("for i,x in enumerate(X): vinglas")]; exec(glt)
S.cycles.adaptive_threshold=.03; S.cycles.seed=3
sten=mat('sten','#cfc6b8',.62,ram=[(.3,'#beb3a3'),(.5,'#cdc3b4'),(.72,'#d8cfc2')],skala=.9,det=9,bump=.006,bskala=5)
b=bmesh.new(); bmesh.ops.create_cube(b,size=1); me=D.meshes.new('skiva'); b.to_mesh(me); b.free(); o=obj('skiva',me,sten,(0,-8.2,-.3),sk=(60,46,.6)); q=o.modifiers.new('b','BEVEL'); q.width=.06; q.segments=3
por=mat('por','#ded8cc',.34,sss=.1,sssk=.04,coat=.2,bump=.005,bskala=4)
obj('tallrik',svarv('t',spline([(0,.10),(.62,.10),(.80,.13),(.90,.23),(1.0,.27),(1.7,.33),(1.98,.37),(2.0,.345),(1.7,.28),(1.0,.14),(.8,0),(0,0)],8),220,ojamn),por)
solm=mat('sol','#ee8410',.09,sss=.6,sssr=(1,.42,.07),sssk=.22,coat=.7,ram=[(.35,'#e67408'),(.65,'#f0951a')],skala=1.1,det=3,bump=.003,bskala=3)
obj('sol',klot('sol',.40,128,80,lambda v:(v.x,v.y,max(v.z*.95,-.33))),solm,(0,0,.45))
SM=smulor('smul','#b98a55',.03)
for i in range(520): q=.43*random.random()**.5; a=random.uniform(0,6.28); stro(SM,q*math.cos(a),q*math.sin(a),.115+.045*random.random()*(1-q/.5),random.uniform(.4,1.15))
# Solen och fönstret som ger skuggorna
L=D.lights.new('s','SUN'); so=D.objects.new('s',L); S.collection.objects.link(so); L.angle=.018
svart=mat('svart','#000000',1); G=tom('gobo')
def ruta(x0,x1,y0,y1): obj('g',nat('g',[(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[(0,1,2,3)]),svart,par=G)
W,H,sp=2.1,3.6,.11
ruta(-60,-W,-60,60);ruta(W,60,-60,60);ruta(-W,W,H,60);ruta(-W,W,-60,-H);ruta(-sp,sp,-H,H)
for y in (-1.2,1.2): ruta(-W,W,y-sp,y+sp)
for o in G.children: o.visible_camera=o.visible_glossy=o.visible_diffuse=o.visible_transmission=False
# Kvällshimlen bakom bordet, med fönstrets spröjs oskarp framför
hm=D.materials.new('himmel'); hm.use_nodes=True; N=hm.node_tree.nodes; K=hm.node_tree.links; N.clear()
tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); rp=N.new('ShaderNodeValToRGB'); em=N.new('ShaderNodeEmission'); ut=N.new('ShaderNodeOutputMaterial')
e=rp.color_ramp.elements
while len(e)<4: e.new(.5)
for x,(p,c) in zip(e,((.0,'#ff8a3c'),(.16,'#e0662c'),(.42,'#7a3b3e'),(.9,'#1d2236'))): x.position=p; x.color=lin(c)
K.new(tc.outputs['Generated'],sx.inputs[0]); K.new(sx.outputs['Z'],rp.inputs[0]); K.new(rp.outputs[0],em.inputs[0]); K.new(em.outputs[0],ut.inputs[0])
him=obj('himmel',nat('h',[(-40,34,-3),(40,34,-3),(40,34,16),(-40,34,16)],[(0,1,2,3)]),hm); him.visible_diffuse=False; him.visible_shadow=False
ram_=mat('ram','#0c0806',.9)
def bom(x0,x1,z0,z1):
    o=obj('bom',nat('b',[(x0,15,z0),(x1,15,z0),(x1,15,z1),(x0,15,z1)],[(0,1,2,3)]),ram_); o.visible_shadow=o.visible_diffuse=False
for x in (-9.2,-4.6,0,4.6,9.2): bom(x-.16+1.2,x+.16+1.2,-8,20)
bom(-40,40,-8,-.9); bom(-40,40,4.2,4.5)
# Ljuset
hojd=1.42; cx,cy=-1.75,3.3
L0=set(D.objects); ljus_(cx,cy,hojd); LJ=[o for o in D.objects if o not in L0]
for o in LJ:
    if o.type=='MESH': o.visible_shadow=False
P_=[o for o in LJ if o.type=='LIGHT'][0].data; LAGA=[o for o in LJ if o.type=='MESH' and o.data.materials[0]==eld][0]; eldn=eld.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
fy=D.lights.new('f','AREA'); fy.size=3; fy.color=(1,.52,.22); fo=D.objects.new('f',fy); S.collection.objects.link(fo); fo.location=(-3.4,-2.6,2.6); fo.rotation_euler=(Vector((0,0,.3))-fo.location).to_track_quat('-Z','Y').to_euler(); fo.visible_glossy=False
P_.color=(1,.47,.17); glod=solm.node_tree.nodes['Principled BSDF'].inputs; nt=solm.node_tree; lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; gr_=nt.nodes.new('ShaderNodeValToRGB'); gr_.color_ramp.elements[0].color=lin('#ff6f0a'); gr_.color_ramp.elements[1].color=(.01,.001,0,1); gr_.color_ramp.elements[1].position=.85; nt.links.new(lw.outputs['Facing'],gr_.inputs[0]); nt.links.new(gr_.outputs[0],glod['Emission Color'])
bg=S.world.node_tree.nodes['Background']
def kurva(t,K):
    # mjuk kurva genom nycklarna (monoton hermite), så att inget rycker vid nycklarna
    i=max(k for k in range(len(K)-1) if K[k][0]<=t); n=len(K)
    def d(k): return (K[k+1][1]-K[k][1])/(K[k+1][0]-K[k][0])
    def m(k):
        if k==0: return d(0)
        if k==n-1: return d(n-2)
        a,b=d(k-1),d(k); return 2*a*b/(a+b) if a*b>0 else 0
    h=K[i+1][0]-K[i][0]; u=(t-K[i][0])/h; v=u*u; w=v*u
    return (2*w-3*v+1)*K[i][1]+(w-2*v+u)*h*m(i)+(3*v-2*w)*K[i+1][1]+(w-v)*h*m(i+1)
def farg(t,K): R_=[lin(c)[:3] for _,c in K]; return [kurva(t,[(k[0],r[j]) for k,r in zip(K,R_)]) for j in range(3)]
def stall(t,port):
    el=kurva(t,[(0,.86),(.25,.56),(.5,.27),(.72,.10),(.86,.015),(1,-.05)]); az=kurva(t,[(0,3.02),(.5,2.55),(.8,2.02),(1,1.9)])
    d=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el))); q=d.to_track_quat('Z','Y'); so.rotation_euler=q.to_euler(); G.location=d*14+Vector((0,0,.15)); G.rotation_euler=q.to_euler()
    L.energy=kurva(t,[(0,5.2),(.3,5.8),(.6,6.2),(.76,5),(.87,0),(1,0)]); L.color=farg(t,[(0,'#ffe6c2'),(.3,'#ffc486'),(.58,'#ff9a5c'),(.8,'#ff6a30'),(1,'#ff5a28')])
    bg.inputs[0].default_value=(*farg(t,[(0,'#8fa0b5'),(.45,'#6a6884'),(.8,'#3c4060'),(1,'#1c1a26')]),1); bg.inputs[1].default_value=kurva(t,[(0,.10),(.5,.08),(.8,.11),(1,.035)])
    em.inputs[1].default_value=kurva(t,[(0,1.5),(.7,1.5),(.84,.75),(.95,.10),(1,.05)])
    x=kurva(t,[(0,0),(.80,0),(.90,.65),(1,1)]); P_.energy=80*x; glod['Emission Strength'].default_value=kurva(t,[(0,0),(.6,0),(.8,.22),(.92,.42),(1,.44)]); eldn.default_value=24*x; LAGA.scale=(max(.01,min(1,x*3)),)*3; LAGA.hide_render=x<.02; fy.energy=75*x
    u=mj(.42,.84,t); v=kurva(t,[(0,0),(1,1)])
    # kameran: rakt uppifrån, sedan i en båge ned till bordskanten, sist en långsam åkning in
    r=(15-.9*v)*(1-u)+(8.6-1.2*mj(.8,1.0001,t))*u; vin=math.radians(87)*(1-u)+math.radians(10.5)*u
    if port: r*=1.02+.28*u
    m=Vector((0,0,.1+.34*u)); p=m+Vector((0,-math.cos(vin)*r,math.sin(vin)*r)); fo_=(Vector(p)-Vector((0,-.3,.5))).length
    kamera(p,m,60 if not port else 50,((-.21+.02*u,.0+.06*u) if not port else (0,.15-.02*u)),(fo_,5.6-3.2*u))
def lista(port,n):
    # lika stor förändring mellan rutorna: mäts på små provbilder
    import numpy as np; from PIL import Image
    T=[i/60 for i in range(61)]; B=[]
    for t in T: stall(t,port); f='/tmp/k3d/_m.png'; rendera(f,*((160,90) if not port else (90,160)),6); B.append(np.asarray(Image.open(f).convert('RGB')).astype(float))
    C=[0]
    for a,b_ in zip(B,B[1:]): C.append(C[-1]+float(np.abs(a-b_).mean())**.5+.35)
    C=np.array(C)/C[-1]; return [round(float(x),4) for x in np.interp(np.linspace(0,1,n),C,T)]
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='allt':
        for f,n,w,h in (('l',132,1280,720),('p',100,648,1152)):
            j=f'/tmp/k3d/sol-{f}.json'
            if not os.path.exists(j): json.dump(lista(f=='p',n),open(j,'w'))
            T=json.load(open(j))
            for steg in (4,2,1):
                for i in range(0,n,steg):
                    fil=f'/tmp/k3d/ut/sol-{f}{i:03d}.png'
                    if os.path.exists(fil) or (i%2 and T[i]<.44): continue # rakt uppifrån räcker varannan ruta
                    stall(T[i],f=='p'); rendera(fil,w,h,24)
    else:
        for t in map(float,a[2].split(',')): stall(t,a[1]=='p'); rendera(f'/tmp/k3d/sprov-{a[1]}{int(t*1000):04d}.png',*((640,360) if a[1]=='l' else (288,512)),20)
