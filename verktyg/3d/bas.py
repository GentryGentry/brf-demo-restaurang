import bpy,bmesh,math,random
from mathutils import Vector,Matrix,noise
D=bpy.data
def ren():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S=bpy.context.scene; S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=5; c.transparent_max_bounces=8; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.denoising_prefilter='FAST'; c.adaptive_min_samples=8
    c.use_adaptive_sampling=True; c.adaptive_threshold=.08
    S.render.use_persistent_data=True; S.render.image_settings.file_format='PNG'; S.view_settings.view_transform='AgX'
    w=D.worlds.new('w'); S.world=w; w.use_nodes=True
    k=D.objects.new('kam',D.cameras.new('kam')); S.collection.objects.link(k); S.camera=k; k.data.clip_start=.02
    return S
def lin(h):
    h=h.lstrip('#'); v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in v)+(1,)
def mat(n,col,rough=.5,sss=0,sssr=(1,.4,.2),sssk=.1,coat=0,metal=0,trans=0,ior=1.45,emit=0,ram=None,skala=3,det=6,bump=0,bskala=20,rrough=None,koord='Object'):
    """ram: [(pos,färg),..] styrd av brus. bump: höjd i scenens enheter."""
    m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']
    I=b.inputs; I['Base Color'].default_value=lin(col); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['IOR'].default_value=ior
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=sssr; I['Subsurface Scale'].default_value=sssk
    I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.06; I['Transmission Weight'].default_value=trans
    if emit: m.cycles.emission_sampling='NONE'
    if emit: I['Emission Color'].default_value=lin(col); I['Emission Strength'].default_value=emit
    tc=N.new('ShaderNodeTexCoord')
    if ram:
        t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=skala; t.inputs['Detail'].default_value=det; t.inputs['Roughness'].default_value=.62; L.new(tc.outputs[koord],t.inputs['Vector'])
        r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
        while len(e)<len(ram): e.new(.5)
        for x,(p,c) in zip(e,ram): x.position=p; x.color=lin(c)
        L.new(t.outputs['Fac'],r.inputs['Fac']); L.new(r.outputs['Color'],I['Base Color'])
        if rrough:
            q=N.new('ShaderNodeMapRange'); q.inputs['To Min'].default_value,q.inputs['To Max'].default_value=rrough; q.inputs['From Min'].default_value=.3; q.inputs['From Max'].default_value=.7; L.new(t.outputs['Fac'],q.inputs['Value']); L.new(q.outputs['Result'],I['Roughness'])
    if bump:
        t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bskala; t.inputs['Detail'].default_value=5; L.new(tc.outputs[koord],t.inputs['Vector'])
        u=N.new('ShaderNodeBump'); u.inputs['Distance'].default_value=bump; L.new(t.outputs['Fac'],u.inputs['Height']); L.new(u.outputs['Normal'],I['Normal'])
    return m
def obj(n,me,m,loc=(0,0,0),rot=(0,0,0),par=None,sk=1):
    o=D.objects.new(n,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(sk,)*3 if not hasattr(sk,'__len__') else sk; o.parent=par
    if m and me and not me.materials: me.materials.append(m)
    return o
def tom(n,loc=(0,0,0),par=None): return obj(n,None,None,loc,par=par)
def nat(n,V,F,slat=True):
    me=D.meshes.new(n); me.from_pydata(V,[],F); me.update()
    if slat: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return me
def svarv(n,P,seg=128,f=None):
    """rotera profilen [(r,z)] runt z. f(v,r,z)->(r,z) för oregelbundenhet"""
    V=[];F=[];k=len(P)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in P:
            if f: r,z=f(a,r,z)
            V.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(seg):
        for j in range(k-1): F.append((i*k+j,((i+1)%seg)*k+j,((i+1)%seg)*k+j+1,i*k+j+1))
    return nat(n,V,F)
def spline(P,n=8):
    Q=[P[0]]+P+[P[-1]];U=[]
    for i in range(1,len(Q)-2):
        for s in range(n):
            t=s/n; a,b,c,d=Q[i-1:i+3]; U.append(tuple(.5*((2*q)+(-p+r)*t+(2*p-5*q+4*r-w)*t*t+(-p+3*q-3*r+w)*t**3) for p,q,r,w in zip(a,b,c,d)))
    return U+[P[-1]]
def klot(n,r=1,seg=32,ring=16,f=None):
    b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=ring,radius=r)
    if f:
        for v in b.verts: v.co=Vector(f(v.co))
    me=D.meshes.new(n); b.to_mesh(me); b.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return me
def ror(n,P,r,m,par=None,ute=12,loc=(0,0,0),taper=None):
    c=D.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True; c.resolution_u=ute
    s=c.splines.new('NURBS'); s.points.add(len(P)-1); s.use_endpoint_u=True; s.order_u=4
    for i,(q,p) in enumerate(zip(s.points,P)): q.co=(*p,1); q.radius=taper[i] if taper else 1
    c.materials.append(m); o=D.objects.new(n,c); bpy.context.scene.collection.objects.link(o); o.parent=par; o.location=loc; return o
def yta(loc,mal,storlek,e,col='#ffd9b0',sy=None):
    l=D.lights.new('l','AREA'); l.energy=e; l.color=lin(col)[:3]; l.size=storlek
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=D.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(mal)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def solid(o,t): x=o.modifiers.new('s','SOLIDIFY'); x.thickness=t; x.offset=0; y=o.modifiers.new('b','SUBSURF'); y.levels=y.render_levels=1; return o
def kamera(p,m,lens,shift=(0,0),f=None):
    k=bpy.context.scene.camera; k.location=p; k.rotation_euler=(Vector(m)-Vector(p)).to_track_quat('-Z','Y').to_euler(); k.data.lens=lens; k.data.sensor_fit='AUTO'; k.data.shift_x,k.data.shift_y=shift
    k.data.dof.use_dof=bool(f)
    if f: k.data.dof.focus_distance=f[0]; k.data.dof.aperture_fstop=f[1]
def mj(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))); return t*t*t*(t*(6*t-15)+10)
def rendera(fil,w,h,spp):
    S=bpy.context.scene; S.render.resolution_x,S.render.resolution_y=w,h; S.cycles.samples=spp; S.render.filepath=fil; bpy.ops.render.render(write_still=True)
