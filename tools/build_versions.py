"""Build the COMET Lite and COMET Trail pages (lite/index.html, trail/index.html).
Run from the repo root: python3 tools/build_versions.py
Each page: face, concept 3D model (Three.js r128), specs, open questions, family links."""

CSS = """:root{color-scheme:light dark;--bg:light-dark(#f7f7f5,#141416);--ink:light-dark(#1b1c1f,#ececea);--mute:light-dark(#66676b,#a3a4a8);--line:light-dark(#e3e3df,#2c2d31);--gold:#c8964f;--amber:#ffb347;--card:light-dark(#fff,#1c1d20)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif}
main{max-width:980px;margin:auto;padding:28px 18px 60px}
.hero{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:center}
@media(max-width:640px){.hero{grid-template-columns:1fr;justify-items:center;text-align:center}}
h1{font:600 40px/1.1 Sora,sans-serif;margin:0}h2{font:600 20px Sora,sans-serif;margin:34px 0 12px}
.sub{color:var(--mute);margin:8px 0 0}.stripe{height:5px;border-top:3px solid var(--gold);border-bottom:1px solid var(--gold);width:140px;margin:14px 0}
@media(max-width:640px){.stripe{margin:14px auto}}
.tag{display:inline-block;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--gold);border:1px solid var(--gold);border-radius:99px;padding:2px 10px}
.view{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden}
#c{display:block;width:100%;height:420px;touch-action:none}
.note{color:var(--mute);font-size:14px;margin:10px 4px 0}
table{border-collapse:collapse;width:100%;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden}
td,th{padding:10px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{width:32%;font-weight:600}tr:last-child td,tr:last-child th{border-bottom:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}
a.card{display:block;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 18px;transition:border-color .2s,transform .2s}
a.card:hover{border-color:var(--gold);transform:translateY(-2px)}a.card b{display:block;font:600 17px Sora,sans-serif;margin-bottom:4px}a.card span{color:var(--mute);font-size:14px}
ul{padding-left:20px}li{margin:4px 0}a{color:var(--gold)}footer{margin-top:40px;color:var(--mute);font-size:13px}
#eyes circle{transition:opacity .3s}"""

FACE = """<svg width="220" height="140" viewBox="0 0 320 200" role="img" aria-label="{name}'s face"><title>{name}'s face</title>
<rect x="6" y="6" width="308" height="188" rx="44" fill="{shell}" stroke="#e3e3df"/>
<rect x="6" y="166" width="308" height="5" fill="#c8964f"/><rect x="6" y="175" width="308" height="2" fill="#c8964f"/>
<rect x="22" y="20" width="276" height="138" rx="58" fill="none" stroke="#ffb347" stroke-width="3"/>
<rect x="28" y="26" width="264" height="126" rx="52" fill="#0d0d0f"/>
<rect x="74" y="40" width="54" height="6" rx="3" fill="#ffb347"/><rect x="192" y="40" width="54" height="6" rx="3" fill="#ffb347"/>
<g id="eyes"></g></svg>"""

BLINK = """const g=document.getElementById("eyes");let h="";
[101,219].forEach(cx=>{for(let i=0;i<9;i++)for(let j=0;j<9;j++){const u=(i-4)/4,v=(j-4)/4;if(u*u+v*v<=1.05)h+=`<circle cx="${cx+(i-4)*9.5}" cy="${92+(j-4)*9.5}" r="3.6" fill="#ffb347" data-v="${v}"/>`}});
g.innerHTML=h;const dots=[...g.children];
function blink(){dots.forEach(d=>d.style.opacity=+d.dataset.v>0.6?1:0.07);setTimeout(()=>dots.forEach(d=>d.style.opacity=1),160);setTimeout(blink,2500+Math.random()*3000)}
setTimeout(blink,1500);"""

# shared 3D setup + helpers (units: inches)
SCENE = """const cv=document.getElementById('c');
const R=new THREE.WebGLRenderer({canvas:cv,antialias:true});R.setPixelRatio(Math.min(devicePixelRatio,2));R.shadowMap.enabled=true;
const scene=new THREE.Scene();scene.background=new THREE.Color(SKY);scene.fog=new THREE.Fog(SKY,120,260);
const cam=new THREE.PerspectiveCamera(40,1,0.5,600);cam.position.set(CAM[0],CAM[1],CAM[2]);window.cam=cam;
const ctl=new THREE.OrbitControls(cam,cv);ctl.target.set(0,TGT,0);ctl.enableDamping=true;ctl.maxPolarAngle=1.45;ctl.minDistance=25;ctl.maxDistance=160;
scene.add(new THREE.HemisphereLight(0xffffff,0x667788,0.75));
const sun=new THREE.DirectionalLight(0xffffff,0.85);sun.position.set(40,70,30);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);
Object.assign(sun.shadow.camera,{left:-60,right:60,top:60,bottom:-60});scene.add(sun);
const M=(c,o={})=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.45,metalness:.05},o));
const white=M(0xf4f4f1,{roughness:.25}),black=M(0x0d0d0f,{roughness:.35}),gold=M(0xc8964f,{metalness:.6,roughness:.3}),
 rubber=M(0x26272a,{roughness:.9}),grey=M(0x8a8d92,{metalness:.5,roughness:.4}),amber=new THREE.MeshBasicMaterial({color:0xffb347});
function sq(w,d,r){const s=new THREE.Shape(),x=-w/2,y=-d/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);
 s.lineTo(x+w,y+d-r);s.quadraticCurveTo(x+w,y+d,x+w-r,y+d);s.lineTo(x+r,y+d);s.quadraticCurveTo(x,y+d,x,y+d-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s}
function slab(w,d,r,h,mat,bev=0.5){const g=new THREE.ExtrudeGeometry(sq(w,d,r),{depth:h,bevelEnabled:bev>0,bevelSize:bev,bevelThickness:bev,bevelSegments:4,curveSegments:16});
 g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,mat);m.castShadow=true;m.receiveShadow=true;return m}
function face(w,h){const f=new THREE.Group();const scr=new THREE.Mesh(new THREE.ShapeGeometry(sq(w,h,h*0.42),12),black);f.add(scr);
 const eyes=new THREE.Group();const s=h*0.075,dg=new THREE.CircleGeometry(s*0.38,10);
 [-w*0.22,w*0.22].forEach(cx=>{for(let i=0;i<9;i++)for(let j=0;j<9;j++){const u=(i-4)/4,v=(j-4)/4;if(u*u+v*v<=1.05){const d=new THREE.Mesh(dg,amber);d.position.set(cx+(i-4)*s,(j-4)*s-h*0.04,0.03);d.userData.v=v;eyes.add(d)}}});
 f.add(eyes);[-w*0.22,w*0.22].forEach(cx=>{const b=new THREE.Mesh(new THREE.PlaneGeometry(w*0.17,h*0.045),amber);b.position.set(cx,h*0.36,0.03);f.add(b)});
 f.userData.eyes=eyes;return f}
function port(axis,sign){const g=new THREE.Group();const pl=new THREE.Mesh(new THREE.BoxGeometry(0.3,2.4,2.4),gold);pl.castShadow=true;g.add(pl);  // limb port, 2.4 in square
 const key=new THREE.Mesh(new THREE.BoxGeometry(0.34,0.25,0.4),gold);key.position.y=1.3;g.add(key);
 [[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>{const bo=new THREE.Mesh(new THREE.CylinderGeometry(0.14,0.14,0.42,10),grey);bo.rotation.z=Math.PI/2;bo.position.set(0,a*0.875,b*0.875);g.add(bo)});
 if(axis==='z')g.rotation.y=Math.PI/2;return g}
let blinkT=2;function blink3d(eyes,t){const on=(t%4.3)<0.16;eyes.children.forEach(d=>d.visible=!on||d.userData.v>0.6)}
function resize(){const w=cv.clientWidth,h=cv.clientHeight;R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}
addEventListener('resize',resize);resize();"""

def page(slug, name, full, tagline, blurb, shell, model_js, sky, cam, tgt, rows, todo, note):
    others = [("COMET", "../", "The full home robot: stairs, six wheel-hand legs, two arms, water dock."),
              ("COMET Lite", "../lite/", "Smaller and simpler: floors only, on wheels."),
              ("COMET Trail", "../trail/", "Heavy-duty on tracks, for the yard, deck, sand and mud.")]
    cards = "".join(f'<a class="card" href="{h}"><b>{n}</b><span>{d}</span></a>' for n, h, d in others if n != name)
    trs = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in rows)
    lis = "".join(f"<li>{t}</li>" for t in todo)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} — homerobot</title><meta name="description" content="{name}: {tagline}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Sora:wght@600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><main>
<p><a href="../">← COMET home</a></p>
<div class="hero">{FACE.format(name=name, shell=shell)}
<div><span class="tag">Design in progress</span><h1 style="margin-top:8px">{full}</h1><p class="sub" style="margin:4px 0 0;font-weight:600">{tagline}</p><div class="stripe"></div>
<p class="sub">{blurb}</p></div></div>
<h2>Concept model</h2>
<div class="view"><canvas id="c"></canvas></div>
<p class="note">{note} Drag to spin, pinch or scroll to zoom. Sizes in inches.</p>
<h2>What it is</h2><table>{trs}</table>
<h2>Still to design</h2><ul>{lis}</ul>
<h2>The COMET family</h2><div class="grid">{cards}<a class="card" href="../docs/versions"><b>Compare all 3</b><span>Side by side, and how we'll pick which one to build first.</span></a></div>
<footer>homerobot · {name} · concept, not final · served from the GitHub repo with GitHub Pages</footer>
</main>
<script>{BLINK}</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
<script>const SKY={sky},CAM={cam},TGT={tgt};
{SCENE}
{model_js}
</script></body></html>"""

LITE_JS = """// floor with tile lines
const fl=new THREE.Mesh(new THREE.PlaneGeometry(400,400),M(0xd9d4ca,{roughness:.8}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;scene.add(fl);
const gr=new THREE.GridHelper(400,33,0xbdb6aa,0xbdb6aa);gr.position.y=0.02;scene.add(gr);
// COMET Lite: 13 x 13 in footprint, about 7 in tall
const bot=new THREE.Group();scene.add(bot);
const body=slab(12,12,4,4.6,white,0.5);body.position.y=1.3;bot.add(body);          // shell
const deck=slab(10.4,10.4,3.4,0.35,white,0.25);deck.position.y=6.5;bot.add(deck);    // top deck
const st1=slab(13.05,13.05,4.5,0.22,gold,0);st1.position.y=2.2;bot.add(st1);         // double pinstripe
const st2=slab(13.05,13.05,4.5,0.08,gold,0);st2.position.y=2.6;bot.add(st2);
const bump=slab(13.2,4,1.6,1.0,rubber,0.2);bump.position.set(0,0.9,5.2);bot.add(bump); // front bumper
const fc=face(7.4,3.6);fc.position.set(0,4.4,6.52);bot.add(fc);                      // face screen
const dome=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.8,1.2,32),M(0x2a2b30,{roughness:.2,metalness:.3}));dome.position.set(0,7.3,-1.5);bot.add(dome); // sensor puck
const btn=new THREE.Mesh(new THREE.CylinderGeometry(0.6,0.6,0.25,24),gold);btn.position.set(2.8,7.0,2.2);bot.add(btn);
const light=new THREE.Mesh(new THREE.BoxGeometry(9,0.18,0.1),amber);light.position.set(0,1.45,7.45);bot.add(light); // light line
const wheels=[];[-1,1].forEach(sg=>{const pp=port('x');pp.position.set(sg*6.72,3.1,0);bot.add(pp);const stub=new THREE.Mesh(new THREE.BoxGeometry(0.9,1.6,1.6),grey);stub.position.set(sg*7.3,2.3,0);bot.add(stub)});
[-7.9,7.9].forEach(x=>{const w=new THREE.Mesh(new THREE.CylinderGeometry(1.7,1.7,0.9,28),rubber);w.rotation.z=Math.PI/2;w.position.set(x,1.7,0);w.castShadow=true;bot.add(w);
 const hub=new THREE.Mesh(new THREE.CylinderGeometry(0.8,0.8,0.95,20),gold);hub.rotation.z=Math.PI/2;hub.position.copy(w.position);bot.add(hub);wheels.push(w)});
[4.2,-4.2].forEach(z=>{const c=new THREE.Mesh(new THREE.SphereGeometry(0.55,16,12),grey);c.position.set(0,0.55,z);bot.add(c)});  // casters
// cleaning trail behind him
const clean=new THREE.Group();scene.add(clean);const cm=new THREE.MeshBasicMaterial({color:0xece7dd,transparent:true,opacity:.65});
let t=-5.5,last=performance.now(),acc=0;const Rp=24;
function loop(now){const dt=Math.min(.05,(now-last)/1000);last=now;t+=dt;
 const a=t*0.22,x=Math.cos(a)*Rp,z=Math.sin(a)*Rp*0.6;const nx=Math.cos(a+0.01)*Rp,nz=Math.sin(a+0.01)*Rp*0.6;
 bot.position.set(x,0,z);bot.rotation.y=Math.atan2(nx-x,nz-z);wheels.forEach(w=>w.rotation.x-=dt*2.6);
 acc+=dt;if(acc>0.25){acc=0;const s=new THREE.Mesh(new THREE.CircleGeometry(5.8,24),cm);s.rotation.x=-Math.PI/2;s.position.set(x,0.04,z);clean.add(s);if(clean.children.length>60)clean.remove(clean.children[0])}
 blink3d(fc.userData.eyes,t);{const p0=ctl.target.clone();ctl.target.lerp(new THREE.Vector3(bot.position.x,TGT,bot.position.z),0.06);cam.position.add(ctl.target.clone().sub(p0))}ctl.update();R.render(scene,cam);requestAnimationFrame(loop)}
requestAnimationFrame(loop);"""

TRAIL_JS = """// grass ground with rocks
const fl=new THREE.Mesh(new THREE.PlaneGeometry(400,400),M(0x6f8f4e,{roughness:.95}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;scene.add(fl);
const dirt=new THREE.Mesh(new THREE.PlaneGeometry(160,26),M(0x8a6f4f,{roughness:1}));dirt.rotation.x=-Math.PI/2;dirt.position.y=0.03;dirt.receiveShadow=true;scene.add(dirt);
for(let i=0;i<14;i++){const r=new THREE.Mesh(new THREE.DodecahedronGeometry(1+Math.random()*2.2,0),M(0x8c8a84,{roughness:.9}));r.position.set(-70+i*11+Math.random()*4,0.4,(Math.random()<.5?-1:1)*(16+Math.random()*12));r.rotation.set(Math.random(),Math.random(),0);r.castShadow=true;scene.add(r)}
const log=new THREE.Mesh(new THREE.CylinderGeometry(1.4,1.4,24,16),M(0x6b4a2f,{roughness:.9}));log.rotation.x=Math.PI/2;log.position.set(18,1.4,0);log.castShadow=true;scene.add(log); // something to climb
// COMET Trail: about 20 x 26 in footprint, 15 in tall, on two tracks
const bot=new THREE.Group();scene.add(bot);const up=new THREE.Group();bot.add(up);
const body=slab(20,15,5,7,white,0.6);body.position.y=6.6;up.add(body);
const deck=slab(17,12,4,0.4,white,0.3);deck.position.y=14.2;up.add(deck);
const st1=slab(21.3,16.3,5.6,0.26,gold,0);st1.position.y=7.8;up.add(st1);const st2=slab(21.3,16.3,5.6,0.1,gold,0);st2.position.y=8.3;up.add(st2);
const skid=slab(5,13,2,1.2,rubber,0.2);skid.position.set(9.4,5.4,0);up.add(skid);   // front skid plate
const fc=face(9.6,4.8);fc.rotation.y=Math.PI/2;fc.position.set(10.62,11.1,0);up.add(fc); // face on the front (+x)
[-4.2,4.2].forEach(z=>{const hl=new THREE.Mesh(new THREE.CylinderGeometry(0.9,0.9,0.5,20),new THREE.MeshBasicMaterial({color:0xfff4d6}));hl.rotation.z=Math.PI/2;hl.position.set(10.8,9.2,z);up.add(hl)}); // headlights
const rack=new THREE.Group();up.add(rack);const tube=(a,b)=>{const d=new THREE.Vector3().subVectors(b,a),m=new THREE.Mesh(new THREE.CylinderGeometry(0.28,0.28,d.length(),10),grey);
 m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());m.castShadow=true;rack.add(m)};
[[-6,-4.5],[6,-4.5],[6,4.5],[-6,4.5]].forEach(([x,z],i,A)=>{const n=A[(i+1)%4];tube(new THREE.Vector3(x,14.6,z),new THREE.Vector3(x,17.2,z));tube(new THREE.Vector3(x,17.2,z),new THREE.Vector3(n[0],17.2,n[1]))});
const lid=new THREE.Mesh(new THREE.CylinderGeometry(1.8,2,1.4,32),M(0x2a2b30,{roughness:.2,metalness:.3}));lid.position.set(-2,15.1,0);up.add(lid);
// tracks: stadium path, lugs move along it
const TR=3.4,TL=16,PER=2*TL+2*Math.PI*TR,NL=44;const tracks=[];
[-1,1].forEach(sg=>{const pp=port('z');pp.position.set(0,8.2,sg*8.32);up.add(pp);const arm=new THREE.Mesh(new THREE.BoxGeometry(2.4,6,1.6),M(0x3a3c40));arm.position.set(0,6.1,sg*9.3);arm.castShadow=true;bot.add(arm)});
[-11.6,11.6].forEach(z=>{const g=new THREE.Group();g.position.z=z;bot.add(g);
 [-TL/2,TL/2].forEach(x=>{const w=new THREE.Mesh(new THREE.CylinderGeometry(TR-0.5,TR-0.5,3.4,24),grey);w.rotation.x=Math.PI/2;w.position.set(x,TR,0);g.add(w)});
 [-4,0,4].forEach(x=>{const w=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.6,3.2,18),rubber);w.rotation.x=Math.PI/2;w.position.set(x,1.9,0);g.add(w)});
 const frame=new THREE.Mesh(new THREE.BoxGeometry(TL,2.6,1.2),M(0x3a3c40));frame.position.set(0,TR,z>0?-1.9:1.9);g.add(frame);
 const lugs=[];for(let i=0;i<NL;i++){const l=new THREE.Mesh(new THREE.BoxGeometry(1.05,0.6,3.8),rubber);l.castShadow=true;g.add(l);lugs.push(l)}tracks.push(lugs)});
function place(lugs,off){lugs.forEach((l,i)=>{let s=((i/NL)*PER+off)%PER;if(s<0)s+=PER;let x,y,a;
 if(s<TL){x=TL/2-s;y=0.3;a=0}else if(s<TL+Math.PI*TR){const q=(s-TL)/TR;x=-TL/2-Math.sin(q)*(TR-0.3);y=TR-Math.cos(q)*(TR-0.3);a=-q}
 else if(s<2*TL+Math.PI*TR){x=-TL/2+(s-TL-Math.PI*TR);y=2*TR-0.3;a=Math.PI}else{const q=(s-2*TL-Math.PI*TR)/TR;x=TL/2+Math.sin(q)*(TR-0.3);y=TR+Math.cos(q)*(TR-0.3);a=Math.PI-q}
 l.position.set(x,y,0);l.rotation.z=a})}
let t=0,last=performance.now(),off=0;
function loop(now){const dt=Math.min(.05,(now-last)/1000);last=now;t+=dt;
 const ph=(t*0.12)%2,dir=ph<1?1:-1,u=ph<1?ph:2-ph,x=-40+u*80;const v=dir*80*0.12;  // back and forth along the dirt path
 bot.position.x=x;bot.rotation.y=0;off-=v*dt;tracks.forEach(L=>place(L,off));
 const d=Math.abs(x-18),climb=d<9?Math.cos(d/9*Math.PI/2)*2.8:0;bot.position.y=climb;bot.rotation.z=d<9?(x<18?1:-1)*0.18*Math.sin(d/9*Math.PI):0; // tip over the log
 up.position.y=Math.sin(t*9)*0.08;blink3d(fc.userData.eyes,t);{const p0=ctl.target.clone();ctl.target.lerp(new THREE.Vector3(bot.position.x,TGT,bot.position.z),0.06);cam.position.add(ctl.target.clone().sub(p0))}ctl.update();R.render(scene,cam);requestAnimationFrame(loop)}
requestAnimationFrame(loop);"""

lite = page("lite", "COMET Lite", "COMET Lite", "Floors only. Small, simple, still COMET.",
    "A smaller, simpler COMET for one floor. Same look as his big brother (white squircle shell, dot-matrix eyes, gold pinstripe) and the same floor cleaning, but on two wheel pods with no stair legs, rings or arms. The wheel pods plug into the same limb ports as COMET\'s legs, so parts swap between them.",
    "#f7f7f5", LITE_JS, "0xeef0f2", "[30,20,34]", 3,
    [("Job", "Vacuum and wet-scrub hard floors and rugs on one level"),
     ("Size (concept)", "About 13 × 13 in footprint, 7 in tall: fits under most couches and beds"),
     ("Moves on", "2 wheel pods (COMET's wheel + tire) bolted into the side limb ports, + 2 casters"),
     ("Stairs", "No: cliff sensors keep him off the edge"),
     ("Arms", "None"),
     ("Face", "Same dot-matrix eyes and status colors as COMET"),
     ("Dock", "Charging only (a mini water dock is an open question)")],
    ["Final size and weight", "2-wheel or 4-wheel drive", "Vacuum + mop layout underneath", "Charging-only dock, or a mini water dock", "Which printed parts he shares with COMET (wheels, eyes, bumpers)"],
    "Concept: he drives a loop and leaves a clean path behind him.")

trail = page("trail", "COMET Trail", "COMET Trail", "Heavy-duty, on tracks, built for outside.",
    "A tough COMET on two track pods, for the yard, deck, sand and mud. The pods plug into the same limb ports as COMET\'s legs, so COMET can wear them too. Same face and paint job, a taller rugged body, headlights, a skid plate and a roll-bar rack on top.",
    "#f7f7f5", TRAIL_JS, "0xcfe3f2", "[50,22,38]", 7,
    [("Job", "Outdoor work: yard, deck, driveway, sand and mud (exact jobs to be decided)"),
     ("Size (concept)", "About 20 × 26 in footprint, 15 in tall"),
     ("Moves on", "2 track pods bolted into the side limb ports, each with its own motor, 2 end wheels and 3 road wheels"),
     ("Steps and curbs", "Climbs low curbs, roots and logs; stairs to be decided"),
     ("Arms / tools", "Roll-bar rack on top for tools; arms to be decided"),
     ("Face", "Same dot-matrix eyes, plus headlights"),
     ("Weather", "Rain and dust sealing to be designed")],
    ["Which outdoor jobs (leaves, debris, deck washing, hauling)", "Printed TPU tracks or bought rubber tracks", "Motors, battery size and run time", "Weatherproofing: seals, drains, covered ports", "Arms or tool mounts on the rack", "Dock or charging spot outside"],
    "Concept: he drives the dirt path and climbs over a log.")

import os
for d, html in (("lite", lite), ("trail", trail)):
    os.makedirs(d, exist_ok=True)
    open(f"{d}/index.html", "w").write(html)
print("built lite/index.html, trail/index.html")
