// Full tabletop prototype assembly
// Host enclosure with 9 insertable mini-box cartridges

use <tabletop_outer_enclosure.scad>
use <mini_box_cartridge.scad>
use <cartridge_retention_connector.scad>

$fn = 48;

// Match current enclosure model
outer_w = 460;
outer_h = 580;
outer_d = 205;
wall = 2.0;
front_panel = 2.5;
base_foot_h = 8;

// Match current front layout
door_cols = 3;
door_rows = 3;
door_w = 120;
door_h = 120;
door_gap_x = 8;
door_gap_y = 8;
grid_w = door_cols * door_w + (door_cols - 1) * door_gap_x;
grid_h = door_rows * door_h + (door_rows - 1) * door_gap_y;
grid_x = (outer_w - grid_w) / 2;
grid_y = 24;

cell_pitch_x = 128;
cell_pitch_y = 128;
mini_box_w = 118.8;
mini_box_h = 118.8;
mini_box_d = 182;
slot_rail_t = 2.0;
slot_rail_h = 8;
slot_rail_len = 120;
slot_rail_inset = 24;
rear_bus_zone_d = 28;
connector_block_w = 42;
connector_block_h = 18;
connector_block_d = 10;
backplate_t = 3;
front_shroud_t = 8;
front_shroud_overlap = 6;
drawer_face_w = 112;
drawer_face_h = 112;

show_enclosure = true;
show_host_slots = true;
show_modules = true;
show_screen = true;
show_open_example = true;
show_connector_refs = false;

module placed_enclosure() {
    if (show_enclosure) {
        color([0.2, 0.2, 0.2, 0.28])
            translate([0, 0, base_foot_h])
                enclosure_shell();

        color([0.15, 0.15, 0.15])
            feet();
    }

    if (show_screen)
        translate([0, 0, base_foot_h])
            screen_bezel_reference();
}

module host_slot_guides() {
    for (row = [0 : door_rows - 1])
        for (col = [0 : door_cols - 1]) {
            x = grid_x + col * cell_pitch_x;
            z = grid_y + row * cell_pitch_y;

            // Left and right support rails for each cartridge.
            color([0.35, 0.35, 0.35]) {
                translate([x + 2, front_panel + slot_rail_inset, z + 10 + base_foot_h])
                    cube([slot_rail_t, slot_rail_len, slot_rail_h]);
                translate([x + door_w - 2 - slot_rail_t, front_panel + slot_rail_inset, z + 10 + base_foot_h])
                    cube([slot_rail_t, slot_rail_len, slot_rail_h]);

                translate([x + 2, front_panel + slot_rail_inset, z + door_h - 10 - slot_rail_h + base_foot_h])
                    cube([slot_rail_t, slot_rail_len, slot_rail_h]);
                translate([x + door_w - 2 - slot_rail_t, front_panel + slot_rail_inset, z + door_h - 10 - slot_rail_h + base_foot_h])
                    cube([slot_rail_t, slot_rail_len, slot_rail_h]);
            }

            // Rear stop / connector zone reference.
            color([0.75, 0.2, 0.2, 0.45])
                translate([x + 12, outer_d - rear_bus_zone_d, z + 20 + base_foot_h])
                    cube([door_w - 24, rear_bus_zone_d - wall, door_h - 40]);

            if (show_connector_refs)
                color([0.85, 0.75, 0.2])
                    translate([x + (door_w - connector_block_w) / 2, outer_d - connector_block_d - 4, z + (door_h - connector_block_h) / 2 + base_foot_h])
                        cube([connector_block_w, connector_block_d, connector_block_h]);
        }
}

module rear_backplate() {
    color([0.58, 0.36, 0.22, 0.55])
        translate([grid_x - 4, outer_d - backplate_t - 6, grid_y - 4 + base_foot_h])
            cube([grid_w + 8, backplate_t, grid_h + 8]);
}

module front_shroud() {
    difference() {
        color([0.88, 0.90, 0.93, 0.72])
            translate([grid_x - front_shroud_overlap, 0, grid_y - front_shroud_overlap + base_foot_h])
                cube([grid_w + 2 * front_shroud_overlap, front_shroud_t, grid_h + 2 * front_shroud_overlap]);

        for (row = [0 : door_rows - 1])
            for (col = [0 : door_cols - 1]) {
                x = grid_x + col * cell_pitch_x + (door_w - drawer_face_w) / 2;
                z = grid_y + row * cell_pitch_y + (door_h - drawer_face_h) / 2 + base_foot_h;
                translate([x, -0.01, z])
                    cube([drawer_face_w, front_shroud_t + 0.02, drawer_face_h]);
            }
    }
}

module placed_modules() {
    for (row = [0 : door_rows - 1])
        for (col = [0 : door_cols - 1]) {
            x = grid_x + col * cell_pitch_x + (door_w - mini_box_w) / 2;
            z = grid_y + row * cell_pitch_y + (door_h - mini_box_h) / 2;

            is_open_example = show_open_example && row == 1 && col == 0;

            translate([x, 0, z + base_foot_h])
                mini_box(closed = !is_open_example, show_volume = true);
        }
}

module assembly() {
    placed_enclosure();

    if (show_host_slots)
        host_slot_guides();

    rear_backplate();
    front_shroud();

    if (show_modules)
        placed_modules();
}

assembly();
