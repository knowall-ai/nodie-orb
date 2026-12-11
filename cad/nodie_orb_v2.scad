// Nodie Clock-Orb v2 -- millimetres, OpenSCAD 2021.01 syntax.
// Rear loading: display, prewired driver/carrier, speaker, Pi, then rear cap.
// Coordinates: X right, Y up, Z front-to-rear. Front face Z=0.
// Preview electronics are envelopes, NOT manufacturer CAD. See README_v2.md.

/* ======================== PARAMETERS ======================== */
PART = "assembly"; // body | rear_cap | foot | speaker_mount | assembly
// Additional service part: PART="screen_retainer" (export one).
PRINT_ORIENT = true; // only affects individual parts; assembly stays desk-oriented
SHOW_COMPONENTS = true;
SECTION = false; // assembly only: remove X>0; never use for STL export
QUALITY = 128; // 64 draft, 128 export; small holes override locally
$fn = QUALITY;

// Display DEFAULTS TO VERIFY; aperture masks inactive glass only.
screen_glass_dia = 103;
screen_visible_dia = 90;
screen_stack = 5;
aperture_margin = 0.5; // radial extra around active image
screen_shelf_z = 2.8;
gasket_t = 0.6; // compressed closed-cell foam
screen_radial_clear = 0.2; // PER SIDE
retainer_t = 2.4;
retainer_overlap = 1.5; // glass perimeter covered from behind
retainer_foam = 0.5;
screen_screw_angles = [35,145,215,325];
screen_boss_d = 7;
screen_screw_radius = 55;
fpc_side_angle = 0; // 0=right, 90=top; viewed in XY model coordinates
fpc_width = 16;
fpc_radial_reach = 8;
fpc_rear_clear = 5;

// Driver board on small side shelves, held with foam tape + two cable ties.
driver_w = 48;
driver_h = 38;
driver_t = 1.6;
driver_component_h = 5;
driver_x = 0;
driver_y = 8;
driver_gap = 5;
driver_shelf_w = 5;
driver_tie_w = 3;

// Pi component side faces rear; actual hole pattern is NOT centred on PCB.
pi_w = 85;
pi_h = 56;
pi_t = 1.6;
pi_hole_pitch_x = 58;
pi_hole_pitch_y = 49;
pi_hole_edge_x = 3.5;
pi_hole_edge_y = 3.5;
pi_x = 0;
pi_y = 12;
pi_post_h = 6;
pi_post_d = 6;
pi_under_clear = 3;
pi_connector_h = 20;
cooling_extra = 7;
rear_wiring_clear = 12;
pi_pilot_d = 2.1; // M2.5 plastic tapping pilot; calibrate on a coupon
pi_pilot_depth = 5;
OPTIONAL_IO_CUTOUT = false;
io_y = 12;
io_height = 46;
io_z_length = 24;

// Down-firing speaker: motor above horizontal baffle; cone faces -Y.
speaker_dia = 40;
speaker_depth = 18;
speaker_cut_dia = 36;
speaker_frame_w = 46; // square flange envelope; verify real driver's ears
speaker_hole_pitch = 32;
speaker_screw_pilot = 2.4; // M3 plastic tapping pilot
speaker_mount_size = 60;
speaker_mount_t = 3;
speaker_z = 44;
speaker_duct_h = 7;
speaker_gasket_t = 0.5;
duct_gasket_t = 0.5; // compressed perimeter foam below removable baffle
speaker_mount_pitch = 52;
duct_wall = 2.4;
grille_hole_d = 2.8;
grille_pitch = 4.8;
grille_radius = 18;
// USB speakerphone alternative: replace the driver + amplifier with a measured
// module cradle, adjust depth/duct, and preserve its microphone/echo paths.
// A passive speaker CANNOT be wired directly to Pi GPIO or USB.

// Shell and screw joints. 0.2 mm sliding clearance is radial/per side.
body_dia = 144;
front_rim_extra = 6; // radial width outside cover glass
front_flare_depth = 18; // printable flare to full barrel
wall = 3;
edge_chamfer = 1.2; // chamfered circle ends, no expensive 3D Minkowski
bottom_y = -62; // real flat underside, chord across the round shell
cap_t = 3;
register_h = 4;
register_t = 1.8;
fit_clear = 0.2;
cap_screw_angles = [45,135,225,315];
cap_boss_d = 9;
cap_pilot_d = 2.5;
cap_pilot_depth = 11;
cap_screw_clear = 3.4;
cap_head_d = 6.4;
cap_head_depth = 1.6;
vent_w = 2.5;
vent_l = 15;
vent_pitch_x = 7;
vent_pitch_y = 20;
power_w = 14; // cable plug envelope, not a bare USB-C receptacle
power_h = 9;
power_x = 0;
power_y = -28; // rear/bottom; above the acoustic duct
strain_notch_w = 5;
strain_notch_h = 3;
strain_tie_pitch = 20;

// Same foot printed THREE times; angled sockets align all stems with desk normal.
tilt_deg = 12;
foot_dia = 18;
foot_h = 12;
foot_stem_d = 6;
foot_stem_h = 7;
foot_interference = 0.2; // DIAMETRAL: 6.0 stem into 5.8 bore
foot_socket_wall = 3;
foot_front_x = 32;
foot_front_z = 10;
foot_rear_z_margin = 7;
FOOT_SCREWS = false; // optional M3 x 8 from inside, into TPU pilot
foot_pilot_d = 2.4;

/* ===================== DERIVED GEOMETRY ===================== */
eps = 0.05;
R = body_dia/2;
inner_r = R-wall;
front_r = screen_glass_dia/2 + front_rim_extra;
function envelope_r(z) = front_r + (R-front_r)*(z-edge_chamfer)/(front_flare_depth-edge_chamfer);
pocket_r = screen_glass_dia/2 + screen_radial_clear;
screen_back_z = screen_shelf_z + gasket_t + screen_stack;
retainer_z = screen_back_z + retainer_foam;
driver_z = retainer_z + retainer_t + driver_gap;
pi_rail_z = driver_z + driver_t + driver_component_h + pi_under_clear;
pi_board_z = pi_rail_z + wall + pi_post_h;
duct_half = speaker_mount_size/2;
speaker_baffle_y = bottom_y + wall + speaker_duct_h + duct_gasket_t;
speaker_top_y = speaker_baffle_y + speaker_mount_t + speaker_gasket_t + speaker_depth;
carrier_ring_min_y = speaker_baffle_y + speaker_mount_t + 6;
body_depth = max(pi_board_z + pi_t + pi_connector_h + cooling_extra + rear_wiring_clear,
                 speaker_z + duct_half + wall + 18);
cap_boss_r = inner_r - cap_boss_d/2 + 0.6;
foot_rear_z = body_depth-foot_rear_z_margin;
foot_axis = [0,cos(tilt_deg),-sin(tilt_deg)];
foot_locations = [[-foot_front_x,foot_front_z],[foot_front_x,foot_front_z],[0,foot_rear_z]];
pi_xholes = [pi_x-pi_w/2+pi_hole_edge_x,
             pi_x-pi_w/2+pi_hole_edge_x+pi_hole_pitch_x];
pi_yholes = [pi_y-pi_h/2+pi_hole_edge_y,
             pi_y-pi_h/2+pi_hole_edge_y+pi_hole_pitch_y];
function polar(r,a) = [r*cos(a),r*sin(a)];
function socket_pos(p) = [p[0],bottom_y-(foot_rear_z-p[1])*tan(tilt_deg),p[1]];
function add(a,b) = [a[0]+b[0],a[1]+b[1],a[2]+b[2]];
function mul(a,s) = [a[0]*s,a[1]*s,a[2]*s];

assert(R>pocket_r+wall+screen_boss_d, "Shell too small for display bosses");
assert(screen_visible_dia/2+aperture_margin < screen_glass_dia/2-retainer_overlap);
assert(bottom_y < -pocket_r-wall, "Flat bottom intersects screen");
assert(grille_pitch > grille_hole_d+1, "Grille ligaments too thin");
assert(speaker_mount_pitch/2 < duct_half-1);
assert(speaker_frame_w < speaker_mount_pitch+speaker_screw_pilot,
       "Check driver flange vs outer baffle screws");
assert(speaker_top_y+2 < pi_y-pi_h/2, "Speaker collides with Pi");
assert(speaker_z-duct_half > screen_back_z+wall, "Speaker hits screen");
assert(foot_stem_d > foot_interference && foot_stem_h > 3);
assert(front_flare_depth > screen_shelf_z && R-front_r <= front_flare_depth-edge_chamfer,
       "Front flare exceeds 45 degrees or has invalid depth");
assert(bottom_y+wall+speaker_duct_h < -screen_glass_dia/2-screen_radial_clear,
       "Fixed acoustic duct blocks rear loading of display");
assert(body_dia < 220 && body_depth+cap_t < 220, "220 mm bed exceeded");
assert(PART=="body" || PART=="rear_cap" || PART=="foot" ||
       PART=="speaker_mount" || PART=="screen_retainer" || PART=="assembly",
       "Unknown PART selector");

/* ======================= HELPERS =========================== */
module annulus(ro,ri,h) {
    difference() { cylinder(r=ro,h=h); translate([0,0,-eps]) cylinder(r=ri,h=h+2*eps); }
}
module along_up() { rotate([90,0,0]) children(); } // +Z becomes -Y
module foot_axis_frame() { rotate([-90-tilt_deg,0,0]) children(); }
module clipped_round(h,r=R) {
    intersection() {
        union() {
            cylinder(r1=r-edge_chamfer,r2=r,h=edge_chamfer);
            translate([0,0,edge_chamfer-eps]) cylinder(r=r,h=h-2*edge_chamfer+2*eps);
            translate([0,0,h-edge_chamfer]) cylinder(r1=r,r2=r-edge_chamfer,h=edge_chamfer);
        }
        translate([-r-1,bottom_y,0]) cube([2*r+2,2*r+1,h]);
    }
}
// Narrow front with a flared barrel; cap uses constant-radius clipped_round.
module body_envelope() {
    intersection() {
        union() {
            cylinder(r1=front_r-edge_chamfer,r2=front_r,h=edge_chamfer);
            translate([0,0,edge_chamfer-eps])
                cylinder(r1=front_r,r2=R,h=front_flare_depth-edge_chamfer+eps);
            translate([0,0,front_flare_depth-eps])
                cylinder(r=R,h=body_depth-front_flare_depth-edge_chamfer+2*eps);
            translate([0,0,body_depth-edge_chamfer])
                cylinder(r1=R,r2=R-edge_chamfer,h=edge_chamfer);
        }
        translate([-R,bottom_y,0]) cube([2*R,2*R,body_depth]);
    }
}
module zhole(x,y,z,d,h) { translate([x,y,z]) cylinder(d=d,h=h,$fn=32); }
module capsule(w,l,h) {
    hull() for(y=[-(l-w)/2,(l-w)/2]) translate([0,y,0]) cylinder(d=w,h=h,$fn=24);
}
// Carrier rails lie forward of the Pi; narrow beams support each pair of posts.
// Open lower arcs keep the raised carrier rings out of the acoustic duct/baffle.
module carrier_arc() {
    intersection() {
        annulus(screen_screw_radius+2,screen_screw_radius-2,wall);
        translate([-R,carrier_ring_min_y,0]) cube([2*R,2*R,wall]);
    }
}
module pi_supports() {
    for(y=pi_yholes) {
        reach = sqrt(pow(screen_screw_radius+2,2)-y*y);
        translate([-reach,y-pi_post_d/2,pi_rail_z]) cube([2*reach,pi_post_d,wall]);
        for(x=pi_xholes) translate([x,y,pi_rail_z+wall-eps])
            cylinder(d=pi_post_d,h=pi_post_h+eps,$fn=48);
    }
}
module screen_bosses() {
    for(a=screen_screw_angles) {
        p=polar(screen_screw_radius,a);
        // Radial webs stay outside the 103.4 mm glass pocket.
        hull() for(r=[screen_screw_radius,inner_r-1]) {
            q=polar(r,a);
            translate([q[0],q[1],screen_shelf_z-eps])
                cylinder(d=screen_boss_d,h=retainer_z-screen_shelf_z+eps,$fn=40);
        }
    }
}
module driver_shelves() {
    for(s=[-1,1]) {
        yy=driver_y+s*(driver_h/2-driver_shelf_w/2);
        // Shelves terminate in the removable carrier perimeter.
        reach=sqrt(pow(screen_screw_radius+2,2)-yy*yy);
        translate([-reach,yy-driver_shelf_w/2,driver_z-wall])
            cube([2*reach,driver_shelf_w,wall]);
    }
}
module acoustic_duct() {
    // Sealed FRONT cavity only: speaker's rear shares the main enclosure volume.
    // Top left open for removable baffle; wire stays on rear side of diaphragm.
    difference() {
        translate([-duct_half,bottom_y+wall-eps,speaker_z-duct_half])
            cube([speaker_mount_size,speaker_duct_h+eps,speaker_mount_size]);
        translate([-duct_half+duct_wall,bottom_y+wall-2*eps,speaker_z-duct_half+duct_wall])
            cube([speaker_mount_size-2*duct_wall,speaker_duct_h+3*eps,
                  speaker_mount_size-2*duct_wall]);
    }
    // Pads inside duct corners support four removable baffle screws.
    for(x=[-speaker_mount_pitch/2,speaker_mount_pitch/2],
        z=[speaker_z-speaker_mount_pitch/2,speaker_z+speaker_mount_pitch/2])
        translate([x,speaker_baffle_y-duct_gasket_t,z]) along_up()
            cylinder(d=7,h=speaker_duct_h,$fn=40);
}
module foot_plinths() {
    for(p=foot_locations) {
        s=socket_pos(p);
        hull() {
            translate(s) foot_axis_frame()
                cylinder(d=foot_stem_d+2*foot_socket_wall,h=foot_stem_h+2,$fn=48);
            translate([p[0],bottom_y+wall,p[1]]) foot_axis_frame()
                cylinder(d=foot_stem_d+2*foot_socket_wall,h=2,$fn=48);
        }
    }
}
module fpc_cut() {
    rotate([0,0,fpc_side_angle])
        translate([pocket_r-fpc_radial_reach,-fpc_width/2,screen_shelf_z])
            cube([2*fpc_radial_reach,fpc_width,
                  retainer_z+retainer_t+fpc_rear_clear-screen_shelf_z]);
}

/* ========================== BODY =========================== */
module body() {
    difference() {
        union() {
            difference() {
                body_envelope();
                // Main cavity, leaving a flat 3 mm underside and front shelf.
                intersection() {
                    union() {
                        translate([0,0,screen_shelf_z])
                            cylinder(r1=envelope_r(screen_shelf_z)-wall,r2=inner_r,
                                     h=front_flare_depth-screen_shelf_z);
                        translate([0,0,front_flare_depth-eps])
                            cylinder(r=inner_r,h=body_depth-front_flare_depth+2*eps);
                    }
                    translate([-R,bottom_y+wall,screen_shelf_z]) cube([2*R,2*R,body_depth+eps]);
                }
                translate([0,0,-eps]) cylinder(r=screen_visible_dia/2+aperture_margin,
                                               h=screen_shelf_z+2*eps);
            }
            // Cylindrical locating fence, bonded to the front shelf.
            translate([0,0,screen_shelf_z-eps])
                annulus(pocket_r+wall,pocket_r,screen_back_z-screen_shelf_z+eps);
            intersection() { screen_bosses(); body_envelope(); }
            acoustic_duct();
            foot_plinths();
            for(a=cap_screw_angles) {
                p=polar(cap_boss_r,a);
                // Bottom boss is raised to join the flat floor, not below it.
                yy=max(p[1],bottom_y+wall+cap_boss_d/2-0.6);
                intersection() {
                  body_envelope();
                  hull() {
                    translate([p[0],yy,body_depth-cap_pilot_depth-2])
                        cylinder(d=cap_boss_d,h=cap_pilot_depth+2,$fn=48);
                    q=polar(inner_r-2,a);
                    translate([q[0],max(q[1],bottom_y+wall/2),body_depth-cap_pilot_depth-2])
                        cylinder(d=cap_boss_d,h=cap_pilot_depth+2,$fn=48);
                  }
                }
            }
        }
        // Trim boss roots to preserve the full radial glass clearance.
        translate([0,0,screen_shelf_z])
            cylinder(r=pocket_r,h=screen_back_z-screen_shelf_z+eps);
        fpc_cut();
        for(a=screen_screw_angles) {
            p=polar(screen_screw_radius,a);
            zhole(p[0],p[1],screen_shelf_z+0.5,cap_pilot_d,retainer_z-screen_shelf_z+eps);
        }
        for(a=cap_screw_angles) {
            p=polar(cap_boss_r,a);
            zhole(p[0],max(p[1],bottom_y+wall+cap_boss_d/2-0.6),
                  body_depth-cap_pilot_depth,cap_pilot_d,cap_pilot_depth+eps);
        }
        // Grille drills ONLY the underside, not the bezel or the baffle.
        for(x=[-grille_radius:grille_pitch:grille_radius],
            dz=[-grille_radius:grille_pitch:grille_radius])
            if(x*x+dz*dz <= pow(grille_radius-grille_hole_d/2,2))
                translate([x,bottom_y+wall+eps,speaker_z+dz]) along_up()
                    cylinder(d=grille_hole_d,h=wall+2*eps,$fn=24);
        for(x=[-speaker_mount_pitch/2,speaker_mount_pitch/2],
            z=[speaker_z-speaker_mount_pitch/2,speaker_z+speaker_mount_pitch/2])
            translate([x,speaker_baffle_y+eps,z]) along_up()
                cylinder(d=cap_pilot_d,h=speaker_duct_h-1,$fn=32);
        for(p=foot_locations) {
            s=socket_pos(p);
            translate(add(s,mul(foot_axis,-eps))) foot_axis_frame()
                cylinder(d=foot_stem_d-foot_interference,h=foot_stem_h+0.3+eps,$fn=48);
            if(FOOT_SCREWS) {
                translate(add(s,mul(foot_axis,foot_stem_h))) foot_axis_frame()
                    cylinder(d=cap_screw_clear,h=30,$fn=32);
                // Deep head access leaves a 1.7 mm ceiling above the socket.
                translate(add(s,mul(foot_axis,foot_stem_h+2))) foot_axis_frame()
                    cylinder(d=cap_head_d,h=30,$fn=40);
            }
        }
        if(OPTIONAL_IO_CUTOUT)
            translate([pi_x+pi_w/2-1,io_y-io_height/2,pi_board_z])
                cube([R,io_height,io_z_length]);
    }
}

/* ====================== SCREEN RETAINER ==================== */
module screen_retainer() {
    // Screen ring + removable Pi/driver carrier; foam cushions inactive perimeter.
    difference() {
        union() {
            annulus(pocket_r-0.3,screen_glass_dia/2-retainer_overlap,retainer_t);
            // Integral Pi/driver mounts live on this removable subassembly:
            // fixed transverse rails in the shell would prevent screen insertion.
            translate([0,0,-retainer_z]) {
                driver_shelves();
                pi_supports();
                translate([0,0,pi_rail_z]) carrier_arc();
                // Driver shelves connect via their own shallow perimeter ring.
                translate([0,0,driver_z-wall]) carrier_arc();
            }
            for(a=screen_screw_angles) {
                p=polar(screen_screw_radius,a);
                translate([p[0],p[1],0])
                    cylinder(d=screen_boss_d,h=pi_rail_z+wall-retainer_z,$fn=40);
            }
            for(a=screen_screw_angles) hull() for(r=[pocket_r-2,screen_screw_radius]) {
                p=polar(r,a);
                translate([p[0],p[1],0]) cylinder(d=screen_boss_d,h=retainer_t,$fn=40);
            }
        }
        translate([0,0,-eps]) cylinder(r=screen_glass_dia/2-retainer_overlap,h=retainer_t+2*eps);
        for(a=screen_screw_angles) {
            p=polar(screen_screw_radius,a);
            zhole(p[0],p[1],-eps,cap_screw_clear,pi_rail_z+wall-retainer_z+2*eps);
        }
        for(x=pi_xholes,y=pi_yholes)
            zhole(x,y,pi_board_z-retainer_z-pi_pilot_depth,pi_pilot_d,pi_pilot_depth+eps);
        for(s=[-1,1],side=[-1,1])
            translate([driver_x+side*(driver_w/2+2),
                       driver_y+s*(driver_h/2-driver_shelf_w/2),driver_z-retainer_z-wall-eps])
                cube([driver_tie_w,2,wall+2*eps]);
        rotate([0,0,fpc_side_angle])
            translate([pocket_r-fpc_radial_reach,-fpc_width/2,-eps])
                cube([2*fpc_radial_reach,fpc_width,pi_board_z-retainer_z+2*eps]);
    }
}

/* ======================= REAR CAP ========================== */
module rear_cap() {
    // Local Z=0 mating face; lip projects toward front (-Z).
    difference() {
        union() {
            clipped_round(cap_t);
            translate([0,0,-register_h]) intersection() {
                annulus(inner_r-fit_clear,inner_r-fit_clear-register_t,register_h+eps);
                translate([-R,bottom_y+wall+fit_clear,0]) cube([2*R,2*R,register_h+eps]);
            }
        }
        for(a=cap_screw_angles) {
            p=polar(cap_boss_r,a);
            yy=max(p[1],bottom_y+wall+cap_boss_d/2-0.6);
            // Lip relief around bosses prevents collisions on closing.
            zhole(p[0],yy,-register_h-eps,cap_boss_d+2*wall+2*fit_clear,register_h+2*eps);
            zhole(p[0],yy,-eps,cap_screw_clear,cap_t+2*eps);
            zhole(p[0],yy,cap_t-cap_head_depth,cap_head_d,cap_head_depth+eps);
        }
        // Rounded slots concentrated in upper cap, clear of perimeter bosses.
        for(x=[-28:vent_pitch_x:28],y=[0:vent_pitch_y:35])
            translate([x,y,-eps]) capsule(vent_w,vent_l,cap_t+2*eps);
        for(x=[-25,25]) translate([x,-43,-eps]) capsule(vent_w,8,cap_t+2*eps);
        translate([power_x-power_w/2,power_y-power_h/2,-register_h-eps])
            cube([power_w,power_h,cap_t+register_h+2*eps]);
        // Key notch permits a small cable sleeve; not a substitute for the tie.
        translate([power_x-strain_notch_w/2,power_y-power_h/2-strain_notch_h,-eps])
            cube([strain_notch_w,strain_notch_h+eps,cap_t+2*eps]);
        for(s=[-1,1]) translate([power_x+s*strain_tie_pitch/2-1.5,power_y-2,-eps])
            cube([3,4,cap_t+2*eps]);
    }
}

/* ===================== SPEAKER MOUNT ======================= */
module speaker_mount() {
    // Local XY is the horizontal baffle, Z goes toward speaker motor.
    // Perimeter seals onto duct rim with thin foam; central foam seals flange.
    difference() {
        translate([-duct_half,-duct_half,0]) cube([speaker_mount_size,speaker_mount_size,speaker_mount_t]);
        translate([0,0,-eps]) cylinder(d=speaker_cut_dia,h=speaker_mount_t+2*eps);
        for(x=[-speaker_mount_pitch/2,speaker_mount_pitch/2],
            y=[-speaker_mount_pitch/2,speaker_mount_pitch/2])
            zhole(x,y,-eps,cap_screw_clear,speaker_mount_t+2*eps);
        for(x=[-speaker_hole_pitch/2,speaker_hole_pitch/2],
            y=[-speaker_hole_pitch/2,speaker_hole_pitch/2])
            zhole(x,y,-eps,speaker_screw_pilot,speaker_mount_t+2*eps);
    }
}

/* =========================== FOOT ========================== */
module foot() {
    // Ellipsoidal dome, flat bed face at Z=0; stem grows from its crown.
    // Crown overlaps stem by 0.4 mm so it is a single connected solid.
    difference() {
        union() {
            intersection() {
                scale([foot_dia/2,foot_dia/2,foot_h]) sphere(r=1,$fn=64);
                translate([-foot_dia,-foot_dia,0]) cube([2*foot_dia,2*foot_dia,foot_h]);
            }
            translate([0,0,foot_h-0.8]) cylinder(d=foot_stem_d,h=foot_stem_h+0.3,$fn=48);
            translate([0,0,foot_h+foot_stem_h-0.5])
                cylinder(d1=foot_stem_d,d2=foot_stem_d-1,h=0.5,$fn=48);
        }
        if(FOOT_SCREWS) zhole(0,0,foot_h+foot_stem_h-8,foot_pilot_d,8+eps);
    }
}

/* ========================= ASSEMBLY ======================== */
module electronics() {
    color([0.04,0.07,0.1,0.7]) translate([0,0,screen_shelf_z+gasket_t])
        cylinder(d=screen_glass_dia,h=screen_stack);
    color("seagreen") translate([driver_x-driver_w/2,driver_y-driver_h/2,driver_z])
        cube([driver_w,driver_h,driver_t+driver_component_h]);
    color("green") translate([pi_x-pi_w/2,pi_y-pi_h/2,pi_board_z]) cube([pi_w,pi_h,pi_t]);
    color([0.6,0.6,0.6,0.5]) translate([pi_x+pi_w/2-18,pi_y-pi_h/2,pi_board_z+pi_t])
        cube([18,pi_h,pi_connector_h]);
    color("black") translate([0,speaker_baffle_y+speaker_mount_t+speaker_gasket_t,speaker_z])
        rotate([-90,0,0]) cylinder(d=speaker_dia,h=speaker_depth,$fn=64);
}
module native_assembly() {
    color([0.16,0.17,0.18]) body();
    color([0.2,0.21,0.22]) translate([0,0,body_depth]) rear_cap();
    color("dimgray") translate([0,0,retainer_z]) screen_retainer();
    color("dimgray") translate([0,speaker_baffle_y,speaker_z]) rotate([-90,0,0]) speaker_mount();
    for(p=foot_locations) {
        s=socket_pos(p);
        color([0.09,0.09,0.1]) translate(add(s,mul(foot_axis,-foot_h))) foot_axis_frame() foot();
    }
    if(SHOW_COMPONENTS) electronics();
}
module assembly() {
    // Transform Y-up construction coordinates to Z-up desk coordinates.
    translate([0,0,foot_h-bottom_y*cos(tilt_deg)+foot_rear_z*sin(tilt_deg)])
        rotate([90+tilt_deg,0,0]) difference() {
            native_assembly();
            if(SECTION) translate([0,-2*R,-2*R]) cube([3*R,4*R,4*R]);
        }
}

// Individual exports are a single printable part, never the reference electronics.
if(PART=="assembly") assembly();
else if(PART=="body") body(); // front down; low front plinth may need slicer support
else if(PART=="rear_cap") {
    if(PRINT_ORIENT) translate([0,0,cap_t]) rotate([180,0,0]) rear_cap();
    else rear_cap();
}
else if(PART=="foot") foot();
else if(PART=="speaker_mount") speaker_mount();
else if(PART=="screen_retainer") screen_retainer();
