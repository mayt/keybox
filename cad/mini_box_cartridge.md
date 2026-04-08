# Mini Box Cartridge Concept

## Goal

Make each compartment a self-contained preassembled box that slides into a larger host enclosure, similar to a drive bay or hot-swap sled concept.

## Architecture

Each mini-box cartridge should include:

- its own small box shell
- its own front door
- its own hinge geometry
- its own lock and strike mechanism
- its own local sensor mounting locations
- its own slot-guidance features

The larger enclosure should act as a **host chassis**, not as the actual compartment walls.

## Why this is better

- easier manufacturing and replacement by module
- easier service swap of one failed compartment
- cleaner pre-test of each mini box before final install
- better path to mixed-size future modules if slot standards are preserved

## Current CAD model

`mini_box_cartridge.scad` models:

- cartridge shell
- front flange
- side slide rails
- rear stop feature
- release tab reference
- integrated door
- integrated lock pack envelope
- usable internal volume reference

## Host enclosure concept

The host enclosure should provide:

- slot openings on the front face
- slot guides or support rails
- power/signal distribution to each slot area
- screen and controller area
- service access from the rear or top

## Remaining unknowns

- exact insertion retention method
- whether connectors should blind-mate or use short harnesses
- final lock family
- sensor bracket details
- anti-rattle / anti-vibration features
