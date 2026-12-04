import sys, numpy as np, trimesh
from manifold3d import Manifold, set_circular_segments
set_circular_segments(64)
out=sys.argv[1]
servo_l,servo_w,servo_h,tab=45.2,24.7,35.0,7; hr,hs=7,2.2; c=0.3
femur_len,tibia_len,bar_w,bar_t,wall=120,130,30,6,3
n20_w,n20_h,n20_len,shaft=12.2,10.2,25,3.1
wd,ww,tt=60,20,4
C=lambda s,t=(0,0,0):Manifold.cube(s).translate(t)
Y=lambda d,h,t=(0,0,0):Manifold.cylinder(h,d/2).translate(t)
def horn(h):
    m=Y(6,h)
    for a in range(0,360,90):
        r=np.radians(a); m+=Y(hs,h,(hr*np.cos(r),hr*np.sin(r),0))
    return m
def pocket():
    return (C((servo_l+2*c,servo_w+2*c,servo_h),(-servo_l/2-c,-servo_w/2-c,0))
          +C((servo_l+2*tab,servo_w+2*c,3),(-servo_l/2-tab,-servo_w/2-c,servo_h-6))
          +C((8,8,10),(servo_l/2-2,-4,0)))
def bar(L): return Manifold.batch_hull([Y(bar_w,bar_t),Y(bar_w,bar_t,(L,0,0))])
def slot(a,b): return Manifold.batch_hull([Y(10,bar_t+2,(a,0,-1)),Y(10,bar_t+2,(b,0,-1))])
def hip():
    m=C((servo_l+2*tab+2*wall,servo_w+2*wall,servo_h-3+wall),(-servo_l/2-tab-wall,-servo_w/2-wall,0))
    m-=pocket().translate((0,0,wall))
    for x in(-1,1):
        for y in(-1,1): m-=Y(2.6,100,(x*(servo_l/2+tab/2),y*(servo_w/2-4),0))
    for x in(-15,15): m-=Y(3.4,wall+2,(x,0,-1))
    return m
def femur():
    m=bar(femur_len)+C((servo_l+2*wall,servo_w+2*wall,servo_h*0.6),(femur_len-servo_l/2-wall,-servo_w/2-wall,0))
    m-=horn(bar_t+2).translate((0,0,-1)); m-=pocket().translate((femur_len,0,bar_t))
    return m-slot(28,femur_len-servo_l/2-12)
def tibia():
    m=bar(tibia_len)+C((n20_len,n20_w+2*wall,n20_h+2*wall),(tibia_len-n20_len/2,-(n20_w/2+wall),0))
    m-=horn(bar_t+2).translate((0,0,-1)); m-=C((n20_len+0.2,n20_w,n20_h),(tibia_len-n20_len/2-0.1,-n20_w/2,wall))
    return m-slot(24,tibia_len-n20_len/2-10)
def wheel():
    m=Y(wd,ww)
    d=Y(shaft,ww+2,(0,0,-1))-C((shaft,2*shaft,ww+4),(shaft/2-0.5,-shaft,-2))
    m-=d
    m-=Manifold.cylinder(wd,1.25).rotate((0,90,0)).translate((0,0,ww/2))
    m-=(Y(wd+1,ww-6)-Y(wd-3,ww-6)).translate((0,0,3))
    for a in range(0,360,60):
        r=np.radians(a); m-=Y(wd*0.22,ww+2,(wd*0.28*np.cos(r),wd*0.28*np.sin(r),-1))
    return m
def tire():
    m=Y(wd+2*tt,ww-6)-Y(wd-3+0.4,ww,(0,0,-1))
    for a in range(0,360,15):
        m-=C((3,2,ww),(wd/2+tt-1,-1,-1)).rotate((0,0,a))
    return m
for name,f in [("hip_bracket",hip),("femur",femur),("tibia",tibia),("wheel",wheel),("tire_TPU",tire)]:
    mm=f(); g=mm.to_mesh()
    t=trimesh.Trimesh(vertices=g.vert_properties[:,:3],faces=g.tri_verts)
    t.apply_translation([-t.bounds[0][0],-t.bounds[0][1],-t.bounds[0][2]])
    t.export(f"{out}/skitter_{name}.stl")
    print(name, t.is_watertight, np.round(t.extents,1), round(t.volume/1000,1),"cm3")
