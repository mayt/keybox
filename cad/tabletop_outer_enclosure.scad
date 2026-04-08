// Integrated smart keybox tabletop prototype
// First-pass parametric outer enclosure based on prototype_tabletop_device_prd.md

$fn = 48;

// Overall enclosure targets
outer_w = 460;
outer_h = 580;
outer_d = 205;

// Construction
wall = 2.0;
front_panel = 2.5;
rear_lip = 12;
base_foot_h = 8;
base_foot_d = 16;

// Front layout
side_margin = 42;
top_margin = 24;
bottom_margin = 24;
screen_zone_h = 130;
screen_to_grid_gap = 12;

// Screen cutout
screen_cutout_w = 190;
screen_cutout_h = 118;

// Door grid
door_cols = 3;
door_rows = 3;
door_w = 120;
door_h = 120;
door_gap_x = 8;
door_gap_y = 8;

// Optional opening relief
door_corner_r = 2;

grid_w = door_cols * door_w + (door_cols - 1) * door_gap_x;
grid_h = door_rows * door_h + (door_rows - 1) * door_gap_y;

screen_x = (outer_w - screen_cutout_w) / 2;
screen_y = outer_h - top_margin - screen_cutout_h;

grid_x = (outer_w - grid_w) / 2;
grid_y = bottom_margin;

inner_w = outer_w - 2 * wall;
inner_h = outer_h - 2 * wall;
inner_d = outer_d - front_panel;

module rounded_rect_cutout(w, h, r, depth) {
    linear_extrude(height = depth)
        offset(r = r)
            offset(delta = -r)
                square([w, h]);
}

module enclosure_shell() {
    difference() {
        cube([outer_w, outer_d, outer_h]);

        // Main interior cavity, open from rear.
        translate([wall, front_panel, wall])
            cube([inner_w, inner_d, inner_h]);

        // Rear service opening lip.
        translate([rear_lip, outer_d - wall - 0.01, rear_lip])
            rotate([90, 0, 0])
                cube([outer_w - 2 * rear_lip, outer_h - 2 * rear_lip, wall + 0.02]);

        // Screen opening through front panel.
        translate([screen_x, -0.01, screen_y])
            rotate([-90, 0, 0])
                cube([screen_cutout_w, screen_cutout_h, front_panel + 0.02]);

        // Door openings through front panel.
        for (row = [0 : door_rows - 1])
            for (col = [0 : door_cols - 1]) {
                x = grid_x + col * (door_w + door_gap_x);
                z = grid_y + row * (door_h + door_gap_y);

                translate([x, -0.01, z])
                    rotate([-90, 0, 0])
                        rounded_rect_cutout(door_w, door_h, door_corner_r, front_panel + 0.02);
            }

        // PoE++ / Ethernet rear entry placeholder.
        translate([(outer_w - 26) / 2, outer_d - wall - 0.01, rear_lip + 24])
            rotate([90, 0, 0])
                cube([26, 22, wall + 0.02]);
    }
}

module feet() {
    foot_w = 28;
    inset_x = 52;

    translate([inset_x, outer_d - base_foot_d, 0])
        cube([foot_w, base_foot_d, base_foot_h]);
    translate([outer_w - inset_x - foot_w, outer_d - base_foot_d, 0])
        cube([foot_w, base_foot_d, base_foot_h]);
}

module screen_bezel_reference() {
    color([0.08, 0.08, 0.08])
        translate([screen_x - 8, 0.5, screen_y - 8])
            cube([screen_cutout_w + 16, 1.5, screen_cutout_h + 16]);
}

module front_layout_reference() {
    color([0.2, 0.2, 0.2])
        translate([0, 0, 0])
            enclosure_shell();

    color([0.03, 0.03, 0.03])
        screen_bezel_reference();

    color([0.15, 0.35, 0.85, 0.35])
        for (row = [0 : door_rows - 1])
            for (col = [0 : door_cols - 1]) {
                x = grid_x + col * (door_w + door_gap_x);
                z = grid_y + row * (door_h + door_gap_y);

                translate([x, 0.75, z])
                    cube([door_w, 1.5, door_h]);
            }
}

translate([0, 0, base_foot_h])
    front_layout_reference();
feet();
