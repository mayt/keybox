from dataclasses import dataclass


@dataclass(frozen=True)
class TabletopParams:
    outer_w: float = 460.0
    outer_h: float = 580.0
    outer_d: float = 205.0
    wall: float = 2.0
    front_panel: float = 2.5
    base_foot_h: float = 8.0

    screen_cutout_w: float = 190.0
    screen_cutout_h: float = 118.0
    top_margin: float = 24.0
    bottom_margin: float = 24.0
    tablet_body_w: float = 210.0
    tablet_body_h: float = 138.0
    tablet_body_d: float = 12.0
    tablet_bezel_overlap: float = 10.0
    tablet_bezel_t: float = 3.0
    tablet_mount_shelf_d: float = 18.0
    tablet_mount_shelf_t: float = 2.5

    cols: int = 3
    rows: int = 3
    cell_open_w: float = 120.0
    cell_open_h: float = 120.0
    cell_pitch_x: float = 128.0
    cell_pitch_y: float = 128.0

    mini_box_w: float = 118.8
    mini_box_h: float = 118.8
    mini_box_d: float = 182.0
    shell_t: float = 1.0
    flange_overlap: float = 7.0
    flange_t: float = 2.0

    side_rail_t: float = 2.5
    side_rail_h: float = 8.0
    side_rail_inset: float = 16.0
    side_rail_len: float = 120.0
    rear_stop_t: float = 3.0

    usable_w: float = 100.0
    usable_h: float = 100.0
    usable_d: float = 150.0

    door_gap: float = 1.7
    door_t: float = 1.2
    door_return: float = 8.0

    lock_body_w: float = 54.0
    lock_body_h: float = 28.0
    lock_body_d: float = 22.0
    strike_block_w: float = 18.0
    strike_block_h: float = 36.0
    strike_block_d: float = 14.0

    connector_block_w: float = 42.0
    connector_block_h: float = 18.0
    connector_block_d: float = 10.0
    backplate_t: float = 3.0
    front_shroud_t: float = 8.0
    front_shroud_overlap: float = 6.0
    drawer_face_w: float = 112.0
    drawer_face_h: float = 112.0
    drawer_face_t: float = 6.0
    drawer_pull_w: float = 18.0
    drawer_pull_h: float = 18.0
    drawer_pull_d: float = 10.0

    @property
    def grid_w(self) -> float:
        return self.cols * self.cell_open_w + (self.cols - 1) * (
            self.cell_pitch_x - self.cell_open_w
        )

    @property
    def grid_h(self) -> float:
        return self.rows * self.cell_open_h + (self.rows - 1) * (
            self.cell_pitch_y - self.cell_open_h
        )

    @property
    def grid_x(self) -> float:
        return (self.outer_w - self.grid_w) / 2

    @property
    def grid_y(self) -> float:
        return self.bottom_margin

    def cartridge_origin(self, col: int, row: int) -> tuple[float, float, float]:
        x = (
            self.grid_x
            + col * self.cell_pitch_x
            + (self.cell_open_w - self.mini_box_w) / 2
        )
        y = 0.0
        z = (
            self.base_foot_h
            + self.grid_y
            + row * self.cell_pitch_y
            + (self.cell_open_h - self.mini_box_h) / 2
        )
        return x, y, z

    def drawer_face_origin(self, col: int, row: int) -> tuple[float, float, float]:
        cx, cy, cz = self.cartridge_origin(col, row)
        x = cx + (self.mini_box_w - self.drawer_face_w) / 2
        y = cy
        z = cz + (self.mini_box_h - self.drawer_face_h) / 2
        return x, y, z


P = TabletopParams()
