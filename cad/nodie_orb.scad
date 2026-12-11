// ============================================================
//  Nodie Clock-Orb  —  desk enclosure, v1 (parametric)
//  Target: Raspberry Pi 4  +  Waveshare 4" DSI Round Touch (720x720)
//  Idles as a round clock; blooms into Nodie when called.
//  Units: millimetres.
//
//  USAGE
//    Open in OpenSCAD. Set PART below to choose what to render,
//    press F6 (full render), then File > Export > Export as STL.
//    Print body + cap + foot separately (orientations noted).
//
//  !! VERIFY the Waveshare 4" DSI Round module dimensions against
//     the current datasheet before printing — the screen_* values
//     here are close but should be confirmed (panel outline, FPC
//     exit side, driver-board footprint, mounting holes).
// ============================================================

/* [What to render] */
// body | cap | foot | assembly
PART = "assembly";

$fn = 160;

/* ---------- Display: Waveshare 4" DSI Round (CONFIRM) ---------- */
screen_visible_dia = 90;   // active (lit) circular area
screen_glass_dia   = 103;  // round cover-glass / panel outer diameter
screen_stack       = 6;    // glass + panel thickness (front stack)
driver_w           = 52;   // DSI driver board behind panel (approx)
driver_h           = 52;
driver_clear       = 10;   // depth reserved behind panel for board + FPC

/* ---------- Raspberry Pi 4 ---------- */
pi_w = 85; pi_l = 56;
pi_hx = 58; pi_hy = 49;    // mounting-hole pitch
pi_standoff_h = 5;
pi_board_clear = 22;       // depth for Pi + USB speakerphone cable room

/* ---------- Enclosure ---------- */
wall     = 3;
bezel    = 7;                               // bezel ring: glass -> outer face
body_dia = screen_glass_dia + 2*bezel;      // ~117 mm outer
front_face_inset = 1.2;                      // glass sits this far below bezel
body_depth = screen_stack + driver_clear + pi_board_clear + wall; // ~41+wall
tilt_deg = 13;                               // backward tilt on the foot
lip = 2.4;                                   // body/cap register lip

/* ---------- Speaker crescent (vent + design cue) ---------- */
grille_n   = 9;
grille_r   = screen_visible_dia/2 + 4;       // just outside the lit area, low
grille_slot_w = 2.2;
grille_slot_l = 9;

/* ===================== helpers ===================== */
module ring(od, id, h){
    difference(){
        cylinder(d=od, h=h);
        translate([0,0,-0.5]) cylinder(d=id, h=h+1);
    }
}

module screw_post(h, d_out=6, d_hole=2.6){
    difference(){
        cylinder(d=d_out, h=h);
        translate([0,0,2]) cylinder(d=d_hole, h=h);   // self-tap pilot
    }
}

// crescent of vent slots low on the face
module grille(){
    for(i=[0:grille_n-1]){
        a = -60 + i*(120/(grille_n-1));          // spread across the bottom arc
        rotate([0,0,a])
          translate([0, -grille_r, 0])
            hull(){
               cylinder(d=grille_slot_w, h=40, center=true);
               translate([0,-grille_slot_l,0]) cylinder(d=grille_slot_w, h=40, center=true);
            }
    }
}

/* ===================== FRONT BODY ===================== */
// The round barrel: open at the back (cap closes it), screen opening at front.
module body(){
    difference(){
        union(){
            // outer barrel
            cylinder(d=body_dia, h=body_depth);
            // front bezel is just the top rim of the barrel (closed face below)
        }
        // hollow interior
        translate([0,0,wall])
            cylinder(d=body_dia-2*wall, h=body_depth);

        // screen glass pocket (round) through the front
        translate([0,0,-0.5])
            cylinder(d=screen_glass_dia, h=wall+screen_stack+0.5);
        // visible aperture all the way through the front face
        translate([0,0,-0.5])
            cylinder(d=screen_visible_dia, h=wall+front_face_inset+0.5);

        // speaker crescent through the front face
        translate([0,0,-0.5]) grille();

        // back register lip (recess for cap)
        translate([0,0,body_depth-lip])
            ring(body_dia+0.1, body_dia-2*wall, lip+1);
    }

    // interior shelf that the round panel rests against (ring)
    translate([0,0,wall+screen_stack])
        ring(screen_glass_dia+2*wall-0.2, screen_glass_dia-6, 2);

    // Pi 4 standoffs on an internal cross-rib plate
    pi_z = wall + screen_stack + driver_clear;
    translate([0,0,pi_z]){
        // four posts at the Pi hole pattern, centred
        for(sx=[-1,1], sy=[-1,1])
            translate([sx*pi_hx/2, sy*pi_hy/2, 0]) screw_post(pi_standoff_h);
    }
}

/* ===================== REAR CAP ===================== */
module cap(){
    difference(){
        union(){
            cylinder(d=body_dia, h=wall);
            // register lip that keys into the body
            translate([0,0,wall-0.01])
                ring(body_dia-2*wall, body_dia-2*wall-2*lip, lip);
        }
        // vent slots (concentric arcs)
        for(r=[body_dia/2-10 : -8 : 18])
            for(a=[0:30:330])
                rotate([0,0,a])
                  translate([r,0,-0.5])
                    hull(){ cylinder(d=2.2,h=wall+1); translate([5,0,0]) cylinder(d=2.2,h=wall+1);}
        // cable exit (USB-C power + USB speakerphone) low-rear
        translate([0,-body_dia/2+9,-0.5])
            hull(){ cylinder(d=9,h=wall+1); translate([0,-6,0]) cylinder(d=9,h=wall+1);}
        // cap screw clearances (into body wall posts) — optional
    }
}

/* ===================== TILT FOOT ===================== */
// A wedge cradle: the orb lies in a shallow saddle, tipped back tilt_deg.
module foot(){
    saddle_r = body_dia/2 + wall + 1.5;
    difference(){
        // chunky base block
        hull(){
            translate([-saddle_r, -18, 0]) cube([2*saddle_r, 36, 2]);
            translate([-saddle_r*0.7, -10, 28]) cube([2*saddle_r*0.7, 20, 2]);
        }
        // cradle cut: a tilted cylinder the orb nests into
        rotate([tilt_deg,0,0])
            translate([0,0,-saddle_r+22])
                rotate([0,90,0])
                    cylinder(d=body_dia+3, h=body_dia, center=true);
        // lighten the underside
        translate([0,0,-1]) scale([0.8,0.8,1]) cylinder(d=body_dia*0.7,h=3,center=true);
    }
}

/* ===================== LAYOUT ===================== */
if (PART=="body")  body();
else if (PART=="cap")   cap();
else if (PART=="foot")  foot();
else {  // assembly preview (not for printing)
    color("DarkSlateGray") body();
    color("DimGray") translate([0,0,body_depth-wall+0.5]) cap();
    // represent the screen glass
    color([1,1,1,0.25]) translate([0,0,wall]) cylinder(d=screen_glass_dia, h=screen_stack);
    // orange ring hint on the lit area
    color([0.97,0.58,0.10]) translate([0,0,wall+0.2]) ring(screen_visible_dia, screen_visible_dia-7, 0.6);
    // foot under a tilted orb
    color("Gainsboro") translate([0,0,-body_dia/2-6]) rotate([tilt_deg,0,0]) translate([0,0,body_dia/2+6]) foot();
}
