// Self-contained mini-box cartridge for the tabletop keybox host enclosure
// Concept: insertable module similar to a drive bay sled, with door and mechanism built in

$fn = 48;

// Front opening target
opening_w = 120;
opening_h = 120;

// Cartridge outer envelope that slides into host slot
cartridge_w = 118.8;
cartridge_h = 118.8;
cartridge_d = 182;
shell_t = 1.0;

// Front flange
flange_overlap = 7;
flange_t = 2.0;

// Internal usable target
usable_w = 100;
usable_h = 100;
usable_d = 150;

// Door
door_gap = 1.7;
door_t = 1.2;
door_return = 8;
door_corner_r = 2;
hinge_barrel_od = 8;
hinge_pin_d = 3;
hinge_offset = 18;

// Internal mechanism envelope
lock_body_w = 54;
lock_body_h = 28;
lock_body_d = 22;
lock_bracket_t = 2.5;
strike_block_w = 18;
strike_block_h = 36;
strike_block_d = 14;

// Service latching / slot features
side_rail_h = 8;
side_rail_t = 2.5;
side_rail_inset = 16;
side_rail_len = 120;
rear_stop_t = 3;
release_tab_w = 18;
release_tab_h = 10;
release_tab_t = 1.5;
backplate_t = 3;
drawer_face_w = 112;
drawer_face_h = 112;
drawer_face_t = 6;
drawer_pull_w = 18;
drawer_pull_h = 18;
drawer_pull_d = 10;

door_leaf_w = cartridge_w - 2 * shell_t - 2 * door_gap;
door_leaf_h = cartridge_h - 2 * shell_t - 2 * door_gap;

module rounded_panel(w, h, t, r) {
    linear_extrude(height = t)
        offset(r = r)
            offset(delta = -r)
                square([w, h]);
}

module cartridge_shell() {
    difference() {
        union() {
            // Front flange
            translate([-flange_overlap, 0, -flange_overlap])
                cube([cartridge_w + 2 * flange_overlap, flange_t, cartridge_h + 2 * flange_overlap]);

            // Main shell
            translate([0, 0, 0])
                cube([cartridge_w, cartridge_d, cartridge_h]);

            // Side slide rails for host slot guidance
            translate([0, side_rail_inset, flange_t + 10])
                cube([side_rail_t, side_rail_len, side_rail_h]);
            translate([cartridge_w - side_rail_t, side_rail_inset, flange_t + 10])
                cube([side_rail_t, side_rail_len, side_rail_h]);
            translate([0, side_rail_inset, flange_t + cartridge_h - 10 - side_rail_h])
                cube([side_rail_t, side_rail_len, side_rail_h]);
            translate([cartridge_w - side_rail_t, side_rail_inset, flange_t + cartridge_h - 10 - side_rail_h])
                cube([side_rail_t, side_rail_len, side_rail_h]);

            // Rear stop feature
            translate([0, cartridge_d - rear_stop_t + flange_t, 0])
                cube([cartridge_w, rear_stop_t, cartridge_h + flange_t]);

            // Front release tab reference
            translate([(cartridge_w - release_tab_w) / 2, -release_tab_t, flange_t + 8])
                cube([release_tab_w, release_tab_t, release_tab_h]);
        }

        // Main internal cavity
        translate([shell_t, shell_t, shell_t])
            cube([cartridge_w - 2 * shell_t, cartridge_d - 2 * shell_t, cartridge_h - 2 * shell_t]);

        // Front opening
        translate([shell_t, -0.01, shell_t])
            cube([cartridge_w - 2 * shell_t, flange_t + 0.02, cartridge_h - 2 * shell_t]);
    }
}

module door_leaf() {
    color([0.15, 0.35, 0.8])
        cube([drawer_face_w, drawer_face_t, drawer_face_h]);

    // Return flanges
    translate([0, drawer_face_t, 0])
        cube([drawer_face_w, shell_t, door_return]);
    translate([0, drawer_face_t, drawer_face_h - door_return])
        cube([drawer_face_w, shell_t, door_return]);
    translate([drawer_face_w - shell_t, drawer_face_t, 0])
        cube([shell_t, shell_t, drawer_face_h]);

    // Drawer pull
    color([0.78, 0.62, 0.30])
        translate([drawer_face_w / 2 - drawer_pull_w / 2, -drawer_pull_d + 1.0, drawer_face_h / 2 - drawer_pull_h / 2])
            cube([drawer_pull_w, drawer_pull_d, drawer_pull_h]);

    // Hinge knuckles
    for (z = [hinge_offset, drawer_face_h - hinge_offset - hinge_barrel_od])
        translate([-hinge_barrel_od * 0.5, drawer_face_t + 1, z])
            rotate([90, 0, 0])
                cylinder(h = door_t + hinge_barrel_od * 0.5, d = hinge_barrel_od - 0.4);
}

module internal_lock_pack() {
    // Lock bracket fixed to cartridge side wall.
    color([0.25, 0.25, 0.25])
        translate([cartridge_w - lock_bracket_t - 8, flange_t + 18, flange_t + (cartridge_h - 78) / 2])
            cube([lock_bracket_t, 36, 78]);

    // Strike / receiver inside cartridge.
    color([0.75, 0.2, 0.2])
        translate([cartridge_w - strike_block_d - 2, flange_t + 42, flange_t + (cartridge_h - strike_block_h) / 2])
            cube([strike_block_d, strike_block_w, strike_block_h]);
}

module compartment_volume_reference() {
    color([0.2, 0.5, 0.85, 0.12])
        translate([9, flange_t + 18, flange_t + 9])
            cube([usable_w, usable_d, usable_h]);
}

module backplate_register() {
    color([0.55, 0.32, 0.18, 0.65])
        translate([4, cartridge_d - backplate_t, 4])
            cube([cartridge_w - 8, backplate_t, cartridge_h - 8]);
}

module mini_box(closed = true, show_volume = true) {
    color([0.22, 0.22, 0.22])
        cartridge_shell();

    internal_lock_pack();
    backplate_register();

    if (show_volume)
        compartment_volume_reference();

    hinge_x = (cartridge_w - drawer_face_w) / 2;
    hinge_y = 0.5;
    hinge_z = (cartridge_h - drawer_face_h) / 2;

    if (closed) {
        translate([hinge_x, hinge_y, hinge_z])
                door_leaf();
    } else {
        translate([hinge_x, hinge_y, hinge_z])
            translate([0, 0, 0])
                rotate([0, 0, -70])
                    door_leaf();
    }
}

mini_box(closed = true, show_volume = true);
