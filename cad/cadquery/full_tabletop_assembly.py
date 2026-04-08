import cadquery as cq

from params import P
from mini_box_cartridge import build_mini_box
from tablet_piece import build_tablet_piece


def build_enclosure_shell() -> cq.Workplane:
    shell = cq.Workplane("XY").box(
        P.outer_w, P.outer_d, P.outer_h, centered=(False, False, False)
    )
    cavity = (
        cq.Workplane("XY")
        .transformed(offset=(P.wall, P.front_panel, P.wall))
        .box(
            P.outer_w - 2 * P.wall,
            P.outer_d - P.front_panel,
            P.outer_h - 2 * P.wall,
            centered=(False, False, False),
        )
    )
    shell = shell.cut(cavity)

    screen_x = (P.outer_w - P.screen_cutout_w) / 2
    screen_y = P.outer_h - P.top_margin - P.screen_cutout_h
    screen_cut = (
        cq.Workplane("XY")
        .transformed(offset=(screen_x, 0, screen_y))
        .box(
            P.screen_cutout_w,
            P.front_panel + 0.1,
            P.screen_cutout_h,
            centered=(False, False, False),
        )
    )
    shell = shell.cut(screen_cut)

    for row in range(P.rows):
        for col in range(P.cols):
            x = P.grid_x + col * P.cell_pitch_x
            z = P.grid_y + row * P.cell_pitch_y
            opening = (
                cq.Workplane("XY")
                .transformed(offset=(x, 0, z))
                .box(
                    P.cell_open_w,
                    P.front_panel + 0.1,
                    P.cell_open_h,
                    centered=(False, False, False),
                )
            )
            shell = shell.cut(opening)

    return shell


def build_slot_guides() -> cq.Workplane:
    guides = cq.Workplane("XY")
    rail_len = 132.0
    rail_t = 2.0
    rail_h = 8.0
    rail_inset = 24.0
    connector_d = 10.0

    for row in range(P.rows):
        for col in range(P.cols):
            x, _, z = P.cartridge_origin(col, row)
            z -= P.base_foot_h

            for rx in [x + 2, x + P.cell_open_w - 2 - rail_t]:
                for rz in [z + 10, z + P.cell_open_h - 10 - rail_h]:
                    rail = (
                        cq.Workplane("XY")
                        .transformed(
                            offset=(rx, P.front_panel + rail_inset, rz + P.base_foot_h)
                        )
                        .box(rail_t, rail_len, rail_h, centered=(False, False, False))
                    )
                    guides = guides.union(rail)

            connector = (
                cq.Workplane("XY")
                .transformed(
                    offset=(
                        x + (P.cell_open_w - P.connector_block_w) / 2,
                        P.outer_d - connector_d - 4,
                        z + (P.cell_open_h - P.connector_block_h) / 2 + P.base_foot_h,
                    )
                )
                .box(
                    P.connector_block_w,
                    connector_d,
                    P.connector_block_h,
                    centered=(False, False, False),
                )
            )
            guides = guides.union(connector)

    return guides


def build_rear_backplate() -> cq.Workplane:
    return (
        cq.Workplane("XY")
        .transformed(
            offset=(
                P.grid_x - 4,
                P.outer_d - P.backplate_t - 6,
                P.grid_y + P.base_foot_h - 4,
            )
        )
        .box(
            P.grid_w + 8,
            P.backplate_t,
            P.grid_h + 8,
            centered=(False, False, False),
        )
    )


def build_front_shroud() -> cq.Workplane:
    shroud = cq.Workplane("XY")
    outer_x = P.grid_x - P.front_shroud_overlap
    outer_z = P.grid_y - P.front_shroud_overlap + P.base_foot_h
    outer_w = P.grid_w + 2 * P.front_shroud_overlap
    outer_h = P.grid_h + 2 * P.front_shroud_overlap

    face = (
        cq.Workplane("XY")
        .transformed(offset=(outer_x, 0, outer_z))
        .box(outer_w, P.front_shroud_t, outer_h, centered=(False, False, False))
    )
    shroud = shroud.union(face)

    for row in range(P.rows):
        for col in range(P.cols):
            x, _, z = P.drawer_face_origin(col, row)
            opening = (
                cq.Workplane("XY")
                .transformed(offset=(x, -0.1, z))
                .box(
                    P.drawer_face_w,
                    P.front_shroud_t + 0.2,
                    P.drawer_face_h,
                    centered=(False, False, False),
                )
            )
            shroud = shroud.cut(opening)

    return shroud


def build_full_assembly() -> cq.Assembly:
    asm = cq.Assembly(name="tabletop_host")
    asm.add(
        build_enclosure_shell().translate((0, 0, P.base_foot_h)),
        name="enclosure",
        color=cq.Color(0.76, 0.82, 0.88, 0.28),
    )
    asm.add(
        build_slot_guides(), name="slot_guides", color=cq.Color(0.42, 0.46, 0.50, 0.55)
    )
    asm.add(
        build_rear_backplate(),
        name="rear_backplate",
        color=cq.Color(0.58, 0.36, 0.22, 0.55),
    )
    asm.add(
        build_front_shroud(),
        name="front_shroud",
        color=cq.Color(0.88, 0.90, 0.93, 0.72),
    )
    asm.add(build_tablet_piece(), name="tablet_piece")

    for row in range(P.rows):
        for col in range(P.cols):
            x, _, z = P.cartridge_origin(col, row)
            mini_box = build_mini_box()
            asm.add(
                mini_box, name=f"mb_{row}_{col}", loc=cq.Location(cq.Vector(x, 0, z))
            )

    return asm


def build_full_compound(
    rotate_x_deg: float = 0.0,
    rotate_y_deg: float = 0.0,
    rotate_z_deg: float = 0.0,
):
    shape = build_full_assembly().toCompound()
    if rotate_x_deg:
        shape = shape.rotate((0, 0, 0), (1, 0, 0), rotate_x_deg)
    if rotate_y_deg:
        shape = shape.rotate((0, 0, 0), (0, 1, 0), rotate_y_deg)
    if rotate_z_deg:
        shape = shape.rotate((0, 0, 0), (0, 0, 1), rotate_z_deg)
    return shape


if __name__ == "__main__":
    asm = build_full_assembly()
    try:
        asm.save("full_tabletop_assembly.step")
    except Exception:
        pass
