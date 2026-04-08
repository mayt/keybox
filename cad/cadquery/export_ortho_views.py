from cadquery import exporters

from full_tabletop_assembly import build_full_assembly
from mini_box_cartridge import build_mini_box
from tablet_piece import build_tablet_piece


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


def export_ortho_views() -> None:
    full_shape = build_full_assembly().toCompound()
    box_shape = build_mini_box().toCompound()
    tablet_shape = build_tablet_piece().toCompound()

    projections = {
        "front": (0, -1, 0),
        "top": (0, 0, 1),
        "side": (1, 0, 0),
    }

    for suffix, direction in projections.items():
        export_svg(
            full_shape, f"full_tabletop_assembly_{suffix}_drawing.svg", direction
        )
        export_svg(box_shape, f"mini_box_cartridge_{suffix}_drawing.svg", direction)
        export_svg(tablet_shape, f"tablet_piece_{suffix}_drawing.svg", direction)


if __name__ == "__main__":
    export_ortho_views()
