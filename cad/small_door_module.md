# Small Door Module Concept

## Goal

Make each small door a replaceable service unit so a failed door, hinge, magnet target, or latch-interface part can be swapped without rebuilding the whole front panel.

## Recommended architecture

Use a **front-load door cartridge**:

- one cartridge frame fits one `120 x 120 mm` opening
- one removable door leaf mounts to that frame
- hinge geometry stays with the cartridge
- latch target / strike reference stays in the cartridge zone
- closed-position magnet target stays on the door leaf

## Why this is better

- easier field replacement
- keeps alignment features tied to one module
- allows one spare part per opening type
- reduces rework on the main chassis if one door is damaged

## Replacement concept

1. open rear service access for the cabinet
2. disconnect lock/sensor subassembly if needed
3. remove captive screws or service screws holding the door cartridge
4. pull the full door cartridge out from the front or release it from the service side depending on final hardware design
5. install replacement module
6. run sensor and lock calibration test

## What the first CAD model includes

- cartridge frame
- front flange
- service-mount hole pattern
- hinge barrel references
- door leaf
- return flanges for stiffness
- latch tab reference
- magnet pocket reference

## What still needs design

- actual lock hardware mount
- real latch receiver geometry
- anti-tamper screw strategy
- captive-fastener detail
- sensor bracket locations
- cable routing if any sensing is mounted on the cartridge

## Suggested final serviceability principle

The main chassis should own:

- compartment walls
- wiring harness
- controller and lock driver electronics

The door module should own:

- door leaf
- hinge set
- alignment geometry
- magnet target
- latch-interface geometry where practical
