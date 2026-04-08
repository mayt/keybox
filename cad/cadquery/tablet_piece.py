import cadquery as cq

from params import P


def tablet_origin() -> tuple[float, float, float]:
    x = (P.outer_w - P.screen_cutout_w) / 2
    z = P.base_foot_h + P.outer_h - P.top_margin - P.screen_cutout_h
    return x, 0.0, z


def build_tablet_bezel() -> cq.Workplane:
    x, _, z = tablet_origin()
    outer_w = P.screen_cutout_w + 2 * P.tablet_bezel_overlap
    outer_h = P.screen_cutout_h + 2 * P.tablet_bezel_overlap

    bezel = (
        cq.Workplane("XY")
        .transformed(offset=(x - P.tablet_bezel_overlap, 0, z - P.tablet_bezel_overlap))
        .box(outer_w, P.tablet_bezel_t, outer_h, centered=(False, False, False))
    )
    opening = (
        cq.Workplane("XY")
        .transformed(offset=(x, -0.1, z))
        .box(
            P.screen_cutout_w,
            P.tablet_bezel_t + 0.2,
            P.screen_cutout_h,
            centered=(False, False, False),
        )
    )
    return bezel.cut(opening)


def build_tablet_body() -> cq.Workplane:
    x, _, z = tablet_origin()
    return (
        cq.Workplane("XY")
        .transformed(
            offset=(
                x - (P.tablet_body_w - P.screen_cutout_w) / 2,
                P.front_panel + 2,
                z - (P.tablet_body_h - P.screen_cutout_h) / 2,
            )
        )
        .box(
            P.tablet_body_w,
            P.tablet_body_d,
            P.tablet_body_h,
            centered=(False, False, False),
        )
    )


def build_tablet_mount_shelf() -> cq.Workplane:
    x, _, z = tablet_origin()
    shelf_w = P.tablet_body_w + 12
    shelf_h = 12
    lower_shelf = (
        cq.Workplane("XY")
        .transformed(
            offset=(
                x - (shelf_w - P.screen_cutout_w) / 2,
                P.front_panel + 8,
                z - 6,
            )
        )
        .box(
            shelf_w,
            P.tablet_mount_shelf_d,
            P.tablet_mount_shelf_t,
            centered=(False, False, False),
        )
    )
    upper_shelf = (
        cq.Workplane("XY")
        .transformed(
            offset=(
                x - (shelf_w - P.screen_cutout_w) / 2,
                P.front_panel + 8,
                z + P.screen_cutout_h - P.tablet_mount_shelf_t + 6,
            )
        )
        .box(
            shelf_w,
            P.tablet_mount_shelf_d,
            P.tablet_mount_shelf_t,
            centered=(False, False, False),
        )
    )
    return lower_shelf.union(upper_shelf)


def build_tablet_piece() -> cq.Assembly:
    assembly = cq.Assembly(name="tablet_piece")
    assembly.add(
        build_tablet_bezel(), name="bezel", color=cq.Color(0.12, 0.12, 0.12, 0.95)
    )
    assembly.add(
        build_tablet_body(), name="tablet_body", color=cq.Color(0.10, 0.12, 0.14, 0.55)
    )
    assembly.add(
        build_tablet_mount_shelf(),
        name="mount_shelf",
        color=cq.Color(0.55, 0.58, 0.62, 0.70),
    )
    return assembly


if __name__ == "__main__":
    asm = build_tablet_piece()
    try:
        asm.save("tablet_piece.step")
    except Exception:
        pass
