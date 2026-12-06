import sys, numpy as np, trimesh
from manifold3d import Manifold, set_circular_segments
set_circular_segments(64)
out=sys.argv[1]
servo_l,servo_w,servo_h,tab=45.2,24.7,35.0,7; c=0.3
# horn: four M3 screws (per Feetech) on an unconfirmed bolt circle -> radial slots r=5.5..10 mm fit any circle in that range
slot_w,slot_r0,slot_r1,boss_d=3.4,5.5,10.0,8.0
femur_len,tibia_len,bar_w,bar_t,wall=120,130,30,6,3
n20_w,n20_h,n20_len,shaft=12.2,10.2,25,3.1
wd,ww,tt=60,20,4
C=lambda s,t=(0,0,0):Manifold.cube(s).translate(t)
Y=lambda d,h,t=(0,0,0):Manifold.cylinder(h,d/2).translate(t)
def horn(h):
    m=Y(boss_d,h)
    for a in range(0,360,90):
        r=np.radians(a)
        m+=Manifold.batch_hull([Y(slot_w,h,(slot_r0*np.cos(r),slot_r0*np.sin(r),0)),Y(slot_w,h,(slot_r1*np.cos(r),slot_r1*np.sin(r),0))])
    return m
def pocket():
    return (C((servo_l+2*c,servo_w+2*c,servo_h),(-servo_l/2-c,-servo_w/2-c,0))
          +C((servo_l+2*tab,servo_w+2*c,3),(-servo_l/2-tab,-servo_w/2-c,servo_h-6))
          +C((8,8,10),(servo_l/2-2,-4,0)))
def bar(L): return Manifold.batch_hull([Y(bar_w,bar_t),Y(bar_w,bar_t,(L,0,0))])
def slot(a,b,d=14): return Manifold.batch_hull([Y(d,bar_t+2,(a,0,-1)),Y(d,bar_t+2,(b,0,-1))])
def hip():
    m=C((servo_l+2*tab+2*wall,servo_w+2*wall,servo_h-3+wall),(-servo_l/2-tab-wall,-servo_w/2-wall,0))
    m-=pocket().translate((0,0,wall))
    for x in(-1,1):
        for y in(-1,1): m-=Y(2.6,100,(x*(servo_l/2+tab/2),y*(servo_w/2-4),0))
    for x in(-15,15): m-=Y(3.4,wall+2,(x,0,-1))
    # weight-saving windows in the long side walls (servo is held by its ears)
    for y in(-1,1): m-=C((24,wall+2,12),(-12,y*(servo_w/2+wall/2)-(wall+2)/2,wall+6))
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
    # spoked hub: open the web between hub (r7) and rim (r22), keep 5 spokes (one on the grub-screw axis)
    web=Y(48,ww+2,(0,0,-1))-Y(14,ww+4,(0,0,-2))
    for a in range(0,360,72):
        web-=C((26,6,ww+6),(0,-3,-3)).rotate((0,0,a))
    m-=web
    return m
def tire():
    m=Y(wd+2*tt,ww-6)-Y(wd-4,ww,(0,0,-1))  # 56 mm ID on a 57 mm seat: 1 mm stretch fit
    for a in range(0,360,15):
        m-=C((3,2,ww),(wd/2+tt-1,-1,-1)).rotate((0,0,a))
    return m
for name,f in [("hip_bracket",hip),("femur",femur),("tibia",tibia),("wheel",wheel),("tire_TPU",tire)]:
    mm=f(); g=mm.to_mesh()
    t=trimesh.Trimesh(vertices=g.vert_properties[:,:3],faces=g.tri_verts)
    ctr=(t.bounds[0]+t.bounds[1])/2; t.apply_translation([-ctr[0],-ctr[1],-t.bounds[0][2]])  # centered in XY, sitting on Z=0 (slicer places origin at bed center)
    t.export(f"{out}/skitter_{name}.stl")
    print(name, t.is_watertight, np.round(t.extents,1), round(t.volume/1000,1),"cm3")
