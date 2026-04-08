// 3x3 compartment grid for integrated tabletop keybox prototype
// Fixed structural backbone for door cartridges and chassis-side lock brackets

$fn = 48;

// Grid definition
cols = 3;
rows = 3;
cell_open_w = 120;
cell_open_h = 120;
cell_pitch_x = 128;
cell_pitch_y = 128;
compartment_depth = 180;

// Structure
divider_t = 1.0;
frame_t = 2.0;
front_lip_t = 2.5;
side_rail_w = 12;
top_rail_h = 12;
bottom_rail_h = 12;
rear_tie_h = 12;
rear_tie_t = 2.0;

// Mount references
door_module_hole_d = 4.2;
door_module_hole_inset = 14;
lock_mount_slot_w = 5;
lock_mount_slot_h = 20;
lock_mount_slot_pitch = 44;

grid_w = cols * cell_open_w + (cols - 1) * (cell_pitch_x - cell_open_w);
grid_h = rows * cell_open_h + (rows - 1) * (cell_pitch_y - cell_open_h);
outer_w = grid_w + 2 * side_rail_w;
outer_h = grid_h + top_rail_h + bottom_rail_h;

module cell_front_opening(x, z) {
    translate([x, -0.01, z])
        cube([cell_open_w, front_lip_t + 0.02, cell_open_h]);
}

module door_mount_holes(x, z) {
    for (hx = [door_module_hole_inset, cell_open_w - door_module_hole_inset])
        for (hz = [door_module_hole_inset, cell_open_h - door_module_hole_inset])
            translate([x + hx, -0.01, z + hz])
                rotate([-90, 0, 0])
                    cylinder(h = front_lip_t + 0.02, d = door_module_hole_d);
}

module lock_mount_slots(x, z) {
    slot_x = x + cell_open_w - 8;
    for (sz = [z + cell_open_h / 2 - lock_mount_slot_pitch / 2, z + cell_open_h / 2 + lock_mount_slot_pitch / 2])
        translate([slot_x, front_lip_t + 0.01, sz - lock_mount_slot_h / 2])
            cube([lock_mount_slot_w, frame_t + 0.02, lock_mount_slot_h]);
}

module front_grid_plate() {
    difference() {
        cube([outer_w, front_lip_t, outer_h]);

        for (row = [0 : rows - 1])
            for (col = [0 : cols - 1]) {
                x = side_rail_w + col * cell_pitch_x;
                z = bottom_rail_h + row * cell_pitch_y;

                cell_front_opening(x, z);
                door_mount_holes(x, z);
                lock_mount_slots(x, z);
            }
    }
}

module horizontal_dividers() {
    for (row = [1 : rows - 1]) {
        z = bottom_rail_h + row * cell_pitch_y - (cell_pitch_y - cell_open_h) / 2 - divider_t / 2;
        translate([side_rail_w, front_lip_t, z])
            cube([grid_w, compartment_depth, divider_t]);
    }
}

module vertical_dividers() {
    for (col = [1 : cols - 1]) {
        x = side_rail_w + col * cell_pitch_x - (cell_pitch_x - cell_open_w) / 2 - divider_t / 2;
        translate([x, front_lip_t, bottom_rail_h])
            cube([divider_t, compartment_depth, grid_h]);
    }
}

module outer_side_rails() {
    translate([0, front_lip_t, 0])
        cube([side_rail_w, compartment_depth, outer_h]);

    translate([outer_w - side_rail_w, front_lip_t, 0])
        cube([side_rail_w, compartment_depth, outer_h]);

    translate([side_rail_w, front_lip_t, 0])
        cube([grid_w, compartment_depth, bottom_rail_h]);

    translate([side_rail_w, front_lip_t, outer_h - top_rail_h])
        cube([grid_w, compartment_depth, top_rail_h]);
}

module rear_tie_rails() {
    for (row = [0 : rows]) {
        z = bottom_rail_h + row * cell_pitch_y - rear_tie_h / 2;
        translate([side_rail_w, front_lip_t + compartment_depth - rear_tie_t, z])
            cube([grid_w, rear_tie_t, rear_tie_h]);
    }
}

module lock_bracket_reference(x, z) {
    // Reference zone for the chassis-side lock mount on each cell.
    color([0.85, 0.2, 0.2])
        translate([x + cell_open_w - 8, front_lip_t + 8, z + cell_open_h / 2 - 40])
            cube([6, 28, 80]);
}

module compartment_volume_reference(x, z) {
    color([0.2, 0.5, 0.85, 0.12])
        translate([x + 10, front_lip_t + 6, z + 10])
            cube([100, 150, 100]);
}

module full_grid(show_refs = true) {
    color([0.22, 0.22, 0.22])
        front_grid_plate();

    color([0.28, 0.28, 0.28]) {
        outer_side_rails();
        horizontal_dividers();
        vertical_dividers();
        rear_tie_rails();
    }

    if (show_refs)
        for (row = [0 : rows - 1])
            for (col = [0 : cols - 1]) {
                x = side_rail_w + col * cell_pitch_x;
                z = bottom_rail_h + row * cell_pitch_y;
                lock_bracket_reference(x, z);
                compartment_volume_reference(x, z);
            }
}

full_grid(show_refs = true);
