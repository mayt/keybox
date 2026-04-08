// Host-slot retention and rear-connection reference for mini-box cartridges
// First-pass concept: front spring latch + rear blind-mate connector zone

$fn = 48;

// Slot reference
slot_w = 120;
slot_h = 120;
slot_d = 190;

// Cartridge reference
cartridge_w = 118.8;
cartridge_h = 118.8;
cartridge_d = 182;

// Retention features
latch_window_w = 24;
latch_window_h = 10;
latch_window_t = 2.0;
latch_window_z = 16;
latch_spring_w = 18;
latch_spring_h = 8;
latch_spring_t = 1.2;
latch_hook_w = 8;
latch_hook_h = 6;
latch_hook_t = 3;

// Rear connector zone
rear_zone_d = 18;
connector_block_w = 42;
connector_block_h = 18;
connector_block_d = 10;
pad_count = 8;
pad_w = 2.6;
pad_h = 10;
pad_gap = 1.8;

// Guide funnel
guide_funnel_w = 54;
guide_funnel_h = 28;
guide_funnel_d = 10;

module host_slot() {
    color([0.28, 0.28, 0.28])
        difference() {
            cube([slot_w, slot_d, slot_h]);
            translate([1, 0, 1])
                cube([slot_w - 2, slot_d - 0.01, slot_h - 2]);
        }
}

module host_front_latch_window() {
    color([0.85, 0.6, 0.15])
        translate([(slot_w - latch_window_w) / 2, -latch_window_t, latch_window_z])
            cube([latch_window_w, latch_window_t, latch_window_h]);
}

module host_rear_connector() {
    x = (slot_w - connector_block_w) / 2;
    z = (slot_h - connector_block_h) / 2;
    y = slot_d - connector_block_d;

    color([0.1, 0.1, 0.1])
        translate([x, y, z])
            cube([connector_block_w, connector_block_d, connector_block_h]);

    // Contact pads or pogo target area.
    total_pad_w = pad_count * pad_w + (pad_count - 1) * pad_gap;
    pad_x0 = (slot_w - total_pad_w) / 2;
    for (i = [0 : pad_count - 1])
        color([0.85, 0.75, 0.2])
            translate([pad_x0 + i * (pad_w + pad_gap), y - 0.1, z + 4])
                cube([pad_w, 0.8, pad_h]);
}

module host_funnel_guides() {
    x = (slot_w - guide_funnel_w) / 2;
    z = (slot_h - guide_funnel_h) / 2;
    y = slot_d - guide_funnel_d;

    color([0.6, 0.2, 0.2, 0.35])
        translate([x, y, z])
            cube([guide_funnel_w, guide_funnel_d, 2]);
    color([0.6, 0.2, 0.2, 0.35])
        translate([x, y, z + guide_funnel_h - 2])
            cube([guide_funnel_w, guide_funnel_d, 2]);
}

module cartridge_front_latch() {
    // Spring tab on cartridge front underside.
    color([0.2, 0.6, 0.85])
        translate([(cartridge_w - latch_spring_w) / 2, -latch_spring_t, 16])
            cube([latch_spring_w, latch_spring_t, latch_spring_h]);

    color([0.2, 0.6, 0.85])
        translate([(cartridge_w - latch_hook_w) / 2, -latch_spring_t - latch_hook_t, 17])
            cube([latch_hook_w, latch_hook_t, latch_hook_h]);
}

module cartridge_rear_connector_target() {
    x = (cartridge_w - connector_block_w) / 2;
    z = (cartridge_h - connector_block_h) / 2;
    y = cartridge_d - 0.8;

    total_pad_w = pad_count * pad_w + (pad_count - 1) * pad_gap;
    pad_x0 = (cartridge_w - total_pad_w) / 2;

    color([0.15, 0.15, 0.15])
        translate([x, y, z])
            cube([connector_block_w, 0.8, connector_block_h]);

    for (i = [0 : pad_count - 1])
        color([0.85, 0.75, 0.2])
            translate([pad_x0 + i * (pad_w + pad_gap), y - 0.01, z + 4])
                cube([pad_w, 0.6, pad_h]);
}

module cartridge_body_reference() {
    color([0.2, 0.2, 0.2, 0.25])
        cube([cartridge_w, cartridge_d, cartridge_h]);
}

module assembled_reference() {
    host_slot();
    host_front_latch_window();
    host_rear_connector();
    host_funnel_guides();

    translate([(slot_w - cartridge_w) / 2, 0, (slot_h - cartridge_h) / 2]) {
        cartridge_body_reference();
        cartridge_front_latch();
        cartridge_rear_connector_target();
    }
}

assembled_reference();
