# Weight budget and stair loads for docs/strength.md. Run: python3 tools/strength.py
import math
LB=453.6
# weight budget, grams (estimates from parts list + typical part weights)
W=[("34 STS3215 servos (~55 g each)",34*55),("Other servos (2 finger servos, 18 micro servos)",2*60+18*13),
("Motors: 6 wheel, 9 small, ring winch",6*10+9*10+210),("Vacuum blower + water pump",200+100),
("Battery, 4S 5500 mAh",560),("Computer, cameras, lidar, screen, eyes, lights, sensors",280+61+47+60+60+100+70),
("Driver boards, power converters",300),("Printed shell, rings, limbs (PETG)",3500),("TPU tires, pads, seals",600),
("Tower arm gearing + tubes",320),("Wiring, screws, magnets",400),
("NEW: aluminum leg tubes",6*8.25*0.0068*LB),("NEW: leg belts, pulleys, bearings (12 joints)",12*40),
("Full clean-water tank + dust",300)]
tot=sum(g for _,g in W)
print("| Part | Weight |\n|---|---|")
for n,g in W: print(f"| {n} | {g/LB:.1f} lb |")
print(f"| **Total, fully loaded** | **{tot/LB:.1f} lb** |")
Wlb=tot/LB
STS=30*0.8681  # 30 kg-cm in lb-in
print("\nweight lb",round(Wlb,1),"STS3215 stall lb-in",round(STS,1))
for feet,share in ((4,0.35),(3,0.5)):
    F=Wlb*share;knee=F*3;hip=F*6
    print(f"{feet} feet: one leg {F:.1f} lb, knee {knee:.0f} lb-in (need {2*knee:.0f}), hip {hip:.0f} lb-in (need {2*hip:.0f})")
eff=0.95
print("knee 3:1",round(3*STS*eff),"hip 5:1",round(5*STS*eff))
# tubes
def Z(D,t):d=D-2*t;return math.pi*(D**4-d**4)/(32*D)
z=Z(0.5,0.049);F3=Wlb*0.5
print("tube Z",round(z,5),"femur stress psi",round(F3*4/z),"SF",round(35000/(F3*4/z),1),"arm stress",round(62/z),"SF",round(35000/(62/z),1))
# worm thrust: 2 lb at 22 in + arm own ~18 lb-in => 62 lb-in at wheel; wheel pitch radius 15 mm
print("worm thrust lb",round(62/(15/25.4)))
print("speed: servo ~45 rpm -> knee",45/3,"rpm hip",45/5,"rpm =",45/5*6,"deg/s")
