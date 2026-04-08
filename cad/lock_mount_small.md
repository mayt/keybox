# Small Lock Mount Concept

## Goal

Provide a generic, adjustable lock-mount concept for one small compartment without committing yet to a specific lock vendor.

## Recommended ownership split

Keep the lock body and its bracket on the **fixed chassis side**, not on the removable door module.

Reason:

- simplifies wiring
- reduces weight on the removable module
- avoids reconnecting powered hardware during door replacement
- lets the door cartridge remain mostly mechanical

## Current CAD concept

`lock_mount_small.scad` models:

- a chassis-side bent bracket plate
- a generic lock-body envelope
- a strike receiver reference
- a latch-secure sensor-tab reference

## Integration idea

- door module carries the latch tab
- fixed chassis carries the lock body and strike/receiver zone
- secure-close sensing can be taken from lock bolt position or from a nearby switch on the fixed bracket

## What is still unknown

- exact lock type: solenoid latch, motorized cam, mini electric strike, or custom mechanism
- required force and duty cycle
- exact bolt throw
- unlock current peak under PoE++ power constraints
- anti-tamper geometry around the latch area

## Suggested next step

Choose one likely hardware family and then revise this file around:

- actual mounting hole pattern
- actual body size
- actual bolt throw
- actual strike geometry
