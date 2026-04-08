# CAD Notes

## Files

- `tabletop_outer_enclosure.scad`: first-pass parametric OpenSCAD model for the integrated tabletop prototype outer enclosure
- `small_door.scad`: first-pass parametric removable small-door cartridge concept
- `small_door_module.md`: notes for the replaceable small-door module approach
- `lock_mount_small.scad`: first-pass chassis-side lock bracket and strike concept for one small compartment
- `lock_mount_small.md`: notes for the generic lock-mount direction
- `compartment_grid.scad`: first-pass fixed 3 x 3 compartment backbone structure
- `compartment_grid.md`: notes for the internal grid and mounting interfaces
- `mini_box_cartridge.scad`: self-contained insertable mini-box concept with door and internal mechanism
- `mini_box_cartridge.md`: notes for the mini-box cartridge architecture
- `full_tabletop_assembly.scad`: first-pass combined prototype assembly model
- `full_tabletop_assembly.md`: notes for the combined assembly and remaining gaps

## Current scope

This first file models:

- overall tabletop enclosure envelope
- front screen opening
- 3 x 3 door opening grid
- rear service opening
- simple base feet
- rear PoE++ / Ethernet entry placeholder

This file does **not** yet model:

- hinges
- doors
- internal divider walls
- lock hardware
- screen mounting brackets
- internal controller mounts
- sensor mounts

The door module file currently models:

- service cartridge frame
- front mounting flange
- removable door leaf
- hinge reference geometry
- latch tab reference
- magnet pocket reference

The lock mount file currently models:

- chassis-side lock bracket
- generic lock body envelope
- strike receiver reference
- latch-secure sensor-tab reference

The compartment grid file currently models:

- fixed 3 x 3 front grid structure
- divider system and side rails
- rear tie rails
- door cartridge mounting hole references
- chassis-side lock mount reference zones

The full assembly file currently models:

- enclosure shell
- feet
- screen bezel reference
- host slot-guide references
- 9 mini-box cartridges
- one example open box

## Main parameters

Open `tabletop_outer_enclosure.scad` and adjust:

- `outer_w`, `outer_h`, `outer_d`
- `screen_cutout_w`, `screen_cutout_h`
- `door_w`, `door_h`
- `door_gap_x`, `door_gap_y`
- `wall`, `front_panel`

## Next logical CAD files

1. `sensor_mount_small.scad`
2. `screen_mount.scad`
3. `rear_service_panel.scad`
4. `wiring_route_reference.scad`
