# Cartridge Retention And Connector Concept

## Goal

Define how a preassembled mini-box cartridge is:

- held in the host enclosure
- removed for service
- connected for power and signal

## Recommended first-pass approach

### Retention

Use a **front service latch + rear hard stop**.

- cartridge slides in from the front
- rear stop sets insertion depth
- front spring latch snaps into a host-side latch window
- technician depresses the latch to remove the cartridge

This is simple, inspectable, and easy to prototype.

### Connection

Use a **rear blind-mate low-voltage connector zone**.

Two acceptable prototype approaches:

1. spring contacts / pogo pins on the host side mating with pads on the cartridge
2. short blind-mate board-edge or mezzanine-style connector if alignment is good enough

For the first prototype, the safest approach is usually pogo pins or spring contacts because they tolerate more misalignment.

## Why this is recommended

- no loose cable to unplug on every swap
- keeps service action front-oriented
- allows host wiring to stay fixed
- gives a path to per-slot power and low-speed data

## What the CAD file includes

- host slot shell reference
- host latch window
- host rear connector block and contact region
- host rear guide-funnel reference
- cartridge latch spring and hook reference
- cartridge rear contact pad reference

## Key open questions

- should the latch be tool-less or tool-assisted?
- should insertion lock automatically or require a quarter-turn fastener?
- what exact connector family should be used?
- how many contacts are needed per slot?

## Recommended electrical split for prototype

Use the rear connector primarily for:

- low-voltage power to module electronics
- low-speed signal lines
- module presence detect

Avoid running the main PoE++ power directly through each module slot. Instead, convert PoE++ inside the host and distribute lower-voltage local power to each cartridge.
