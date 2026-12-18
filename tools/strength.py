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
for feet,share in ((4,0.35),(3,0.5),(1,1.0)):
    F=Wlb*share;knee=F*3;hip=F*6
    print(f"{feet} feet: one leg {F:.1f} lb, knee {knee:.0f} lb-in, hip {hip:.0f} lb-in")
knee_t=5*STS*0.95;hip_t=10*STS*0.9   # knee 5:1 one belt; hip 10:1 two belts (5:1 then 2:1)
print("knee 5:1",round(knee_t),"x single leg",round(knee_t/(Wlb*3),2),"| hip 10:1",round(hip_t),"x single leg",round(hip_t/(Wlb*6),2))
def Z(D,t):d=D-2*t;return math.pi*(D**4-d**4)/(32*D)
z=Z(0.5,0.049)
print("tube: single leg stress psi",round(Wlb*4/z),"SF",round(35000/(Wlb*4/z),1),"| arm stress",round(62/z),"SF",round(35000/(62/z),1))
print("worm thrust lb",round(62/(15/25.4)))
print("speed: servo ~45 rpm -> knee",45/5,"rpm, hip",45/10,"rpm =",45/10*6,"deg/s")
