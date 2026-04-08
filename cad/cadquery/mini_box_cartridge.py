import cadquery as cq

from params import P


def build_cartridge_shell() -> cq.Workplane:
    outer = cq.Workplane("XY").box(
        P.mini_box_w,
        P.mini_box_d,
        P.mini_box_h,
        centered=(False, False, False),
    )

    front_flange = (
        cq.Workplane("XY")
        .transformed(offset=(-P.flange_overlap, 0, -P.flange_overlap))
        .box(
            P.mini_box_w + 2 * P.flange_overlap,
            P.flange_t,
            P.mini_box_h + 2 * P.flange_overlap,
            centered=(False, False, False),
        )
    )

    shell = outer.union(front_flange)

    cavity = (
        cq.Workplane("XY")
        .transformed(offset=(P.shell_t, P.shell_t, P.shell_t))
        .box(
            P.mini_box_w - 2 * P.shell_t,
            P.mini_box_d - 2 * P.shell_t,
            P.mini_box_h - 2 * P.shell_t,
            centered=(False, False, False),
        )
    )

    front_open = (
        cq.Workplane("XY")
        .transformed(offset=(P.shell_t, 0, P.flange_t + P.shell_t))
        .box(
            P.mini_box_w - 2 * P.shell_t,
            P.flange_t + 0.1,
            P.mini_box_h - 2 * P.shell_t,
            centered=(False, False, False),
        )
    )

    shell = shell.cut(cavity).cut(front_open)

    rail_offsets_z = [10.0, P.mini_box_h - 10.0 - P.side_rail_h]
    for z in rail_offsets_z:
        left_rail = (
            cq.Workplane("XY")
            .transformed(offset=(0, P.side_rail_inset, P.flange_t + z))
            .box(
                P.side_rail_t,
                P.side_rail_len,
                P.side_rail_h,
                centered=(False, False, False),
            )
        )
        right_rail = (
            cq.Workplane("XY")
            .transformed(
                offset=(P.mini_box_w - P.side_rail_t, P.side_rail_inset, P.flange_t + z)
            )
            .box(
                P.side_rail_t,
                P.side_rail_len,
                P.side_rail_h,
                centered=(False, False, False),
            )
        )
        shell = shell.union(left_rail).union(right_rail)

    rear_stop = (
        cq.Workplane("XY")
        .transformed(offset=(0, P.mini_box_d - P.rear_stop_t + P.flange_t, 0))
        .box(
            P.mini_box_w,
            P.rear_stop_t,
            P.mini_box_h + P.flange_t,
            centered=(False, False, False),
        )
    )
    return shell.union(rear_stop)


def build_door(open_angle_deg: float = 0.0) -> cq.Workplane:
    w = P.drawer_face_w
    h = P.drawer_face_h
    face_x = (P.mini_box_w - w) / 2
    face_z = (P.mini_box_h - h) / 2
    hinge_x = face_x
    hinge_y = 0.5

    panel = (
        cq.Workplane("XY")
        .box(w, P.drawer_face_t, h, centered=(False, False, False))
        .translate((0, 0, 0))
    )

    top_return = (
        cq.Workplane("XY")
        .box(w, P.shell_t, P.door_return, centered=(False, False, False))
        .translate((0, P.drawer_face_t, h - P.door_return))
    )
    bottom_return = (
        cq.Workplane("XY")
        .box(w, P.shell_t, P.door_return, centered=(False, False, False))
        .translate((0, P.drawer_face_t, 0))
    )
    side_return = (
        cq.Workplane("XY")
        .box(P.shell_t, P.shell_t, h, centered=(False, False, False))
        .translate((w - P.shell_t, P.drawer_face_t, 0))
    )

    pull = (
        cq.Workplane("XY")
        .box(
            P.drawer_pull_w,
            P.drawer_pull_d,
            P.drawer_pull_h,
            centered=(False, False, False),
        )
        .translate(
            (
                w / 2 - P.drawer_pull_w / 2,
                -P.drawer_pull_d + 1.0,
                h / 2 - P.drawer_pull_h / 2,
            )
        )
    )

    door = panel.union(top_return).union(bottom_return).union(side_return).union(pull)
    door = door.translate((face_x, hinge_y, face_z))

    if open_angle_deg:
        door = door.rotate(
            (hinge_x, hinge_y, 0), (hinge_x, hinge_y, 1), -open_angle_deg
        )

    return door


def build_lock_pack() -> cq.Workplane:
    bracket = (
        cq.Workplane("XY")
        .transformed(
            offset=(
                P.mini_box_w - 10.5,
                P.flange_t + 18,
                P.flange_t + (P.mini_box_h - 78) / 2,
            )
        )
        .box(2.5, 36, 78, centered=(False, False, False))
    )
    strike = (
        cq.Workplane("XY")
        .transformed(
            offset=(
                P.mini_box_w - P.strike_block_d - 2,
                P.flange_t + 42,
                P.flange_t + (P.mini_box_h - P.strike_block_h) / 2,
            )
        )
        .box(
            P.strike_block_d,
            P.strike_block_w,
            P.strike_block_h,
            centered=(False, False, False),
        )
    )
    return bracket.union(strike)


def build_connector_target() -> cq.Workplane:
    return (
        cq.Workplane("XY")
        .transformed(
            offset=(
                (P.mini_box_w - P.connector_block_w) / 2,
                P.mini_box_d - 0.8,
                (P.mini_box_h - P.connector_block_h) / 2,
            )
        )
        .box(
            P.connector_block_w,
            0.8,
            P.connector_block_h,
            centered=(False, False, False),
        )
    )


def build_backplate_register() -> cq.Workplane:
    return (
        cq.Workplane("XY")
        .transformed(offset=(4, P.mini_box_d - P.backplate_t, 4))
        .box(
            P.mini_box_w - 8,
            P.backplate_t,
            P.mini_box_h - 8,
            centered=(False, False, False),
        )
    )


def build_mini_box(open_angle_deg: float = 0.0) -> cq.Assembly:
    assembly = cq.Assembly(name="mini_box_cartridge")
    assembly.add(
        build_cartridge_shell(), name="shell", color=cq.Color(0.60, 0.67, 0.76, 0.42)
    )
    assembly.add(
        build_door(open_angle_deg), name="door", color=cq.Color(0.16, 0.38, 0.82, 0.95)
    )
    assembly.add(
        build_lock_pack(), name="lock_pack", color=cq.Color(0.72, 0.56, 0.28, 0.95)
    )
    assembly.add(
        build_backplate_register(),
        name="backplate_register",
        color=cq.Color(0.55, 0.32, 0.18, 0.65),
    )
    return assembly


if __name__ == "__main__":
    asm = build_mini_box()
    try:
        asm.save("mini_box_cartridge.step")
    except Exception:
        pass
