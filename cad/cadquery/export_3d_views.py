from cadquery import exporters

from full_tabletop_assembly import build_full_assembly
from mini_box_cartridge import build_mini_box


SVG_OPTS = {
    "width": 1400,
    "height": 1000,
    "marginLeft": 20,
    "marginTop": 20,
    "showAxes": False,
}


def export_svg(shape, path: str, projection_dir: tuple[float, float, float]) -> None:
    exporters.export(
        shape,
        path,
        opt={
            **SVG_OPTS,
            "projectionDir": projection_dir,
        },
    )


def export_3d_views() -> None:
    full_shape = build_full_assembly().toCompound()
    box_shape = build_mini_box().toCompound()

    # Rotated another 90 degrees around vertical axis.
    export_svg(full_shape, "full_tabletop_assembly.svg", (2.2, -1.5, 1.2))
    export_svg(box_shape, "mini_box_cartridge.svg", (2.0, -1.4, 1.1))

    export_svg(full_shape, "full_tabletop_assembly_front_iso.svg", (2.2, -1.5, 1.2))
    export_svg(box_shape, "mini_box_cartridge_front_iso.svg", (2.0, -1.4, 1.1))

    export_svg(full_shape, "full_tabletop_assembly_side_iso.svg", (0.25, -2.4, 1.2))
    export_svg(box_shape, "mini_box_cartridge_side_iso.svg", (0.25, -2.2, 1.05))


if __name__ == "__main__":
    export_3d_views()
