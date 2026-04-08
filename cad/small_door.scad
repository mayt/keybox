// Replaceable small door module for integrated tabletop keybox
// Concept: front-load service cartridge with door, hinge, and latch target

$fn = 48;

// Nominal opening from prototype PRD
opening_w = 120;
opening_h = 120;

// Cartridge envelope inside opening
cartridge_clearance = 0.6;
cartridge_w = opening_w - 2 * cartridge_clearance;
cartridge_h = opening_h - 2 * cartridge_clearance;
cartridge_depth = 18;

// Mounting flange visible from front
flange_overlap = 7;
flange_t = 2.0;

// Subframe walls
frame_wall = 2.0;

// Door leaf
door_gap = 1.7;
door_t = 1.2;
door_return = 8;
door_corner_r = 2;

// Hinge
hinge_barrel_od = 8;
hinge_pin_d = 3;
hinge_leaf_gap = 0.5;
hinge_offset = 18;

// Latch / sensor references
latch_tab_w = 14;
latch_tab_h = 28;
latch_tab_t = 3;
magnet_pocket_d = 8;
magnet_pocket_t = 3;

// Service fastening
mount_hole_d = 4.2;
mount_head_d = 8;
mount_edge_inset = 14;

door_leaf_w = cartridge_w - 2 * frame_wall - 2 * door_gap;
door_leaf_h = cartridge_h - 2 * frame_wall - 2 * door_gap;

module rounded_panel(w, h, t, r) {
    linear_extrude(height = t)
        offset(r = r)
            offset(delta = -r)
                square([w, h]);
}

module countersunk_hole(depth) {
    cylinder(h = depth + 0.02, d = mount_hole_d);
    translate([0, 0, depth - 2.2])
        cylinder(h = 2.25, d1 = mount_head_d, d2 = mount_hole_d);
}

module cartridge_frame() {
    difference() {
        union() {
            // Front flange
            translate([-flange_overlap, -flange_overlap, 0])
                cube([cartridge_w + 2 * flange_overlap, cartridge_h + 2 * flange_overlap, flange_t]);

            // Main service cartridge body
            translate([0, 0, flange_t])
                cube([cartridge_w, cartridge_h, cartridge_depth]);

            // Hinge support bosses on left side
            for (y = [hinge_offset, cartridge_h - hinge_offset - hinge_barrel_od])
                translate([-hinge_barrel_od * 0.5, y, flange_t + 1])
                    rotate([0, 90, 0])
                        cylinder(h = frame_wall + hinge_barrel_od * 0.5, d = hinge_barrel_od);
        }

        // Hollow center of cartridge
        translate([frame_wall, frame_wall, flange_t - 0.01])
            cube([cartridge_w - 2 * frame_wall, cartridge_h - 2 * frame_wall, cartridge_depth + 0.02]);

        // Opening in front flange
        translate([frame_wall - 0.01, frame_wall - 0.01, -0.01])
            cube([cartridge_w - 2 * frame_wall + 0.02, cartridge_h - 2 * frame_wall + 0.02, flange_t + 0.02]);

        // Service mounting holes in flange.
        for (x = [mount_edge_inset, cartridge_w - mount_edge_inset])
            for (y = [mount_edge_inset, cartridge_h - mount_edge_inset])
                translate([x, y, 0])
                    countersunk_hole(flange_t + 0.01);

        // Through holes for hinge pin axis.
        for (y = [hinge_offset + hinge_barrel_od / 2, cartridge_h - hinge_offset - hinge_barrel_od / 2])
            translate([-hinge_barrel_od, y, flange_t + 1 + hinge_barrel_od / 2])
                rotate([0, 90, 0])
                    cylinder(h = hinge_barrel_od * 1.6, d = hinge_pin_d);
    }
}

module door_leaf() {
    union() {
        // Front panel
        color([0.18, 0.35, 0.8])
            rounded_panel(door_leaf_w, door_leaf_h, door_t, door_corner_r);

        // Return flanges for stiffness and alignment
        translate([0, 0, door_t])
            cube([door_leaf_w, frame_wall, door_return]);
        translate([0, door_leaf_h - frame_wall, door_t])
            cube([door_leaf_w, frame_wall, door_return]);
        translate([door_leaf_w - frame_wall, 0, door_t])
            cube([frame_wall, door_leaf_h, door_return]);

        // Hinge knuckles on left side
        for (y = [hinge_offset, door_leaf_h - hinge_offset - hinge_barrel_od])
            translate([-hinge_barrel_od * 0.5, y, door_t + 1])
                rotate([0, 90, 0])
                    cylinder(h = door_t + hinge_leaf_gap + hinge_barrel_od * 0.5, d = hinge_barrel_od - 0.4);

        // Latch tab on right side
        translate([door_leaf_w - 0.01, (door_leaf_h - latch_tab_h) / 2, door_t + 6])
            cube([latch_tab_t, latch_tab_h, latch_tab_w]);

        // Magnet pocket for closed-position sensing
        translate([door_leaf_w - 18, door_leaf_h / 2, door_t + 4])
            rotate([90, 0, 0])
                cylinder(h = magnet_pocket_t, d = magnet_pocket_d);
    }
}

module strike_reference() {
    // Reference block for latch receiver / lock interface location.
    color([0.8, 0.2, 0.2])
        translate([cartridge_w - frame_wall - 4, cartridge_h / 2 - 16, flange_t + 22])
            cube([4, 32, 18]);
}

module module_assembly(closed = true, show_frame = true, show_strike = true) {
    if (show_frame)
        color([0.22, 0.22, 0.22])
            cartridge_frame();

    if (show_strike)
        strike_reference();

    leaf_x = frame_wall + door_gap;
    leaf_y = frame_wall + door_gap;
    leaf_z = flange_t + 0.2;

    if (closed) {
        translate([leaf_x, leaf_y, leaf_z])
            door_leaf();
    } else {
        translate([leaf_x, leaf_y, leaf_z])
            translate([0, 0, 0])
                rotate([0, -70, 0])
                    door_leaf();
    }
}

module exploded_view() {
    color([0.22, 0.22, 0.22])
        cartridge_frame();

    color([0.18, 0.35, 0.8])
        translate([10, 0, 26])
            rotate([0, -25, 0])
                door_leaf();

    color([0.8, 0.2, 0.2])
        translate([cartridge_w + 14, cartridge_h / 2 - 16, flange_t + 22])
            cube([4, 32, 18]);
}

// Default view: closed installed module.
module_assembly(closed = true);
