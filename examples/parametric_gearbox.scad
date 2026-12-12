// GPT-6.3 Astra — Parametric Planetary Gearbox Assembly (OpenSCAD)
// Open in OpenSCAD, adjust parameters below, and export STL for 3D printing.

$fn = 64;

module_m     = 2.0;   // Gear tooth module (mm)
sun_teeth    = 12;
planet_teeth = 12;
ring_teeth   = sun_teeth + 2 * planet_teeth; // 36 teeth
gear_height  = 10.0;
clearance    = 0.25;  // FDM 3D-printing radial clearance (mm)

module simple_gear(teeth, m, h, bore_r=0) {
    pitch_r = (teeth * m) / 2;
    outer_r = pitch_r + 0.85 * m;
    root_r  = pitch_r - 1.05 * m;

    difference() {
        union() {
            cylinder(r = root_r, h = h, center = true);
            for (i = [0 : teeth - 1]) {
                rotate([0, 0, i * 360 / teeth])
                translate([pitch_r, 0, 0])
                    cube([outer_r - root_r + 0.6, m * 1.15, h], center = true);
            }
        }
        if (bore_r > 0)
            cylinder(r = bore_r, h = h + 2, center = true);
    }
}

// 1. Central Sun Gear
color("#10B981")
simple_gear(sun_teeth, module_m, gear_height, bore_r = 4.0);

// 2. Three Orbiting Planet Gears
orbit_r = ((sun_teeth + planet_teeth) * module_m) / 2 + clearance;
for (k = [0 : 2]) {
    angle = k * 120;
    color("#38BDF8")
    rotate([0, 0, angle])
    translate([orbit_r, 0, 0])
    rotate([0, 0, 15])
        simple_gear(planet_teeth, module_m, gear_height, bore_r = 3.0);
}

// 3. Outer Ring Housing
color("#475569", 0.55)
difference() {
    cylinder(r = (ring_teeth * module_m) / 2 + 8, h = gear_height + 2, center = true);
    cylinder(r = (ring_teeth * module_m) / 2 + clearance, h = gear_height + 4, center = true);
}
