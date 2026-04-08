// Generic small-compartment lock mount concept
// Designed to pair with the removable small door cartridge

$fn = 48;

// Reference opening and module assumptions
opening_w = 120;
opening_h = 120;
clear_depth = 150;

// Lock envelope assumptions
lock_body_w = 54;
lock_body_h = 28;
lock_body_d = 22;

// Bracket plate
plate_t = 2.5;
plate_w = 84;
plate_h = 78;
return_leg_d = 18;

// Mounting pattern for chassis/grid side
chassis_hole_d = 4.2;
chassis_hole_x = 14;
chassis_hole_y = 14;

// Mounting pattern for generic lock body
lock_hole_d = 3.4;
lock_hole_pitch_x = 40;
lock_hole_pitch_y = 16;

// Strike receiver concept
strike_block_w = 18;
strike_block_h = 36;
strike_block_d = 14;
strike_slot_w = 5;
strike_slot_h = 20;
strike_slot_d = 10;

// Sensor switch reference
sensor_tab_w = 12;
sensor_tab_h = 20;
sensor_tab_t = 2;

module plate_with_holes(w, h, t) {
    difference() {
        cube([w, t, h]);

        // Chassis mount holes in main face
        for (x = [chassis_hole_x, w - chassis_hole_x])
            for (z = [chassis_hole_y, h - chassis_hole_y])
                translate([x, -0.01, z])
                    rotate([-90, 0, 0])
                        cylinder(h = t + 0.02, d = chassis_hole_d);

        // Generic lock mount holes centered on the plate
        lock_origin_x = (w - lock_hole_pitch_x) / 2;
        lock_origin_z = (h - lock_hole_pitch_y) / 2;

        for (x = [lock_origin_x, lock_origin_x + lock_hole_pitch_x])
            for (z = [lock_origin_z, lock_origin_z + lock_hole_pitch_y])
                translate([x, -0.01, z])
                    rotate([-90, 0, 0])
                        cylinder(h = t + 0.02, d = lock_hole_d);
    }
}

module lock_mount_bracket() {
    union() {
        // Vertical mounting face to bolt into the compartment sidewall or front-grid support.
        color([0.25, 0.25, 0.25])
            plate_with_holes(plate_w, plate_t, plate_h);

        // Return leg to carry the lock body.
        color([0.25, 0.25, 0.25])
            translate([0, plate_t, 0])
                cube([plate_w, return_leg_d, plate_t]);

        // Lock support shelf.
        color([0.25, 0.25, 0.25])
            translate([(plate_w - lock_body_w - 12) / 2, plate_t, (plate_h - lock_body_h) / 2])
                cube([lock_body_w + 12, lock_body_d + 6, plate_t]);

        // Sensor tab for latch-secure switch placement.
        color([0.8, 0.6, 0.1])
            translate([plate_w - sensor_tab_w - 8, plate_t + return_leg_d - 2, (plate_h - sensor_tab_h) / 2])
                cube([sensor_tab_w, sensor_tab_t, sensor_tab_h]);
    }
}

module generic_lock_body() {
    color([0.1, 0.1, 0.1])
        translate([(plate_w - lock_body_w) / 2, plate_t + 4, (plate_h - lock_body_h) / 2])
            cube([lock_body_w, lock_body_d, lock_body_h]);

    // Plunger or latch bolt reference.
    color([0.8, 0.8, 0.8])
        translate([plate_w - 14, plate_t + 4 + lock_body_d, plate_h / 2 - 4])
            cube([12, 8, 8]);
}

module strike_receiver() {
    difference() {
        color([0.7, 0.2, 0.2])
            cube([strike_block_w, strike_block_d, strike_block_h]);

        translate([(strike_block_w - strike_slot_w) / 2, -0.01, (strike_block_h - strike_slot_h) / 2])
            cube([strike_slot_w, strike_slot_d + 0.02, strike_slot_h]);
    }
}

module installed_concept() {
    // Bracket and lock attached to the fixed chassis side.
    lock_mount_bracket();
    generic_lock_body();

    // Strike receiver where the door module latch tab would enter.
    translate([plate_w + 10, plate_t + lock_body_d + 6, plate_h / 2 - strike_block_h / 2])
        strike_receiver();
}

module exploded_concept() {
    lock_mount_bracket();

    translate([8, 14, 0])
        generic_lock_body();

    translate([plate_w + 28, plate_t + lock_body_d + 6, plate_h / 2 - strike_block_h / 2])
        strike_receiver();
}

installed_concept();
