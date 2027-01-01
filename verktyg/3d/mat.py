# Råvaror med verkliga ytor: färg per punkt (skorpa, fibrer, stekyta) och fin struktur i materialet.
from bas import *
nz=lambda x,y,z=0.:noise.noise(Vector((x,y,z)))
kl=lambda x,a=0.,b=1.:min(b,max(a,x))
def ramp(t,R):
    """R=[(pos,(r,g,b,a))] i linjär färg"""
    t=kl(t,R[0][0],R[-1][0])
    for (a,c),(b,d) in zip(R,R[1:]):
        if t<=b: u=(t-a)/max(1e-6,b-a); return tuple(p+(q-p)*u for p,q in zip(c,d))
    return R[-1][1]
R=lambda *L:[(p,lin(c)) for p,c in L]
blanda=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a,b))
def satt(me,C=None,K=None):
    if C: l=me.color_attributes.new('f','FLOAT_COLOR','POINT'); l.data.foreach_set('color',[c for q in C for c in q])
    if K: l=me.attributes.new('k','FLOAT_VECTOR','POINT'); l.data.foreach_set('vector',[c for q in K for c in q])
    return me
def vmat(n,rough=.5,rspr=.15,sss=.2,sssr=(1,.4,.2),sssk=.06,coat=0,crough=.12,bumps=(),variation=.25,vskala=30,spec=.5,koord='k',trans=0,ior=1.4,farg=None):
    """färg från punkterna, gånger fint brus. bumps=[(skala xyz,höjd,detalj)]"""
    m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; I=b.inputs
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=sssr; I['Subsurface Scale'].default_value=sssk; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=crough; I['Specular IOR Level'].default_value=spec; I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior
    if koord=='k': a=N.new('ShaderNodeAttribute'); a.attribute_name='k'; V=a.outputs['Vector']
    else: V=N.new('ShaderNodeTexCoord').outputs['Object']
    def brus(sk,det):
        mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=sk if hasattr(sk,'__len__') else (sk,)*3; L.new(V,mp.inputs['Vector']); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=1; t.inputs['Detail'].default_value=det; t.inputs['Roughness'].default_value=.62; L.new(mp.outputs['Vector'],t.inputs['Vector']); return t.outputs['Fac']
    f=brus(vskala,6)
    if farg: src=None
    else: at=N.new('ShaderNodeAttribute'); at.attribute_name='f'; src=at.outputs['Color']
    q=N.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value=.3; q.inputs['From Max'].default_value=.7; q.inputs['To Min'].default_value=1-variation; q.inputs['To Max'].default_value=1+variation; L.new(f,q.inputs['Value'])
    mx=N.new('ShaderNodeVectorMath'); mx.operation='SCALE'; L.new(q.outputs['Result'],mx.inputs['Scale'])
    if src: L.new(src,mx.inputs[0])
    else: mx.inputs[0].default_value=lin(farg)[:3]
    L.new(mx.outputs['Vector'],I['Base Color'])
    q=N.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value=.3; q.inputs['From Max'].default_value=.7; q.inputs['To Min'].default_value=max(.02,rough-rspr); q.inputs['To Max'].default_value=min(1,rough+rspr); L.new(f,q.inputs['Value']); L.new(q.outputs['Result'],I['Roughness'])
    nm=None
    for sk,h,det in bumps:
        u=N.new('ShaderNodeBump'); u.inputs['Distance'].default_value=h; L.new(brus(sk,det),u.inputs['Height'])
        if nm: L.new(nm,u.inputs['Normal'])
        nm=u.outputs['Normal']
    if nm: L.new(nm,I['Normal']); L.new(nm,I['Coat Normal'])
    return m
def rut(n,nx,ny,f,m,par=None,loc=(0,0,0),rot=(0,0,0),tj=0,sub=1,rim=None,sk=1):
    """rutnät: f(u,v) med u,v i 0..1 -> (punkt, färg, koordinat)"""
    V=[];C=[];K=[]
    for i in range(nx):
        for j in range(ny): p,c,k=f(i/(nx-1),j/(ny-1)); V.append(p);C.append(c);K.append(k)
    F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]
    me=satt(nat(n,V,F),C,K); me.materials.append(m)
    if rim: me.materials.append(rim)
    o=obj(n,me,None,loc,rot,par,sk)
    if tj:
        s=o.modifiers.new('s','SOLIDIFY'); s.thickness=tj; s.offset=0
        if rim: s.material_offset_rim=1
    if sub: y=o.modifiers.new('b','SUBSURF'); y.levels=y.render_levels=sub
    return o
def bollar(n,P,m,par=None,upp=.035,f=None,specks=None):
    """smält ihop kulor [(x,y,z,r)] till en seg sås"""
    mb=D.metaballs.new(n); mb.resolution=mb.render_resolution=upp; mb.threshold=.55; o=D.objects.new(n,mb); bpy.context.scene.collection.objects.link(o)
    for x,y,z,r in P: e=mb.elements.new(); e.co=(x,y,z); e.radius=r*1.55
    bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o)
    if f:
        for v in me.vertices: v.co=Vector(f(v.co))
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.clear(); me.materials.append(m); me.update(); o=obj(n,me,None,par=par)
    y=o.modifiers.new('b','SMOOTH'); y.iterations=4; y=o.modifiers.new('c','SUBSURF'); y.levels=y.render_levels=1
    for sm,antal,st in specks or ():
        for v in random.sample(list(me.vertices),min(antal,len(me.vertices))):
            if v.normal.z>-.1: obj('fl',sm,None,v.co+v.normal*st*.05,(v.normal.to_track_quat('Z','Y')@Matrix.Rotation(random.random()*6,3,'Z').to_quaternion()).to_euler(),par,sk=random.uniform(.5,1.2))
    return o
def polar(n,r,Q,P,f,m,rim,tj,par=None,loc=(0,0,0),rot=(0,0,0)):
    """skiva: f(rr,t)->(radiefaktor,z,färg)"""
    V=[];C=[];K=[]
    for q in range(Q+1):
        for j in range(P if q else 1):
            t=2*math.pi*j/P; rr=q/Q; k,z,c=f(rr,t); w=r*rr*k; V.append((w*math.cos(t),w*math.sin(t),z)); C.append(c); K.append((rr,t,0))
    F=[(0,1+j,1+(j+1)%P) for j in range(P)]+[(1+q*P+j,1+(q+1)*P+j,1+(q+1)*P+(j+1)%P,1+q*P+(j+1)%P) for q in range(Q-1) for j in range(P)]
    me=satt(nat(n,V,F),C,K); me.materials.append(m); me.materials.append(rim); o=obj(n,me,None,loc,rot,par)
    s=o.modifiers.new('s','SOLIDIFY'); s.thickness=tj; s.offset=0; s.material_offset_rim=1
    y=o.modifiers.new('v','BEVEL'); y.width=tj*.22; y.segments=2; y.limit_method='ANGLE'; y.angle_limit=.9; return o
