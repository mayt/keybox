# CadQuery CAD Source

This directory is the new Python-based CAD source direction.

## Files

- `params.py`: shared tabletop prototype dimensions
- `mini_box_cartridge.py`: self-contained mini-box cartridge model
- `full_tabletop_assembly.py`: host enclosure + slot guides + 9 cartridge assembly

## Why CadQuery

- Python-native parametric modeling
- stronger path to `STEP` export than OpenSCAD concept files
- better fit for manufacturing-oriented workflows

## Current status

These files were written from the current prototype concept, but they were **not executed in this workspace** because `cadquery` is not installed here.

## Intended outputs

- `mini_box_cartridge.step`
- `full_tabletop_assembly.step`

## Notes

- Treat the existing `.scad` files as rough concept references
- Treat this folder as the new source-of-truth direction for programmable CAD
