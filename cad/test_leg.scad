// Skitter — test wheel-leg (hip + knee + wheel), parametric. REFERENCE ONLY.
// The printed parts (stl/, gcode/) come from cad/build_stl.py, which supersedes this file:
// M3 radial horn slots, weight-saving windows, spoked wheel, Pololu micro metal gearmotor pocket.
// This is a simplified version of one of Skitter's six base limbs (see docs/test-leg.md).

part = "all";  // "all" | "hip_bracket" | "femur" | "tibia" | "wheel" | "tire"

/* ---------- servo (serial-bus ~35 kg·cm class, e.g. STS3215 size) ---------- */
servo_l = 45.2;   // body length
servo_w = 24.7;   // body width
servo_h = 35.0;   // body height (without horn)
servo_tab_l = 7;  // mounting ear length each side
horn_d  = 20;     // round horn diameter
horn_holes_r = 7; // horn screw circle radius
horn_screw_d = 3.4;  // M3 horn screws (build_stl.py uses radial slots)
clear = 0.3;      // print clearance

/* ---------- leg geometry (sized for steps up to ~210 mm rise) ---------- */
femur_len = 120;  // hip axis -> knee axis
tibia_len = 130;  // knee axis -> wheel axis
bar_w = 30;
bar_t = 6;
wall  = 3;

/* ---------- wheel: N20 gear motor ---------- */
n20_w = 12.2; n20_h = 10.2; n20_len = 25;  // gearbox+motor body pocket
shaft_d = 3.1;    // D-shaft
wheel_d = 60;     // hub diameter (tire adds 2*tire_t)
wheel_w = 20;
tire_t  = 4;      // TPU tire thickness

$fn = 64;

module horn_pattern(h) {
  cylinder(d = 6, h = h);  // center boss clearance
  for (a = [0:90:270]) rotate([0,0,a]) translate([horn_holes_r,0,0]) cylinder(d = horn_screw_d, h = h);
}

module servo_pocket() {
  // body + ears + cable slot
  translate([-servo_l/2-clear, -servo_w/2-clear, 0]) cube([servo_l+2*clear, servo_w+2*clear, servo_h]);
  translate([-servo_l/2-servo_tab_l, -servo_w/2-clear, servo_h-6]) cube([servo_l+2*servo_tab_l, servo_w+2*clear, 3]);
  translate([servo_l/2-2, -4, 0]) cube([8, 8, 10]);
}

// Hip bracket: cradles the hip servo; bolts to test rig / body
module hip_bracket() {
  difference() {
    translate([-servo_l/2-servo_tab_l-wall, -servo_w/2-wall, 0])
      cube([servo_l+2*servo_tab_l+2*wall, servo_w+2*wall, servo_h-3+wall]);
    translate([0,0,wall]) servo_pocket();
    // ear screw holes
    for (x = [-1,1]) for (y = [-1,1])
      translate([x*(servo_l/2+servo_tab_l/2), y*(servo_w/2-4), 0]) cylinder(d = 2.6, h = 100);
    // rig mounting holes in base
    for (x = [-15,15]) translate([x,0,-1]) cylinder(d = 3.4, h = wall+2);
  }
}

// Femur: hip horn at one end, knee servo cradle at the other
module femur() {
  difference() {
    union() {
      hull() {
        cylinder(d = bar_w, h = bar_t);
        translate([femur_len,0,0]) cylinder(d = bar_w, h = bar_t);
      }
      // knee servo cradle walls
      translate([femur_len - servo_l/2 - wall, -servo_w/2 - wall, 0])
        cube([servo_l + 2*wall, servo_w + 2*wall, servo_h*0.6]);
    }
    translate([0,0,-1]) horn_pattern(bar_t+2);
    translate([femur_len,0,bar_t]) servo_pocket();
    // lightening slot
    hull() { translate([28,0,-1]) cylinder(d=10,h=bar_t+2); translate([femur_len-servo_l/2-12,0,-1]) cylinder(d=10,h=bar_t+2); }
  }
}

// Tibia: knee horn at top, N20 wheel motor pocket at the foot
module tibia() {
  difference() {
    union() {
      hull() {
        cylinder(d = bar_w, h = bar_t);
        translate([tibia_len,0,0]) cylinder(d = bar_w, h = bar_t);
      }
      // motor housing at foot
      translate([tibia_len - n20_len/2, -(n20_w/2+wall), 0])
        cube([n20_len, n20_w+2*wall, n20_h+2*wall]);
    }
    translate([0,0,-1]) horn_pattern(bar_t+2);
    // N20 pocket (shaft exits +y side through the bar)
    translate([tibia_len - n20_len/2 - 0.1, -n20_w/2, wall]) cube([n20_len+0.2, n20_w, n20_h]);
    hull() { translate([24,0,-1]) cylinder(d=10,h=bar_t+2); translate([tibia_len-n20_len/2-10,0,-1]) cylinder(d=10,h=bar_t+2); }
  }
}

// Wheel hub (PETG) with D-shaft bore and tire groove
module wheel() {
  difference() {
    cylinder(d = wheel_d, h = wheel_w);
    // D-shaft
    translate([0,0,-1]) difference() {
      cylinder(d = shaft_d, h = wheel_w+2);
      translate([shaft_d/2-0.5, -shaft_d, 0]) cube([shaft_d, 2*shaft_d, wheel_w+2]);
    }
    // grub screw
    translate([0,0,wheel_w/2]) rotate([0,90,0]) cylinder(d = 2.5, h = wheel_d);
    // tire seat groove
    translate([0,0,3]) difference() { cylinder(d = wheel_d+1, h = wheel_w-6); cylinder(d = wheel_d-3, h = wheel_w-6); }
    // spokes cutouts
    for (a = [0:60:300]) rotate([0,0,a]) translate([wheel_d*0.28,0,-1]) cylinder(d = wheel_d*0.22, h = wheel_w+2);
  }
}

// Tire (print in TPU 95A)
module tire() {
  difference() {
    cylinder(d = wheel_d + 2*tire_t, h = wheel_w - 6);
    translate([0,0,-1]) cylinder(d = wheel_d - 3 + 0.4, h = wheel_w);
    // tread grooves
    for (a = [0:15:345]) rotate([0,0,a]) translate([wheel_d/2+tire_t-1, -1, -1]) cube([3, 2, wheel_w]);
  }
}

if (part == "hip_bracket") hip_bracket();
else if (part == "femur") femur();
else if (part == "tibia") tibia();
else if (part == "wheel") wheel();
else if (part == "tire") tire();
else {
  // layout for preview
  hip_bracket();
  translate([0, 60, 0]) femur();
  translate([0, 110, 0]) tibia();
  translate([180, 60, 0]) wheel();
  translate([180, 140, 0]) tire();
}
