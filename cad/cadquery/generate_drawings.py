from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from params import P


OUT = Path(__file__).resolve().parent


@dataclass
class SvgCanvas:
    width: int
    height: int

    def __post_init__(self) -> None:
        self.parts: list[str] = []
        self.parts.append(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" viewBox="0 0 {self.width} {self.height}">'
        )
        self.parts.append(
            f'<rect x="0" y="0" width="{self.width}" height="{self.height}" fill="#eef2f6"/>'
        )
        self.parts.append(
            "<style>"
            ".outline{stroke:#1c1f23;stroke-width:2.4;fill:none}"
            ".hidden{stroke:#7a7f87;stroke-width:1.1;fill:none;stroke-dasharray:4 4}"
            ".light{stroke:#626b75;stroke-width:1.3;fill:none}"
            ".dim{stroke:#0d4d87;stroke-width:1.5;fill:none}"
            ".grid{stroke:#c4ccd6;stroke-width:1;fill:none}"
            ".fill1{fill:#ffffff;stroke:#1c1f23;stroke-width:1.8}"
            ".fill2{fill:#cfd9e6;stroke:#1c1f23;stroke-width:1.6}"
            ".fill3{fill:#9fb4ca;stroke:#1c1f23;stroke-width:1.6}"
            ".accent{fill:#d8b07a;stroke:#1c1f23;stroke-width:1.5}"
            ".label{font:14px Arial,Helvetica,sans-serif;fill:#111;font-weight:600}"
            ".small{font:12px Arial,Helvetica,sans-serif;fill:#222}"
            ".title{font:16px Arial,Helvetica,sans-serif;font-weight:bold;fill:#111}"
            ".note{font:12px Arial,Helvetica,sans-serif;fill:#0d4d87;font-weight:600}"
            "</style>"
        )
        self.parts.append(
            "<defs>"
            '<marker id="arrow" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto">'
            '<path d="M0,0 L8,4 L0,8 z" fill="#1f4e79"/>'
            "</marker>"
            "</defs>"
        )

    def add(self, s: str) -> None:
        self.parts.append(s)

    def finish(self) -> str:
        return "\n".join(self.parts + ["</svg>"])


def rect(x: float, y: float, w: float, h: float, cls: str = "outline") -> str:
    return f'<rect class="{cls}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}"/>'


def line(x1: float, y1: float, x2: float, y2: float, cls: str = "outline") -> str:
    return (
        f'<line class="{cls}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
    )


def text(
    x: float, y: float, value: str, cls: str = "label", anchor: str = "start"
) -> str:
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{value}</text>'


def dim_h(
    x1: float, x2: float, y: float, ext_y1: float, ext_y2: float, label: str
) -> list[str]:
    xm = (x1 + x2) / 2
    return [
        line(x1, ext_y1, x1, y, "dim"),
        line(x2, ext_y2, x2, y, "dim"),
        f'<line class="dim" x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" marker-start="url(#arrow)" marker-end="url(#arrow)"/>',
        text(xm, y - 6, label, "note", "middle"),
    ]


def dim_v(
    y1: float, y2: float, x: float, ext_x1: float, ext_x2: float, label: str
) -> list[str]:
    ym = (y1 + y2) / 2
    return [
        line(ext_x1, y1, x, y1, "dim"),
        line(ext_x2, y2, x, y2, "dim"),
        f'<line class="dim" x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" marker-start="url(#arrow)" marker-end="url(#arrow)"/>',
        f'<text class="note" x="{x + 14:.1f}" y="{ym:.1f}" transform="rotate(90 {x + 14:.1f},{ym:.1f})">{label}</text>',
    ]


def add_grid_background(c: SvgCanvas, spacing: int = 25) -> None:
    for x in range(0, c.width, spacing):
        c.add(line(x, 0, x, c.height, "grid"))
    for y in range(0, c.height, spacing):
        c.add(line(0, y, c.width, y, "grid"))


def draw_full_front(path: Path) -> None:
    c = SvgCanvas(1100, 820)
    add_grid_background(c)
    c.add(text(40, 35, "TABLETOP HOST ASSEMBLY - FRONT", "title"))

    scale = 1.35
    ox = 170
    oy = 80
    ow = P.outer_w * scale
    oh = P.outer_h * scale
    c.add(rect(ox, oy, ow, oh, "fill1"))

    screen_x = ox + ((P.outer_w - P.screen_cutout_w) / 2) * scale
    screen_y = oy + (P.top_margin * scale)
    c.add(
        rect(
            screen_x - P.tablet_bezel_overlap * scale,
            screen_y - P.tablet_bezel_overlap * scale,
            (P.screen_cutout_w + 2 * P.tablet_bezel_overlap) * scale,
            (P.screen_cutout_h + 2 * P.tablet_bezel_overlap) * scale,
            "fill2",
        )
    )
    c.add(
        rect(
            screen_x,
            screen_y,
            P.screen_cutout_w * scale,
            P.screen_cutout_h * scale,
            "outline",
        )
    )

    grid_y = oy + (P.base_foot_h + P.grid_y) * scale
    for row in range(P.rows):
        for col in range(P.cols):
            x, _, z = P.drawer_face_origin(col, row)
            x = ox + x * scale
            y = oy + z * scale
            c.add(rect(x, y, P.drawer_face_w * scale, P.drawer_face_h * scale, "fill3"))

    for part in dim_h(
        ox,
        ox + ow,
        oy + oh + 55,
        oy + oh,
        oy + oh,
        f"{P.outer_w:.0f} mm overall width target",
    ):
        c.add(part)
    for part in dim_v(
        oy,
        oy + oh,
        ox + ow + 65,
        ox + ow,
        ox + ow,
        f"{P.outer_h:.0f} mm overall height target",
    ):
        c.add(part)
    for part in dim_h(
        ox + P.grid_x * scale,
        ox + (P.grid_x + P.grid_w) * scale,
        oy + oh + 100,
        oy + oh,
        oy + oh,
        f"{P.grid_w:.0f} mm cartridge bay grid",
    ):
        c.add(part)
    for part in dim_h(
        ox + P.grid_x * scale,
        ox + (P.grid_x + P.grid_x + P.cell_open_w) * scale - P.grid_x * scale,
        oy + oh + 145,
        oy + oh,
        oy + oh,
        f"{P.cell_open_w:.0f} mm single bay opening",
    ):
        c.add(part)

    c.add(text(820, 160, "tablet/display piece", "label"))
    c.add(line(760, 165, screen_x + 50, screen_y - 10, "light"))
    c.add(text(820, 205, "front shroud / cabinet face", "label"))
    c.add(line(760, 210, ox + ow, oy + 40, "light"))
    c.add(text(820, 270, "3 x 3 front-facing", "label"))
    c.add(text(820, 290, "mini-box drawers", "label"))
    c.add(line(760, 275, ox + 360, grid_y + 150, "light"))
    c.add(text(820, 340, "drawer bay grid lines", "label"))
    c.add(line(760, 345, ox + 265, grid_y + 5, "light"))

    path.write_text(c.finish(), encoding="utf-8")


def draw_full_top(path: Path) -> None:
    c = SvgCanvas(1100, 760)
    add_grid_background(c)
    c.add(text(40, 35, "TABLETOP HOST ASSEMBLY - TOP", "title"))

    scale = 1.55
    ox = 160
    oy = 120
    ow = P.outer_w * scale
    od = P.outer_d * scale
    c.add(rect(ox, oy, ow, od, "fill1"))

    # Tablet body behind front face.
    tbx = ox + (P.outer_w - P.tablet_body_w) / 2 * scale
    c.add(
        rect(
            tbx,
            oy + (P.front_panel + 2) * scale,
            P.tablet_body_w * scale,
            P.tablet_body_d * scale,
            "fill2",
        )
    )

    for row in range(P.rows):
        for col in range(P.cols):
            x = (
                ox
                + (P.grid_x + col * P.cell_pitch_x + (P.cell_open_w - P.mini_box_w) / 2)
                * scale
            )
            y = oy + P.front_panel * scale
            c.add(rect(x, y, P.mini_box_w * scale, P.mini_box_d * scale, "fill3"))

    for part in dim_h(
        ox,
        ox + ow,
        oy + od + 55,
        oy + od,
        oy + od,
        f"{P.outer_w:.0f} mm overall width target",
    ):
        c.add(part)
    for part in dim_v(
        oy,
        oy + od,
        ox + ow + 65,
        ox + ow,
        ox + ow,
        f"{P.outer_d:.0f} mm overall depth target",
    ):
        c.add(part)
    for part in dim_v(
        oy + P.front_panel * scale,
        oy + P.front_panel * scale + P.mini_box_d * scale,
        ox - 60,
        ox,
        ox,
        f"{P.mini_box_d:.0f} mm mini-box depth",
    ):
        c.add(part)

    c.add(text(860, 180, "front insertion direction", "label"))
    c.add(line(820, 185, ox + 260, oy + 18, "light"))
    c.add(text(860, 230, "tablet body setback", "label"))
    c.add(line(820, 235, tbx + 80, oy + 20, "light"))
    c.add(text(860, 290, "rear backplate region", "label"))
    c.add(line(820, 295, ox + 300, oy + od - 30, "light"))
    c.add(text(860, 350, "3 columns of drawer modules", "label"))
    c.add(line(820, 355, ox + 360, oy + 120, "light"))

    path.write_text(c.finish(), encoding="utf-8")


def draw_full_side(path: Path) -> None:
    c = SvgCanvas(980, 760)
    add_grid_background(c)
    c.add(text(40, 35, "TABLETOP HOST ASSEMBLY - SIDE", "title"))

    scale = 1.6
    ox = 150
    oy = 90
    od = P.outer_d * scale
    oh = P.outer_h * scale
    c.add(rect(ox, oy, od, oh, "fill1"))

    # Tablet body.
    screen_y = P.top_margin
    tb_y = oy + (screen_y - (P.tablet_body_h - P.screen_cutout_h) / 2) * scale
    c.add(
        rect(
            ox + (P.front_panel + 2) * scale,
            tb_y,
            P.tablet_body_d * scale,
            P.tablet_body_h * scale,
            "fill2",
        )
    )

    # Cartridge stack simplified as 3 drawer depths.
    for row in range(P.rows):
        y = oy + (P.base_foot_h + P.grid_y + row * P.cell_pitch_y) * scale
        c.add(rect(ox + 5, y, P.mini_box_d * scale, P.mini_box_h * scale, "fill3"))

    for part in dim_h(
        ox,
        ox + od,
        oy + oh + 55,
        oy + oh,
        oy + oh,
        f"{P.outer_d:.0f} mm overall depth target",
    ):
        c.add(part)
    for part in dim_v(
        oy,
        oy + oh,
        ox + od + 60,
        ox + od,
        ox + od,
        f"{P.outer_h:.0f} mm overall height target",
    ):
        c.add(part)
    for part in dim_h(
        ox + 5,
        ox + 5 + P.mini_box_d * scale,
        oy + oh + 100,
        oy + oh,
        oy + oh,
        f"{P.mini_box_d:.0f} mm drawer-module depth",
    ):
        c.add(part)

    c.add(text(640, 170, "tablet mount region", "label"))
    c.add(line(610, 175, ox + 35, tb_y + 20, "light"))
    c.add(text(640, 250, "front-facing drawer modules", "label"))
    c.add(line(610, 255, ox + 130, oy + 260, "light"))
    c.add(text(640, 315, "rear service / connector zone", "label"))
    c.add(line(610, 320, ox + od - 20, oy + 300, "light"))

    path.write_text(c.finish(), encoding="utf-8")


def draw_box_front(path: Path) -> None:
    c = SvgCanvas(760, 680)
    add_grid_background(c)
    c.add(text(40, 35, "MINI-BOX CARTRIDGE - FRONT", "title"))
    scale = 3.8
    ox = 150
    oy = 120
    w = P.mini_box_w * scale
    h = P.mini_box_h * scale
    c.add(
        rect(
            ox - P.flange_overlap * scale,
            oy - P.flange_overlap * scale,
            w + 2 * P.flange_overlap * scale,
            h + 2 * P.flange_overlap * scale,
            "fill2",
        )
    )
    c.add(rect(ox, oy, w, h, "fill3"))
    for part in dim_h(
        ox,
        ox + P.cell_open_w * scale,
        oy + h + 60,
        oy + h,
        oy + h,
        "120 mm host opening",
    ):
        c.add(part)
    for part in dim_v(
        oy,
        oy + P.cell_open_h * scale,
        ox + w + 55,
        ox + w,
        ox + w,
        "120 mm host opening",
    ):
        c.add(part)
    c.add(text(560, 180, "front flange", "label"))
    c.add(line(530, 185, ox - 15, oy - 15, "light"))
    c.add(text(560, 240, "door panel", "label"))
    c.add(line(530, 245, ox + 50, oy + 60, "light"))
    c.add(text(560, 300, "drawer face", "label"))
    c.add(line(530, 305, ox + 110, oy + 140, "light"))
    path.write_text(c.finish(), encoding="utf-8")


def draw_box_top(path: Path) -> None:
    c = SvgCanvas(900, 620)
    add_grid_background(c)
    c.add(text(40, 35, "MINI-BOX CARTRIDGE - TOP", "title"))
    scale = 3.0
    ox = 120
    oy = 150
    c.add(rect(ox, oy, P.mini_box_w * scale, P.mini_box_d * scale, "fill3"))
    c.add(
        rect(
            ox + (P.mini_box_w - 54) * scale,
            oy + 42 * scale,
            14 * scale,
            36 * scale,
            "fill2",
        )
    )
    c.add(
        rect(
            ox + (P.mini_box_w - P.connector_block_w) / 2 * scale,
            oy + (P.mini_box_d - 8) * scale,
            P.connector_block_w * scale,
            8 * scale,
            "fill2",
        )
    )
    for part in dim_h(
        ox,
        ox + P.mini_box_w * scale,
        oy + P.mini_box_d * scale + 55,
        oy + P.mini_box_d * scale,
        oy + P.mini_box_d * scale,
        "118.8 mm cartridge width",
    ):
        c.add(part)
    for part in dim_v(
        oy,
        oy + P.mini_box_d * scale,
        ox + P.mini_box_w * scale + 55,
        ox + P.mini_box_w * scale,
        ox + P.mini_box_w * scale,
        "182 mm cartridge depth",
    ):
        c.add(part)
    c.add(text(610, 210, "slot guidance rails", "label"))
    c.add(line(580, 215, ox + 8, oy + 70, "light"))
    c.add(text(610, 280, "lock mechanism zone", "label"))
    c.add(line(580, 285, ox + 300, oy + 160, "light"))
    c.add(text(610, 350, "rear connector target", "label"))
    c.add(line(580, 355, ox + 180, oy + 520, "light"))
    path.write_text(c.finish(), encoding="utf-8")


def draw_box_side(path: Path) -> None:
    c = SvgCanvas(900, 620)
    add_grid_background(c)
    c.add(text(40, 35, "MINI-BOX CARTRIDGE - SIDE", "title"))
    scale = 3.0
    ox = 120
    oy = 120
    c.add(rect(ox, oy, P.mini_box_d * scale, P.mini_box_h * scale, "fill3"))
    c.add(
        rect(
            ox - P.flange_overlap * scale,
            oy,
            P.flange_overlap * scale,
            P.mini_box_h * scale,
            "fill2",
        )
    )
    c.add(rect(ox + 12, oy + 30, P.usable_d * scale, P.usable_h * scale, "fill1"))
    c.add(rect(ox + (P.mini_box_d - 30) * scale, oy + 140, 26 * scale, 90, "accent"))
    for part in dim_h(
        ox,
        ox + P.mini_box_d * scale,
        oy + P.mini_box_h * scale + 55,
        oy + P.mini_box_h * scale,
        oy + P.mini_box_h * scale,
        "182 mm cartridge depth",
    ):
        c.add(part)
    for part in dim_v(
        oy,
        oy + P.mini_box_h * scale,
        ox + P.mini_box_d * scale + 55,
        ox + P.mini_box_d * scale,
        ox + P.mini_box_d * scale,
        "118.8 mm cartridge height",
    ):
        c.add(part)
    c.add(text(650, 180, "front flange", "label"))
    c.add(line(620, 185, ox - 10, oy + 30, "light"))
    c.add(text(650, 250, f"usable cavity {P.usable_d:.0f} mm deep", "label"))
    c.add(line(620, 255, ox + 180, oy + 120, "light"))
    c.add(text(650, 320, "lock / latch zone", "label"))
    c.add(line(620, 325, ox + 500, oy + 180, "light"))
    c.add(text(650, 390, "rear backplate / connector", "label"))
    c.add(line(620, 395, ox + 520, oy + 260, "light"))
    path.write_text(c.finish(), encoding="utf-8")


def draw_tablet_front(path: Path) -> None:
    c = SvgCanvas(760, 520)
    add_grid_background(c)
    c.add(text(40, 35, "TABLET / DISPLAY PIECE - FRONT", "title"))
    scale = 3.0
    ox = 110
    oy = 110
    ow = (P.screen_cutout_w + 2 * P.tablet_bezel_overlap) * scale
    oh = (P.screen_cutout_h + 2 * P.tablet_bezel_overlap) * scale
    c.add(rect(ox, oy, ow, oh, "fill2"))
    c.add(
        rect(
            ox + P.tablet_bezel_overlap * scale,
            oy + P.tablet_bezel_overlap * scale,
            P.screen_cutout_w * scale,
            P.screen_cutout_h * scale,
            "fill1",
        )
    )
    for part in dim_h(
        ox, ox + ow, oy + oh + 55, oy + oh, oy + oh, "210 mm bezel width"
    ):
        c.add(part)
    c.add(text(560, 170, "tablet bezel", "label"))
    c.add(line(530, 175, ox + 20, oy + 20, "light"))
    c.add(text(560, 240, "display opening", "label"))
    c.add(line(530, 245, ox + 100, oy + 100, "light"))
    path.write_text(c.finish(), encoding="utf-8")


def draw_tablet_top(path: Path) -> None:
    c = SvgCanvas(760, 420)
    add_grid_background(c)
    c.add(text(40, 35, "TABLET / DISPLAY PIECE - TOP", "title"))
    scale = 8.0
    ox = 100
    oy = 130
    c.add(rect(ox, oy, P.tablet_body_w * 2.2, P.tablet_body_d * scale, "fill2"))
    c.add(
        rect(
            ox - 10,
            oy + 20,
            P.tablet_body_w * 2.2 + 20,
            P.tablet_mount_shelf_d * 1.8,
            "fill1",
        )
    )
    c.add(text(560, 170, "recessed display body", "label"))
    c.add(line(530, 175, ox + 120, oy + 40, "light"))
    c.add(text(560, 230, "mount shelf region", "label"))
    c.add(line(530, 235, ox + 150, oy + 70, "light"))
    path.write_text(c.finish(), encoding="utf-8")


def draw_tablet_side(path: Path) -> None:
    c = SvgCanvas(760, 520)
    add_grid_background(c)
    c.add(text(40, 35, "TABLET / DISPLAY PIECE - SIDE", "title"))
    scale = 3.0
    ox = 120
    oy = 90
    c.add(rect(ox, oy, P.tablet_body_d * scale, P.tablet_body_h * scale, "fill2"))
    c.add(
        rect(
            ox - P.tablet_bezel_t * scale,
            oy + 20,
            P.tablet_bezel_t * scale,
            (P.screen_cutout_h + 20) * scale / 3.0,
            "fill3",
        )
    )
    c.add(
        rect(
            ox - 12,
            oy + 10,
            P.tablet_mount_shelf_d * scale,
            P.tablet_mount_shelf_t * scale,
            "fill1",
        )
    )
    c.add(
        rect(
            ox - 12,
            oy + P.tablet_body_h * scale - 18,
            P.tablet_mount_shelf_d * scale,
            P.tablet_mount_shelf_t * scale,
            "fill1",
        )
    )
    c.add(text(500, 160, "front bezel", "label"))
    c.add(line(470, 165, ox - 8, oy + 100, "light"))
    c.add(text(500, 235, "recessed display body", "label"))
    c.add(line(470, 240, ox + 25, oy + 150, "light"))
    c.add(text(500, 310, "upper / lower mount shelves", "label"))
    c.add(line(470, 315, ox + 20, oy + 40, "light"))
    path.write_text(c.finish(), encoding="utf-8")


def main() -> None:
    draw_full_front(OUT / "full_tabletop_assembly_front_drawing.svg")
    draw_full_top(OUT / "full_tabletop_assembly_top_drawing.svg")
    draw_full_side(OUT / "full_tabletop_assembly_side_drawing.svg")
    draw_box_front(OUT / "mini_box_cartridge_front_drawing.svg")
    draw_box_top(OUT / "mini_box_cartridge_top_drawing.svg")
    draw_box_side(OUT / "mini_box_cartridge_side_drawing.svg")
    draw_tablet_front(OUT / "tablet_piece_front_drawing.svg")
    draw_tablet_top(OUT / "tablet_piece_top_drawing.svg")
    draw_tablet_side(OUT / "tablet_piece_side_drawing.svg")


if __name__ == "__main__":
    main()
