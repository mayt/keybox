# Prototype Tabletop Device PRD

## Integrated Smart Keybox Tabletop Prototype

**Document purpose**\
This document defines the first prototype device only. It is intended for a manufacturer, prototype maker, and embedded/hardware engineering partner to quote and build the first integrated tabletop unit.

**Revision**\
Draft v0.1

**Scope boundary**\
This document is only for the **prototype tabletop device**. It does **not** define the cloud backend, external partner API, webhook platform, fleet management service, or production multi-device architecture.

---

# 1. Build At A Glance

## 1.1 What to build

Build one **tabletop cabinet prototype** with:

- one outer enclosure
- one tablet/display area at the top front
- **9 small front-facing mini-box drawers** below
- one rear backplate that the drawers mate into
- one front shroud/cabinet face that frames the drawer fronts
- per-drawer sensing and lock hardware
- **PoE++** as the preferred power starting point

This prototype is meant to prove the physical product architecture first, not the cloud platform.

## 1.2 In scope

- integrated tabletop enclosure
- 3 x 3 small-drawer layout
- 9 total mini boxes
- screen-based local UI
- QR-based local identification
- local controller and state logic
- communication between the Pi-class controller and all 9 mini boxes
- door, latch, occupancy, and jam sensing
- Ethernet and Wi-Fi on device
- PoE++ power input

---

# 2. Visual Summary

## 2.1 Full device 3D views

Start here. These views are the fastest way to understand the intended form.

### Front 3D view

![Full tabletop assembly front 3D CAD view](./cad/cadquery/full_tabletop_assembly.svg)

Look for:

- top tablet/display area
- front cabinet face / shroud
- 3 x 3 drawer arrangement
- shallower tabletop depth

### Alternate front / angle view

![Full tabletop assembly front iso CAD view](./cad/cadquery/full_tabletop_assembly_front_iso.svg)

Look for:

- drawer alignment across rows and columns
- relationship between the front shroud and the drawer fronts
- overall cabinet stance

### Side 3D view

![Full tabletop assembly side 3D CAD view](./cad/cadquery/full_tabletop_assembly_side_iso.svg)

Look for:

- tabletop depth
- drawer insertion direction
- rear backplate landing area
- tablet/display placement at the upper front of the cabinet

## 2.2 Mini-box drawer views

### Mini-box front 3D view

![Mini-box cartridge front 3D CAD view](./cad/cadquery/mini_box_cartridge.svg)

### Mini-box alternate / side 3D views

![Mini-box cartridge front iso CAD view](./cad/cadquery/mini_box_cartridge_front_iso.svg)

![Mini-box cartridge side iso CAD view](./cad/cadquery/mini_box_cartridge_side_iso.svg)

Look for:

- self-contained mini-box shell
- front door/cover
- drawer-like proportions
- rear interface area to the backplate

## 2.3 Orthographic CAD views

Use these after the 3D views if you want the flatter mechanical read.

### Full tabletop assembly

![Full tabletop assembly front CAD drawing](./cad/cadquery/full_tabletop_assembly_front_drawing.svg)

![Full tabletop assembly top CAD drawing](./cad/cadquery/full_tabletop_assembly_top_drawing.svg)

![Full tabletop assembly side CAD drawing](./cad/cadquery/full_tabletop_assembly_side_drawing.svg)

### Mini-box drawer

![Mini-box cartridge front CAD drawing](./cad/cadquery/mini_box_cartridge_front_drawing.svg)

![Mini-box cartridge top CAD drawing](./cad/cadquery/mini_box_cartridge_top_drawing.svg)

![Mini-box cartridge side CAD drawing](./cad/cadquery/mini_box_cartridge_side_drawing.svg)

---

# 3. Quick Spec

## 3.1 Product concept

The prototype is one integrated tabletop smart cabinet with:

- one tablet/display area in the upper front section
- nine front-facing drawer-style mini boxes below
- one host enclosure that provides the outer cabinet
- one front shroud that frames the drawer fronts
- one rear backplate / interface plate that the drawers seat into

## 3.2 Overall target dimensions

- overall width: **430-480 mm**
- overall height: **520-620 mm**
- overall depth: **180-220 mm** target for the current shallower concept
- tabletop footprint target: **<= 0.14 m2**
- target total unit weight: **<= 18 kg** before packaging

## 3.3 Layout definition

- 3 columns x 3 rows
- 9 total mini boxes
- all compartments are **small size only**
- one screen/tablet zone above the drawer grid

## 3.4 Mechanical intent

- each mini box should feel like a drawer inserted into a cabinet
- the front casing should visually finish the cabinet face
- the mini boxes should register cleanly when seated
- the rear backplate should act as the landing surface for power/signal mating

## 3.5 Controller and screen stack

For the prototype, assume a practical touchscreen stack like:

- **Hardware:** SBC such as Raspberry Pi, x86 mini PC, or ARM board plus touchscreen
- **OS:** Linux such as Ubuntu Core, Debian, Yocto, or Buildroot
- **Runtime:** Wayland or X11 with kiosk-style app launch if needed

The exact web-app/UI implementation is **not** the important prototype requirement here.

The important prototype requirement is:

- the controller must be able to communicate reliably with all 9 mini boxes
- the controller must be able to command lock/unlock and read sensor state per mini box
- the controller must be able to maintain per-compartment state locally

UI technology choice may be deferred. A web app running locally on the SBC is acceptable, but the web-app implementation itself is out of scope for this document.

---

# 4. Base Grid And Compartment Specification

## 4.1 Base grid

The prototype shall use the same base grid intended for the larger product family.

- base cell opening width: **120 mm**
- base cell opening height: **120 mm**
- nominal compartment depth: **180 mm**

## 4.2 Small compartment dimensions

### External opening

- **120 W x 120 H mm**

### Internal clear target

- **100 W x 100 H x 150 D mm**

### Intended item set

- single key ring
- 3-key bundle
- access card pack
- key fob
- slim envelope

## 4.3 Grid diagram

```text
+-----+-----+-----+
| S01 | S02 | S03 |
+-----+-----+-----+
| S04 | S05 | S06 |
+-----+-----+-----+
| S07 | S08 | S09 |
+-----+-----+-----+

Each cell = 120 W x 120 H mm opening
Depth = 180 mm nominal
```

## 4.4 Structural assumptions

- cabinet material: powder-coated steel preferred
- wall thickness: **1.0-1.2 mm steel**
- divider thickness: **1.0 mm steel**
- front frame flatness across one opening: **<= 0.8 mm**
- dimensional tolerance at front grid: **+/- 0.5 mm target**
- door/frame clearance per side: **1.5-2.0 mm**

## 4.5 Mini-box cartridge architecture requirement

The prototype should use a **host enclosure + mini-box cartridge** architecture.

That means:

- the larger tabletop unit is the host chassis
- each small compartment is its own preassembled mini box
- each mini box slides into one slot in the host enclosure
- each mini box includes its own door and lock mechanism
- each mini box should behave mechanically like a small drawer module

The host enclosure should provide:

- 9 front slot openings in a 3 x 3 layout
- a rear backplate or rear interface plate across the cartridge bay region
- cartridge guidance and support features
- a front casing / front shroud that frames the cartridge fronts and visually finishes the cabinet face
- power and signal distribution to the cartridge positions
- service access for installation and replacement

The mini-box cartridge should provide:

- its own shell
- its own door
- its own hinge geometry
- its own lock / latch mechanism
- its own sensor mounting locations
- a rear mating face that seats consistently against the host backplate or interface plate

### Required cartridge insertion concept

- cartridge inserts from the front of the host chassis
- technician plugs the mini box into the chassis connection point using **USB-C** or an equivalent compact serviceable connector
- after connection, the mini box slides rearward like a drawer until it seats against the rear stop or backplate interface
- cartridge is retained by a front-accessible latch or similar simple service retention feature
- the front of the cartridge must register cleanly inside the host front casing when fully seated

### Preferred cabinet-front behavior

- the outer front casing should act like the finished cabinet face around the drawer fronts
- when cartridges are fully seated, the front casing should reduce visible perimeter gaps
- the cartridge fronts should appear aligned and intentionally framed, not loosely inserted
- the front casing may overlap the cartridge perimeter slightly to improve the visual seal and finished appearance

### Required cartridge connection concept

- host chassis must provide low-voltage power and signal distribution to each slot
- each mini box must connect to the chassis interface board through **USB-C** or a similarly compact serviceable connector
- the connection method must support a simple `plug in -> slide into place -> latch` workflow
- connector choice must prioritize serviceability, repeatable mating, and simple replacement over elegance

For this prototype, the intended service workflow is explicitly:

1. align mini box at the front opening
2. plug in the USB-C connection
3. slide the mini box rearward into place
4. latch the mini box in the seated position

This approach is preferred because it makes each compartment a replaceable tested subassembly rather than a door-only service module.

---

# 5. Power And Networking

## 5.1 Starting power architecture

The prototype shall start with **PoE++ (IEEE 802.3bt)** as the primary power architecture.

This is a hard prototype requirement, not a nice-to-have.

## 5.2 Power requirements

- one external network/power connection should be sufficient for normal installation if PoE++ budget allows
- device shall support power from **PoE++** as the primary design target
- device may include an engineering fallback DC input during prototype bring-up, but PoE++ remains the intended operating mode
- PoE++ power should be converted inside the host chassis and distributed to the mini-box cartridges as lower-voltage local power
- the rear backplate / interface plate is the preferred place to organize per-slot power and signal handoff to the cartridges

## 5.3 V1 power budget targets

- idle electronics target: **<= 15 W**
- screen + controller + network target: **<= 25 W**
- lock actuation peak: manufacturer to specify
- prototype may limit unlocks to **one compartment at a time**
- manufacturer must state whether the full design fits inside the intended PoE++ class and power budget

## 5.4 Power architecture diagram

```text
[PoE++ Switch / Injector]
          |
    Ethernet + power
          |
          v
+----------------------------+
| Integrated tabletop unit   |
| - PoE++ PD input           |
| - power conversion         |
| - controller               |
| - screen                   |
| - rear cartridge backplate |
| - 9 slot power / signal    |
+----------------------------+
```

## 5.5 Device networking

- Ethernet: required
- Wi-Fi: required
- local software should prefer Ethernet when connected
- Wi-Fi is mainly for installation flexibility and backup connectivity during prototype development

---

# 6. Local Device Architecture

## 6.1 Local hardware diagram

```text
+------------------------------------------------------------------+
| Integrated tabletop smart box                                    |
|                                                                  |
|  [7-10 in touch display]                                         |
|  [QR camera / scanner]                                           |
|          |                                                       |
|  +-------v---------------------------+                           |
|  | Raspberry Pi-class host controller|                           |
|  | - local UI / kiosk runtime        |                           |
|  | - cabinet-level state machine     |                           |
|  | - local event log                 |                           |
|  +-------+---------------+-----------+                           |
|          |               |                                       |
|      +---v---+       +---v----+                                  |
|      | Wi-Fi |       | Ethernet|                                 |
|      +-------+       +--------+                                  |
|                                                                  |
|  +------------------------------------------------------------+  |
|  | Chassis interface board                                  |  |
|  | - power distribution                                     |  |
|  | - USB-C slot connectors                                  |  |
|  | - communication bridge to host controller                |  |
|  +-------+---------+---------+---------+---------+---------+-+  |
|          |         |         |         |         |         |    |
|   [MB1 MCU]  [MB2 MCU]  [MB3 MCU]  [MB4 MCU]  [MB5 MCU]  ...    |
|   Arduino    Arduino    Arduino    Arduino    Arduino           |
|   Nano/eqv   Nano/eqv   Nano/eqv   Nano/eqv   Nano/eqv          |
|                                                                  |
+------------------------------------------------------------------+
```

Recommended prototype electronics split:

- **Host controller:** Raspberry Pi-class SBC in the main chassis
- **Per-slot board:** chassis interface board inside the cabinet
- **Per-mini-box controller:** Arduino Nano-class microcontroller or similar inside each mini box

### Prototype communication priority

For this prototype, the most important local electronics requirement is not the UI stack itself. It is the communication path between the main controller and the 9 mini boxes.

The Raspberry Pi-class host controller must be able to:

- identify each mini box uniquely
- command each mini box independently
- read door, latch, occupancy, and fault state from each mini box
- tolerate one mini box fault without losing the whole cabinet

Each mini box MCU must be able to:

- read its own local sensors
- understand its own local door / latch / occupancy / fault state
- control its own lock output as required
- report status through the chassis interface board back to the host controller

The required prototype communication chain is:

`mini box MCU -> USB-C connection -> chassis interface board -> Raspberry Pi-class host controller`

## 6.1.1 Prototype mechanical architecture

The prototype should be thought of as five mechanical layers:

1. outer enclosure shell
2. front casing / front shroud around the drawer faces
3. host slot and guidance structure
4. 9 insertable mini-box cartridges
5. rear backplate / internal service region for power, control, and wiring

This architecture is preferred because it separates:

- host structure
- finished cabinet face
- replaceable compartment modules
- service electronics and wiring

### Electronics architecture intent

- Raspberry Pi handles cabinet-level logic and touchscreen flow
- chassis interface board handles cabinet-side slot connections
- each mini box is a smart module, not just passive wiring and sensors

### Mechanical intent

- front view should read like a small drawer cabinet
- each mini-box should read like a drawer module sliding into the cabinet
- the rear backplate should act as the physical and electrical landing surface
- the front casing should visually finish and help seal the front perimeter around the mini boxes

## 6.2 Local software behavior

The prototype device firmware/software shall:

- control locks
- read all sensors
- debounce sensor inputs
- maintain per-compartment state
- drive the on-screen flow if a local UI is present
- store local logs
- expose local device diagnostics

The choice of React, plain HTML, or another UI implementation is secondary for the prototype. The controller-to-mini-box communication and local state handling are the primary requirements.

## 6.3 Cloud-independent prototype requirement

The prototype must be usable for local functional testing without depending on the cloud backend.

Minimum local test flows:

- identify a target compartment on screen
- unlock a compartment
- detect door open/close
- detect latch state
- detect occupancy state change
- show success or fault on screen

---

# 7. Door Requirements

## 7.1 Door type

- bottom-hinged
- opens downward
- one door per compartment
- no sliding doors in this prototype

## 7.2 Door geometry

- minimum guaranteed opening angle: **90 degrees**
- preferred opening angle: **90-110 degrees**
- no door should require manual lifting or alignment to close properly

## 7.3 Door fit and closure

- door/frame gap target: **1.5-2.0 mm per side**
- maximum visible misalignment at closed position: **<= 1.0 mm**
- latch engagement depth target: **>= 6 mm**
- closing force target at latch engagement: **<= 35 N**

## 7.4 Door construction

- preferred material: **powder-coated steel**
- preferred thickness: **1.0-1.2 mm**
- deburred or folded user-facing edges
- door return flange preferred for stiffness

## 7.5 Hinge and durability

- hinge target life: **>= 50,000 cycles**
- hinge pin should not be removable from outside when closed
- closed door should not be lift-removable from the outside

## 7.5.1 Replaceable mini-box requirement

The prototype should prefer a **replaceable mini-box cartridge** architecture.

Target approach:

- one mini-box cartridge per `120 x 120 mm` front opening
- cartridge includes the compartment shell, door, hinge geometry, and lock mechanism
- cartridge should be installable and removable without rebuilding the whole host chassis
- replacement should require only normal service access and simple hand tools

Preferred ownership split:

- host chassis owns screen area, controller, power distribution, front casing / shroud, slot structure, rear backplate / interface plate, and system wiring
- mini-box cartridge owns the compartment shell, door, lock/latch hardware, local sensor mounting features, and local microcontroller

### Preferred service behavior

- technician releases cartridge from the front or other normal service access point
- technician withdraws the full mini-box cartridge as one unit
- cartridge should unplug from the rear backplate / interface plate as part of the normal withdrawal motion
- the front casing should remain part of the host cabinet during cartridge replacement
- no routine rewiring should be required to swap one cartridge if the connector strategy is implemented correctly

## 7.6 Door state model

The physical and sensing design shall support these states:

1. `OPEN`
2. `CLOSED_UNLATCHED`
3. `CLOSED_LATCHED`
4. `LOCKED`
5. `FAULT`

---

# 8. Locking Requirements

## 8.1 Core behavior

Each compartment must support:

- electronic unlock
- secure lock when closed
- lock state reporting
- jam/error reporting

### Preferred prototype packaging

- each mini-box cartridge should contain its own lock body and latch mechanism
- each mini-box cartridge should contain its own small microcontroller
- host chassis should provide power and signal distribution to each slot position through a chassis interface board
- wiring strategy may use a USB-C connector or similarly simple serviceable connector between the mini box and chassis board

This split is preferred because it makes each mini box a true preassembled unit that can be tested before installation into the host enclosure.

## 8.2 Command set

- unlock compartment
- lock compartment
- read lock state
- read error state

## 8.3 Prototype operating rule

The prototype may restrict lock actuation to **one compartment at a time** to simplify power budgeting and fault handling.

---

# 9. Optional Sensor Package

This section describes optional but strongly recommended sensing options for the prototype. The exact sensing stack may be tuned during prototype development.

## 9.1 Optional door position sensing

### Purpose

Detect whether the door is open or in the closed position.

### Suggested implementation

- Hall sensor or reed sensor on frame
- magnet fixed on door

### Suggested targets

- report `OPEN` when door edge is **>= 15 mm** from closed reference
- report `CLOSED-CANDIDATE` when door edge is within **<= 4 mm** of closed reference
- sensing response time target: **<= 100 ms** after movement settles
- debounce target: **50-150 ms configurable**

## 9.2 Optional latch / secure-close sensing

### Purpose

Detect whether the door is actually secured, not merely touching the frame.

### Suggested implementation

- latch microswitch, or
- bolt position feedback, or
- equivalent secure-close feedback

### Suggested targets

- distinguish `closed-but-not-secure` from `latched`
- secure signal only valid at **>= 90 percent** of intended latch/bolt travel
- state update target: **<= 150 ms** after latch movement completes
- if door closed is true but latch-secure is false for **> 2 s**, mark compartment `AJAR`

## 9.3 Optional occupancy sensing

### Purpose

Detect whether something is physically inside the compartment.

### Suggested prototype stack

1. primary: short-range top-down ToF or optical presence sensor
2. optional secondary: force sensor or load sensor under compartment floor

### Suggested reported states

- `EMPTY`
- `OCCUPIED`
- `UNKNOWN`

### Suggested targets

- occupancy result shall settle within **<= 1.0 s** after door reaches closed state
- target minimum detectable item envelope: **20 W x 20 H x 5 D mm**
- target minimum detectable mass for optional floor sensor: **10 g**, preferred **5 g**
- target detection accuracy after calibration: **>= 98 percent** for the validation item set

### Validation item set

- single metal key on ring
- 3-key ring bundle
- access card pack
- slim envelope
- key fob

## 9.4 Optional jam / actuation fault detection

### Purpose

Detect lock, latch, or door mechanism faults.

### Suggested methods

- actuator current monitoring
- stall threshold
- mismatch between commanded state and sensed state
- timeout between command and expected state transition

### Suggested targets

- unlock failure timeout target: **<= 1.5 s**
- lock failure timeout target: **<= 1.5 s**
- if unlock completes but door remains closed for **> 10 s**, log `unlock-no-open`
- if commanded lock cannot achieve secure state within **2 s**, report `lock-fault`

---

# 10. Local User Interface Requirements

This section is intentionally lightweight. For this prototype, UI implementation detail is secondary to the cabinet mechanics, sensing, and controller-to-mini-box communication.

## 10.1 Screen

- integrated touchscreen
- target size: **7-10 in**
- implementation may be native, browser-based kiosk UI, or another practical prototype approach

## 10.2 Authentication at device

- QR code scan as the primary user identification method
- optional PIN entry is acceptable
- exact frontend framework is not specified by this PRD

## 10.3 Pickup flow

```text
[User arrives]
      |
      v
[Scan QR code]
      |
      v
[Local system validates input]
      |
      v
[Target compartment indicated]
      |
      v
[Compartment unlocks]
      |
      v
[User removes item]
      |
      v
[User closes door]
      |
      v
[System checks latch + occupancy]
      |
      +--> if OK -> [complete]
      |
      +--> if not closed -> [show close warning]
      |
      +--> if mismatch -> [show exception]
```

## 10.4 Drop-off flow

```text
[User arrives]
      |
      v
[Scan QR / local auth]
      |
      v
[System selects compartment]
      |
      v
[Compartment unlocks]
      |
      v
[User places item]
      |
      v
[User closes door]
      |
      v
[System checks occupancy + latch]
      |
      +--> if OK -> [complete]
      |
      +--> if empty -> [prompt item missing]
      |
      +--> if not closed -> [prompt close door]
```

## 10.5 Local fault display

The screen should clearly show:

- which compartment opened
- which compartment still needs closing
- whether the action completed
- whether a technician or operator is needed

---

# 11. Local Interfaces Only

## 11.1 Local device diagnostics interface

The prototype should expose a local service or engineering interface for:

- reading sensor states
- reading lock states
- reading fault codes
- viewing local logs
- running compartment test actions

## 11.2 Optional local LAN API

If a local API is provided during prototype phase:

- it should be HTTPS
- it may be discoverable by mDNS on the same LAN
- it should be treated as an engineering or local-control interface only
- it is not a replacement for the full project cloud API design

---

# 12. Prototype Acceptance Criteria

The prototype should be considered successful if it demonstrates all of the following:

1. powers reliably from **PoE++**
2. runs the screen, controller, and networking without unstable resets
3. unlocks and relocks a selected compartment on command
4. correctly detects door open/close state
5. correctly detects latched vs unlatched state
6. correctly detects occupied vs empty for the validation item set
7. correctly reports jam/fault states when induced
8. supports repeated local pickup and drop-off test flows
9. supports Ethernet and Wi-Fi connectivity on the device

---

# 13. Questions For Manufacturer / Prototype Maker

1. Can the full prototype operate within a realistic **PoE++ (IEEE 802.3bt)** power budget?
2. What lock type do you recommend for long cycle life and measurable jam detection?
3. What occupancy sensing approach is best for the listed small-item validation set?
4. What is the cleanest serviceable design for replacing a failed lock or sensor in one compartment?
5. What controller, I/O, and driver board architecture do you recommend for 9 doors in one chassis?
6. What are the likely mechanical risks with door alignment and repeated closure cycles at this size?

---

# 14. Summary Of Prototype Must-Haves

- integrated tabletop device
- 3 x 3 grid
- 9 small compartments
- integrated touchscreen
- QR-based local user flow
- PoE++ primary power design
- Ethernet + Wi-Fi on device
- per-compartment door sensing
- per-compartment latch sensing
- per-compartment occupancy sensing
- jam/fault detection
- local logs and local diagnostics
