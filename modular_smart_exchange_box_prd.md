# Full Project Product Requirements Document (PRD)

## Modular Smart Key & Item Exchange Box System

**Document purpose**\
This document is intended to be shared with a manufacturer, prototype maker, and engineering partner to evaluate feasibility, quote a prototype build, and align on mechanical, electrical, firmware, and backend scope.

**Working product name**\
Modular Smart Exchange Box (MSEB)

**Revision**\
Draft v1.3

**Document scope**\
This is the **full project PRD**. It covers the long-term product direction, including the integrated device, device firmware, local software behavior, cloud/backend services, APIs, and future product-family variants.

**Related document**\
See `prototype_tabletop_device_prd.md` for the narrower prototype-device PRD focused on the first integrated tabletop hardware build. That prototype document intentionally excludes the cloud/backend scope.

---

# 1. Executive Summary

We want to build a **modular, unmanned smart box system** for sharing **keys and small physical items**. The product should use one common grid and enclosure design language so it can be configured into different box sizes and mounting styles without redesigning the core system.

Each mini-compartment should be able to report whether:

- the door is open or closed,
- the door is properly latched,
- something is stored inside,
- the lock or door mechanism is jammed.

The system should support:

- multiple mini-box sizes within one installation,
- a **single integrated smart cabinet architecture**,
- future form factors including **tabletop**, **wall mount**, and larger cabinets,
- remote unlock and state monitoring through API,
- Wi‑Fi and Ethernet,
- preferably **PoE++ (IEEE 802.3bt)**,
- optional NFC detection in each mini-box,
- optional clear compartment doors.

The product is conceptually similar to a smart key cabinet / smart locker, but with a stronger focus on:

- modular mixed-size compartment design,
- clear dimensional rules based on a base grid,
- accurate physical sensing,
- API-first operation,
- use cases beyond keys alone.

For **v1**, scope is intentionally narrower:

- one **small tabletop unit**,
- one integrated controller + screen + compartment chassis,
- **small compartments only**,
- no separate expansion unit effort in v1.

---

# 2. Product Goals

## 2.1 Primary goals

1. Enable unattended pickup and drop-off of keys and small items.
2. Support different compartment sizes in the same system.
3. Provide reliable physical truth of state, not just software assumptions.
4. Allow software integrations to remotely monitor and control access.
5. Make the hardware easy to package into multiple layouts such as 3×3, 4×3, 4×4, mixed-size grids, and different mounting formats.

## 2.2 Secondary goals

1. Minimize wiring complexity inside one chassis and preserve a path to larger future chassis variants.
2. Support enterprise deployment with LAN and **PoE++** where possible.
3. Provide an integrated screen and QR-based guidance for user interactions.
4. Allow future support for asset identification using NFC/RFID tags.

## 2.3 Non-goals for v1

1. Not intended to be a full parcel locker for courier workflows.
2. Not required to physically pull doors shut in v1.
3. Not required to include battery backup in v1.
4. Not required to support outdoor weather exposure in v1 unless separately specified.
5. Not required to build wall-mount or mixed-size production variants in v1.

---

# 3. Product Family And Scope

## 3.1 Product family concept

The product family should use one **base front-grid geometry** and one **sensor + lock architecture** so the same design language can support different compartment sizes and enclosure formats.

### Planned family directions

1. **Tabletop unit**
2. **Wall-mount unit**
3. **Larger floor or cabinet unit**

### Shared characteristics across the family

- integrated controller
- integrated touchscreen
- integrated QR scanning
- individually lockable compartments
- per-compartment door, latch, occupancy, and jam state reporting
- LAN and Wi‑Fi
- shared API model and event model

## 3.2 V1 product scope

V1 is intentionally limited to a **small tabletop product**.

### V1 definition

- one integrated enclosure
- one touchscreen
- one QR scanning method
- **3 × 3 grid of small compartments**
- **9 total compartments**
- no medium compartments in the first prototype build
- no large compartments in the first prototype build
- no separate expansion unit
- no inter-cabinet bus in v1

### V1 target envelope

- **overall width:** 430-480 mm
- **overall height:** 520-620 mm
- **overall depth:** 230-280 mm
- **target total weight:** under 18 kg before packaging

### V1 main use cases

- pickup of keys, access cards, and small item envelopes
- drop-off of keys, access cards, and small item envelopes
- remote unlock and remote state verification
- local user guidance for door closure and exception handling

### 3.2.1 Product mockups

#### Mockup A: front view

```text
V1 TABLETOP UNIT - FRONT VIEW

Overall target: 430-480 W x 520-620 H x 230-280 D mm

+---------------------------------------+
|             7-10 in screen            |
|       QR camera / scanner nearby      |
+---------------------------------------+
|   S01   |   S02   |   S03             |
+---------+---------+-------------------+
|   S04   |   S05   |   S06             |
+---------+---------+-------------------+
|   S07   |   S08   |   S09             |
+---------------------------------------+

Each small door:
- 120 W x 120 H mm front opening
- lock + door sensor + latch sensor + occupancy sensing
```

#### Mockup B: perspective concept

```text
V1 TABLETOP UNIT - PERSPECTIVE CONCEPT

             ____________________________
            /                           /|
           /      touchscreen          / |
          /___________________________/  |
          |   S01 | S02 | S03        |  |
          |-------+-----+------------|  |
          |   S04 | S05 | S06        |  |
          |-------+-----+------------|  |
          |   S07 | S08 | S09        |  /
          |__________________________| /
          |__________________________|/

Intent:
- screen above compartments
- compact countertop footprint
- front service and user interaction
```

#### Mockup C: side view

```text
V1 TABLETOP UNIT - SIDE VIEW

         front
           |
           v

      +-------------------+
      | screen zone       |
      |                   |
      +-------------------+
      | compartment zone  |  height: 520-620 mm target
      |                   |
      |                   |
      +-------------------+
      | base / feet       |
      +-------------------+
      <---- 230-280 mm --->

Depth target keeps the unit tabletop-friendly while leaving room for:
- lock hardware
- door swing
- sensors
- controller and power hardware
```

## 3.3 Future product scope after v1

After the tabletop v1 is proven, the same base grid should support:

- mixed S/M/L compartment layouts
- wall-mount chassis
- larger installations with more doors in one cabinet

These are part of the product family direction, but not the current v1 prototype scope.

---

# 4. User Types and Usage Scenarios

## 4.1 Operator / Admin

Uses web app or custom app to:

- assign a compartment,
- remotely unlock a compartment,
- check whether a door is open,
- check whether something is inside,
- disable a faulty compartment,
- review logs and events.

## 4.2 End User

Uses the physical console unit to:

- scan QR code,
- retrieve a key or item,
- deposit a key or item,
- confirm a task is complete.

## 4.3 Integrator / Customer App Developer

Uses the API to:

- create access sessions,
- remotely open boxes,
- query state,
- receive events via webhook,
- build a branded user experience.

---

# 5. System Overview

## 5.1 High-level system diagram

```text
                +--------------------------------+
                |       Cloud Backend / API      |
                | - auth                         |
                | - audit log                    |
                | - webhook delivery             |
                | - fleet / device management    |
                +---------------+----------------+
                                |
                        Ethernet / Wi-Fi
                                |
                +---------------v----------------+
                |   Integrated Smart Box Unit    |
                | - touchscreen                  |
                | - QR camera / scanner          |
                | - controller                   |
                | - LAN / Wi-Fi                  |
                | - local logs / cache           |
                | - 9 local compartments in v1   |
                +---------------+----------------+
                                |
                 +--------------+--------------+
                 |              |              |
              +--v--+        +--v--+        +--v--+
              | S01 |  ...   | S05 |  ...   | S09 |
              +-----+        +-----+        +-----+
```

## 5.2 Local hardware architecture

```text
+------------------------------------------------------------------+
| Integrated Smart Box Unit                                        |
|                                                                  |
|  [7-10 in touch display]                                         |
|  [QR camera / scanner]                                           |
|          |                                                       |
|  +-------v---------------------------+                           |
|  | Main controller / compute board   |                           |
|  | - UI app                          |                           |
|  | - API client                      |                           |
|  | - local event log                 |                           |
|  | - state machine                   |                           |
|  +-------+---------------+-----------+                           |
|          |               |                                       |
|      +---v---+       +---v----+                                  |
|      | Wi-Fi |       | Ethernet|                                 |
|      +-------+       +--------+                                  |
|          |                                                   DC  |
|  +-------v----------------------------------------------------+  |
|  | Local I/O + power distribution                            |  |
|  +-------+---------+---------+---------+---------+---------+-+  |
|          |         |         |         |         |         |    |
|        [S01]     [S02]     [S03]     [S04]     [S05]    ...     |
|          |         |         |         |         |               |
|      lock + sensors per compartment                           |
+------------------------------------------------------------------+
```

## 5.3 Single compartment architecture

```text
+-----------------------------------------------------------+
| Single Compartment                                         |
|                                                           |
|  +---------------- Door panel ---------------------------+ |
|  |                                                      | |
|  +------------------------------------------------------+ |
|      |                    |                    |          |
|      |                    |                    |          |
|      v                    v                    v          |
|  Door position       Latch / bolt          LED status     |
|  sensor              position sensor       indicator      |
|                                                           |
|  Lock actuator  <---- command + current feedback ---->    |
|                                                           |
|  Occupancy sensing zone                                   |
|  - top-down ToF / optical                                 |
|  - optional floor force sensor                            |
|                                                           |
|  Optional NFC antenna area                                |
+-------------------------+---------------------------------+
                          |
                          v
                 Local controller input/output
```

## 5.4 Product family form-factor diagram

```text
COMMON DESIGN LANGUAGE

Base cell: 120 W x 120 H mm
Depth target: 180 mm nominal internal module depth

1) TABLETOP UNIT                     2) WALL-MOUNT UNIT

+----------------------+             +----------------------+
| Screen               |             | Screen               |
| + 3x3 or 4x3 grid    |             | + 4x3 or 4x4 grid    |
+----------------------+             +----------------------+
Depth: 230-280 mm                   Depth: 180-240 mm

3) LARGER CABINET UNIT

+------------------------------+
| Screen + larger mixed grid   |
| S / M / L in one enclosure   |
+------------------------------+

V1 SCOPE: tabletop, 3x3, small compartments only
```

---

# 6. Physical and Mechanical Requirements

## 6.1 Form factor philosophy

The product should use a **base grid cabinet architecture** rather than separate product lines for each size. One front-grid rule should support small, medium, and large compartment layouts, and should also support future tabletop and wall-mount packaging.

For v1, only the **small tabletop integrated unit** is in scope for prototype build.

## 6.2 Supported layouts

The overall architecture should support at minimum:

- 3 × 3 layout
- 4 × 3 layout
- 4 × 4 layout
- mixed-size layout
- tabletop packaging
- wall-mount packaging

### Example layouts

#### 3×3 all-small

```text
+---+---+---+
| S | S | S |
+---+---+---+
| S | S | S |
+---+---+---+
| S | S | S |
+---+---+---+
```

#### 4×3 mixed sizes (future product family)

```text
+---+---+-------+---+
| S | S |   M1  | M1 |
+---+---+-------+---+
| S | S |   M1  | M1 |
+---+---+-------+---+
| S | S |   S   | S  |
+---+---+-------+---+
```

**Note:** M1 represents a medium compartment spanning multiple grid cells (2 × 2). The mechanical design should support multi-cell doors and shared internal volume across adjacent cells in future variants.

#### v1 tabletop front view

```text
OVERALL TARGET: 430-480 W x 520-620 H x 230-280 D mm

+-------------------------------+
|        7-10 in screen         |
+-------------------------------+
|  S01  |  S02  |  S03          |
+-------+-------+---------------+
|  S04  |  S05  |  S06          |
+-------+-------+---------------+
|  S07  |  S08  |  S09          |
+-------------------------------+

3 columns x 3 rows = 9 small compartments
```

## 6.3 Compartment size classes

The product family should use a **base grid unit** so larger compartments can be created by combining multiple cells.

## 6.3.1 Base grid unit

**Recommended external cell size (front opening):**

- **Width:** 120 mm
- **Height:** 120 mm

**Recommended nominal cell depth:**

- **Depth:** 180 mm

This creates a modular front grid where larger compartments can be defined as multiples of 120 mm × 120 mm.

### V1 application of the base grid

- v1 uses **9 small cells only**
- v1 uses a **3 × 3 compartment matrix**
- v1 keeps the same 120 × 120 mm front opening rule so future M and L doors can be derived without changing the base geometry

### Recommended structural assumptions

- sheet metal wall thickness: **1.0–1.2 mm steel**
- inner divider thickness: **1.0 mm steel**
- door/frame clearance per side: **1.5–2.0 mm**
- usable internal depth after door/lock/sensor allowance: **150–160 mm target**
- front frame flatness across one door opening: **<= 0.8 mm**
- compartment-to-compartment dimensional tolerance at the front grid: **+/- 0.5 mm target**

## 6.3.2 Standard compartment sizes

### Small (S) = 1 × 1 cell

**Use cases**

- key sets
- access cards
- fobs
- envelopes

**Recommended external opening size**

- **120 W × 120 H mm**

**Recommended internal clear size target**

- **100 W × 100 H × 150 D mm**

This size should comfortably fit:

- 1–3 key rings
- small wallet-sized items
- access card packets

### Medium (M1) = 2 × 2 cells

**Use cases**

- phone
- wallet
- small pouch
- folded documents

**Recommended external opening size**

- **240 W × 240 H mm**

**Recommended internal clear size target**

- **220 W × 220 H × 150 D mm**

This size should comfortably fit:

- smartphone
- passport wallet
- charger pouch
- medium accessory case

### Large (L1) = 2 × 3 cells

**Use cases**

- larger pouches
- equipment handoff
- multi-key bundles
- compact tools or devices

**Recommended external opening size**

- **240 W × 360 H mm**

**Recommended internal clear size target**

- **220 W × 340 H × 150 D mm**

This size should comfortably fit:

- tablet-sized pouch
- handheld equipment
- bundled access kits

## 6.3.3 Grid rule for mixed compartments

All compartments should be defined as multiples of the base cell:

- **1 × 1** = Small
- **2 × 2** = Medium
- **2 × 3** = Large
- future variants may include **1 × 2**, **2 × 1**, **3 × 2**, etc.

This lets the manufacturer build one front frame system and vary the installed door and divider kit.

## 6.3.4 Recommended prototype cabinet sizes

### V1 tabletop prototype

- grid: **3 columns × 3 rows**
- front opening area: **360 W × 360 H mm**
- screen zone: **360 W × 110-150 H mm**
- recommended cabinet outer size target: **430-480 W × 520-620 H × 230-280 D mm**
- recommended target footprint on table: **<= 0.14 m2**
- recommended center-of-mass bias: lower half of cabinet

### Future wall-mount prototype

- grid: **4 columns × 3 rows**
- front opening area: **480 W × 360 H mm**
- recommended cabinet outer size target: **560-650 W × 520-700 H × 180-240 D mm**

### Future mixed-size cabinet prototype

- grid: **4 columns × 4 rows** or similar mixed layout
- compartment mix: **S / M / L**
- recommended cabinet outer size target: **600-820 W × 650-1100 H × 220-320 D mm**

These values are intended for prototype quoting and can be adjusted by the manufacturer if needed for lock, hinge, cable routing, or service access.

## 6.3.5 Dimensional diagram

```text
BASE CELL

External face: 120 W × 120 H mm
Depth:         180 mm nominal

+-----------120-----------+
|                         |
|         1 × 1           | 120
|           S             |
|                         |
+-------------------------+
Depth = 180
```

```text
MEDIUM (M1) = 2 × 2 CELLS

+-----------240-----------+
|                         |
|                         |
|           M1            | 240
|                         |
|                         |
+-------------------------+
Depth = 180
```

```text
LARGE (L1) = 2 × 3 CELLS

+-----------240-----------+
|                         |
|                         |
|                         |
|           L1            | 360
|                         |
|                         |
+-------------------------+
Depth = 180
```

## 6.3.6 Grid diagram with size mapping

```text
BASE GRID RULE

+-----+-----+-----+-----+
|  S  |  S  |  M  |  M  |
+-----+-----+-----+-----+
|  S  |  S  |  M  |  M  |
+-----+-----+-----+-----+
|  S  |  S  |  L  |  L  |
+-----+-----+-----+-----+
|  S  |  S  |  L  |  L  |
+-----+-----+-----+-----+
|     1x1   |   2x2   |<-- L may continue below in taller layouts

S = 1 x 1 cell
M = 2 x 2 cells
L = 2 x 3 cells
```

## 6.3.7 Manufacturer request

Please evaluate and comment on:

- whether **120 × 120 mm** is the right base cell,
- whether **180 mm depth** is sufficient once lock and sensors are installed,
- whether the proposed **internal clearances** are realistic,
- whether a different standard cell such as **100 × 100 mm** or **125 × 125 mm** would reduce cost or improve manufacturability.

## 6.4 Door design

Each door shall meet the following requirements.

### 6.4.1 Door geometry

- door type: **side-hinged, outward opening**
- preferred opening angle: **95-110 degrees**
- minimum guaranteed opening angle: **90 degrees**
- one door per compartment opening
- no sliding-door concept in v1

### 6.4.2 Door construction

- preferred outer material for v1: **powder-coated steel**
- preferred steel thickness: **1.0-1.2 mm**
- door perimeter return flange preferred for stiffness and alignment
- outer edges should be deburred or folded; no exposed sharp cut edges on user-facing surfaces

### 6.4.3 Door fit and closure

- door/frame gap target: **1.5-2.0 mm per side**
- maximum visible misalignment at closed position: **<= 1.0 mm** relative to frame
- latch engagement depth target: **>= 6 mm**
- closing force at latch engagement target: **<= 35 N** for user push-close action
- user should be able to close the door with one hand without needing to lift or align it manually

### 6.4.4 Hinge and cycle life

- hinge shall support **>= 50,000 open-close cycles** target for prototype design intent
- hinge pin shall not be removable from the exterior when the cabinet is closed
- hinge arrangement should not allow the closed door to be lifted free from the outside

### 6.4.5 Safety and usability

- avoid obvious finger pinch points near the latch edge and hinge edge where practical
- door should remain stable when released from 30-60 degrees open; uncontrolled slam should be avoided
- optional soft-close damping is acceptable but not required in v1

### 6.4.6 Clear door option

Future variants may offer a clear insert or clear full door.

### Door material options

1. Powder-coated steel
2. Clear polycarbonate window or full clear door

### Clear door option requirements

- impact resistant,
- scratch resistant coating preferred,
- tamper-resistant mounting,
- not easily removable from outside.

### 6.4.7 Door state model

The mechanical and sensing design shall support these distinct states:

1. **OPEN**: door edge is away from frame beyond the closed threshold
2. **CLOSED_UNLATCHED**: door is touching frame but latch/bolt is not secure
3. **CLOSED_LATCHED**: door is fully seated and latch is engaged
4. **LOCKED**: lock actuator has secured the latched door
5. **FAULT**: jam, misalignment, or sensor disagreement prevents a valid state

### 6.4.8 Door cross-section diagram

```text
SIDE VIEW OF ONE SMALL COMPARTMENT

 open direction -->

   door panel
   +-----+
   |     |\
   |     | \        hinge side
   +-----+  \____
      |         \____________________
      |                              |
      |<-- Hall/reed closed sensor ->|
      |                              |
      +---- latch/bolt enters ----> [strike]

Required sensing points:
- door closed position
- latch / bolt engaged position
- lock actuation result
```

## 6.5 Serviceability

The design should make it easy to replace:

- one lock,
- one sensor,
- one door,
- one local module controller, without replacing the full cabinet.

---

# 7. Sensor Requirements

## 7.1 Door open/closed detection

Each mini-box must detect whether the door is physically open or closed.

### Required states

- OPEN
- CLOSED

### Preferred method

- magnetic Hall sensor or reed sensor with fixed magnet target on the door

### Quantitative requirements

- report **OPEN** when the door edge is **>= 15 mm** away from the closed reference position
- report **CLOSED-CANDIDATE** when the door edge is within **<= 4 mm** of the closed reference position
- sensing response time target: **<= 100 ms** after movement settles
- false-transition rate target: **< 1 per 10,000 door cycles** after debounce tuning

### Preferred v1 implementation

- one Hall sensor on the frame side
- one magnet fixed in the door
- debounce time: **50-150 ms configurable**

## 7.2 Door fully latched detection

Door being merely “touching the frame” is not enough. The system should detect whether the door is actually secure.

### Required states

- LATCHED
- NOT LATCHED / AJAR

### Preferred method

- separate latch switch,
- latch position microswitch,
- or lock bolt position feedback.

### Quantitative requirements

- system shall distinguish **closed-but-not-secure** from **latched**
- latch-secure signal shall only assert when latch or bolt has reached **>= 90 percent** of intended travel
- state update target: **<= 150 ms** after latch movement completes
- if the door closed signal is true but latch-secure is false for more than **2 seconds**, compartment shall enter **AJAR** state

## 7.3 Occupancy detection

Each mini-box must report whether something is inside.

### Required states

- EMPTY
- OCCUPIED
- UNKNOWN / SENSOR ERROR

### Strong recommendation

Use a combination of methods depending on size:

- **Small compartments:** top-down ToF or optical presence plus optional force sensor
- **Medium compartments:** ToF plus optional force sensor
- **Large compartments:** ToF and/or force sensing across a larger floor area

### Important requirement

Occupancy detection must be independent from the software reservation state. The system must know physical truth even if a user closes a door without removing or depositing an item correctly.

### Quantitative requirements

- required reported states: **EMPTY**, **OCCUPIED**, **UNKNOWN**
- occupancy result shall settle within **<= 1.0 s** after the door reaches closed state
- target minimum detectable item envelope for v1 small compartment: **20 W × 20 H × 5 D mm**
- target minimum detectable item mass for optional force sensor path: **10 g**, preferred **5 g**
- target occupancy detection accuracy after calibration: **>= 98 percent** for the validated v1 item set

### Preferred v1 small-compartment sensor stack

1. **Primary:** one short-range top-down ToF or optical presence sensor mounted near the compartment ceiling
2. **Optional secondary:** one low-profile force sensor or load sensor under the compartment floor
3. **Fusion rule:** report `OCCUPIED` if either validated sensor indicates item presence after door closure and debounce window

### V1 small-compartment validation item set

- single metal key on ring
- 3-key ring bundle
- access card pack
- slim envelope
- small key fob

The prototype must be tested against this item set and the final sensor choice should be justified against it.

## 7.4 Jam detection

The system must detect jam or actuation failure.

### Jam examples

- unlock command sent but latch does not release,
- door tries to close but something blocks it,
- lock bolt does not reach target position,
- door is forced or misaligned.

### Detection methods

- actuator current monitoring,
- stall current threshold,
- timeout between unlock and sensor response,
- mismatch between lock state and door state.

### Quantitative requirements

- unlock failure timeout target: **<= 1.5 s** from command to expected lock state transition
- lock failure timeout target: **<= 1.5 s** from command to expected lock state transition
- if commanded unlock completes but door remains closed for **> 10 s**, system should log an `unlock-no-open` event rather than immediate jam
- if commanded lock cannot achieve a secure state within **2 s**, system shall report `lock-fault`
- jam or actuation fault shall mark the compartment unavailable until cleared by software or service action

## 7.5 Optional NFC detection

Each compartment may optionally include NFC detection.

### Use cases

- identify a specific key ring,
- identify a tagged asset,
- verify expected item is present.

### Requirement

If implemented, NFC should be per-compartment and not only shared at the console.

---

# 8. Locking and Access Mechanism

## 8.1 Core requirements

Each mini-box must support:

- electronic unlock,
- secure lock when closed,
- lock state reporting,
- jam/error reporting.

## 8.2 Required commands

- Unlock compartment
- Lock compartment
- Read lock state
- Read error state

## 8.3 Remote close vs remote lock

### Remote unlock

Required.

### Remote lock

Required, only if the door is already closed and aligned.

### Remote physical close

Not required for v1. If the manufacturer wants to propose an auto-closing mechanism, it should be treated as an optional upgrade due to added cost and complexity.

## 8.4 LED guidance

Each mini-compartment should ideally include an LED indicator to show:

- target compartment,
- ready to open,
- needs closure,
- fault.

---

# 9. Console UX Requirements

## 9.1 Touchscreen

Recommended size: 7–10 inch.

## 9.2 Authentication inputs

The console version should support:

- QR code scan as primary,
- optional PIN entry,
- optional NFC tap.

## 9.3 Pickup flow diagram

```text
[User arrives]
      |
      v
[Scan QR code]
      |
      v
[System validates token]
      |
      v
[Correct compartment LED lights]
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
      +--> if occupancy mismatch -> [flag exception]
```

## 9.4 Drop-off flow diagram

```text
[User arrives]
      |
      v
[Scan QR / auth]
      |
      v
[System allocates box]
      |
      v
[LED indicates selected box]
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
      +--> if empty -> [prompt user item missing]
      |
      +--> if not closed -> [prompt user close door]
```

## 9.5 Error handling UI

The screen should clearly show:

- which box opened,
- which box still needs closing,
- whether the action completed,
- if an operator needs assistance.

---

# 10. Electrical and Connectivity Requirements

## 10.1 Network connectivity

Required:

- Wi‑Fi
- Ethernet

Preferred:

- automatic fallback between LAN and Wi‑Fi

Optional future:

- LTE backup

## 10.2 Power

Preferred options:

- **PoE++ (IEEE 802.3bt)** as the preferred primary power mode for the integrated unit
- separate DC power input only as a fallback if full-system power exceeds practical PoE++ limits

## 10.3 Power architecture options

### Option A: PoE++ single-cable power and data to one integrated unit

Preferred for v1 if the power budget is proven sufficient.

### Option B: 24 V DC adapter plus Ethernet

Fallback if PoE++ budget is uncertain or insufficient.

### Option C: 24 V DC adapter plus Wi‑Fi / Ethernet

Secondary fallback if installation simplicity matters less than power margin.

## 10.4 Connectivity diagram

```text
                 [ Router / Switch ]
                    |         |
                 Ethernet    WiFi
                    |         ))))
                    |         ))))
                +----v---------------+
                | Integrated Unit     |
                | LAN + WiFi client   |
                | screen + controller |
                | local compartments  |
                +---------------------+
```

## 10.5 V1 power budget targets

- idle electronics target: **<= 15 W**
- screen on + controller + network target: **<= 25 W**
- one lock actuation event target incremental load: manufacturer to specify
- worst-case simultaneous unlock behavior should be explicitly defined; v1 may limit unlocks to **one compartment at a time**

The manufacturer should provide:

- estimated idle power
- estimated peak unlock power
- feasibility of **IEEE 802.3bt PoE++**
- recommended external DC supply only if **PoE++** is not sufficient

## 10.6 Internal communication

Within one integrated chassis, the manufacturer should propose a robust local approach for lock drivers and sensor I/O. Acceptable approaches include:

- GPIO expander architecture,
- local I2C/SPI plus driver boards,
- CAN or RS485 if the internal architecture benefits from it.

Priorities:

- noise tolerance,
- reliability,
- serviceability,
- easy addressing of compartment IDs.

---

# 11. Software, Firmware, and Cloud Requirements

## 11.1 Device firmware

The device firmware should:

- control locks,
- read sensors,
- debounce inputs,
- detect faults,
- sync with backend,
- locally cache state during short network outages,
- support OTA updates.

## 11.2 Cloud/backend

Backend should support:

- device registration,
- auth,
- compartment assignment,
- access token generation,
- audit logs,
- health monitoring,
- webhook delivery,
- command routing to devices,
- device presence tracking,
- message acknowledgement and timeout handling.

## 11.3 Local resilience

If network drops temporarily, the system should:

- retain current safe state,
- preserve local logs,
- retry sync when connection returns.

## 11.4 Recommended communications model

The system should treat **app/cloud API** and **cloud/device transport** as separate layers.

### Interface map

```text
INTERFACE 1: CLOUD PUBLIC API
Used by:
- mobile apps
- admin web apps
- partner backends

Protocol:
- HTTPS REST

Purpose:
- authenticate users
- list devices and compartments
- create commands
- read command status
- issue QR/access tokens


INTERFACE 2: CLOUD EVENT API
Used by:
- partner backends
- customer servers

Protocol:
- HTTPS webhooks

Purpose:
- deliver async events from cloud to customer systems


INTERFACE 3: CLOUD-TO-DEVICE MESSAGE TRANSPORT
Used by:
- device firmware
- cloud device gateway

Protocol:
- MQTT over TLS

Purpose:
- deliver commands to devices
- receive acknowledgements
- receive state and events from devices


INTERFACE 4: LOCAL DEVICE API
Used by:
- phone app on same LAN
- local admin tools on same LAN

Protocol:
- local HTTPS API discovered by mDNS / DNS-SD

Purpose:
- optional same-network direct control and status reads
```

### Recommended split

1. **Cloud public API:** HTTPS REST for external apps and integrations
2. **Cloud event delivery:** webhooks for server-side customers; optional SSE or similar for dashboards
3. **Device transport:** outbound device-initiated persistent connection to the cloud, preferably **MQTT over TLS**
4. **Local access:** optional HTTPS API on the local network with discovery via **mDNS / DNS-SD**

### Why this split is recommended

- REST is simple and widely compatible for third-party app developers
- GraphQL is helpful for read-heavy aggregation, but is not a strong fit for direct device command delivery
- SQS-style polling is possible, but is not preferred as the primary device transport because it increases cloud lock-in, adds queue-management complexity, and is less natural for low-latency device commands and acknowledgements
- a lightweight persistent MQTT session is usually acceptable even when the box is mostly idle because keepalive traffic is small and the device can keep one outbound connection open without exposing inbound ports

## 11.5 Device-to-cloud transport requirements

The device shall initiate and maintain an outbound secure session to the cloud.

### Preferred method

- **MQTT over TLS** using device certificates or per-device credentials

### Why MQTT is preferred

- efficient when mostly idle
- good fit for command-and-response messaging
- supports device presence, retained state, QoS, and acknowledgements
- works well with no inbound ports on the device

### Fallback method

- HTTPS long-polling or periodic polling if MQTT is not possible in some customer environments

### Not preferred as primary transport

- direct SQS queue polling from devices

Reason:

- ties the product too tightly to one cloud vendor pattern
- less natural for LAN and hybrid deployments
- still requires waiting or polling behavior on the device side
- makes per-device request/response semantics harder to keep clean than MQTT topics and acknowledgements

## 11.6 Command and event flow requirements

The cloud must be able to send a command to a specific device, and the device must be able to confirm receipt and final execution state.

Minimum flow:

1. App calls cloud API
2. Cloud authorizes the request
3. Cloud publishes a command to the target device transport channel
4. Device acknowledges receipt
5. Device executes command locally
6. Device publishes result event and final state
7. Cloud persists the result and exposes it by API and webhook

### Command message requirements

- globally unique `command_id`
- target `device_id`
- target `compartment_id` if applicable
- command type such as `unlock`, `lock`, `sync`, `identify`, `reboot`, `ota_start`
- command creation time
- expiration time / TTL
- idempotency handling

### Result message requirements

- `command_id`
- acceptance state: `accepted` or `rejected`
- execution state: `succeeded`, `failed`, or `timed_out`
- error code if failed
- device timestamp
- latest relevant compartment state snapshot when applicable

---

# 12. API Requirements

## 12.1 API design principles

The product should be API-first so that a customer can build their own app on top of it.

### Recommended API strategy

- use **REST over HTTPS** as the primary external API
- use **webhooks** for server-to-server event delivery
- optionally add **GraphQL** later for dashboard and admin read use cases
- do **not** use GraphQL as the primary cloud-to-device transport

### Rationale

- REST is easier for partners, mobile apps, backend services, and manufacturer test tooling
- device control actions such as `unlock compartment` are command-style operations and are usually clearer as REST commands plus async status
- GraphQL is strongest for complex read aggregation, not for queued device command delivery

## 12.2 Interface boundaries

There are four distinct interfaces in the system, and they should not be confused with each other.

### Interface A: Cloud public API

Used by:

- mobile apps
- admin web apps
- customer backend systems
- partner integrations

Protocol:

- **REST over HTTPS**

Purpose:

- device and compartment reads
- user and admin actions
- command creation
- command status reads
- QR/access token issuance

### Interface B: Cloud event delivery API

Used by:

- customer backend systems
- partner backend systems

Protocol:

- **webhooks over HTTPS**

Purpose:

- async event delivery from cloud to customer systems
- state change notifications
- command result notifications

### Interface C: Cloud-device transport API

Used by:

- device firmware
- cloud device gateway / messaging service

Protocol:

- **MQTT over TLS**

Purpose:

- send cloud commands to devices
- send acknowledgements from devices to cloud
- send device state and events to cloud

This is **not** the partner-facing API.

### Interface D: Local device API

Used by:

- mobile app on the same LAN
- local admin or installer tools

Protocol:

- **local HTTPS API**, discovered via **mDNS / DNS-SD**

Purpose:

- optional same-LAN direct reads and commands when policy allows

This is **not** the default remote access path.

## 12.3 Required capabilities for Interface A: Cloud public API

1. List devices
2. Get device connectivity and health
3. List compartments for a device
4. Get compartment state
5. Create a command to unlock a compartment
6. Create a command to lock a compartment
7. Read occupancy
8. Read fault/jam state
9. Issue temporary access tokens / QR credentials
10. Receive webhook events
11. Read command execution status

## 12.4 Recommended endpoints for Interface A: Cloud public API

```text
GET    /devices
GET    /devices/{deviceId}
GET    /devices/{deviceId}/health
GET    /devices/{deviceId}/compartments
GET    /devices/{deviceId}/compartments/{cid}

POST   /devices/{deviceId}/commands
GET    /devices/{deviceId}/commands/{commandId}

POST   /access/qr
POST   /webhooks
```

### Example command creation pattern

```http
POST /devices/device-123/commands
Content-Type: application/json

{
  "type": "unlock_compartment",
  "compartment_id": "A-03",
  "expires_in_sec": 30,
  "idempotency_key": "1a9d1d43-1f2e-4e31-9b27-4fb7b0fdd9d0"
}
```

The cloud public API should respond immediately with a command record, and the final success/failure state should be delivered asynchronously through command status updates and events.

## 12.5 Interface C: Cloud-device transport

Preferred model: **device-initiated MQTT over TLS**.

### Topic pattern example

```text
devices/{deviceId}/commands
devices/{deviceId}/acks
devices/{deviceId}/events
devices/{deviceId}/state
```

### Messaging behavior

- cloud publishes commands to `devices/{deviceId}/commands`
- device publishes immediate receipt acknowledgement to `devices/{deviceId}/acks`
- device publishes result events to `devices/{deviceId}/events`
- device publishes latest state snapshot to `devices/{deviceId}/state`

This transport is only for **cloud <-> device messaging**. Customer mobile apps and partner services should not call MQTT topics directly.

### Connection behavior

- device maintains one outbound session to cloud while online
- keepalive interval should be configurable, for example **60-300 seconds**
- cloud should mark device offline if keepalive or heartbeats are missed beyond configured threshold
- no inbound port on the device should be required for cloud control

## 12.6 Optional GraphQL position

GraphQL may be added later for:

- admin dashboards
- fleet status views
- querying devices, compartments, recent events, and commands in one request

GraphQL is **not recommended** as the primary first implementation for:

- device command transport
- low-level device acknowledgements
- OTA control channel

If GraphQL is added later, it belongs on **Interface A: Cloud public API** for read aggregation. It does not replace **Interface C: Cloud-device transport**.

## 12.7 Interface D: Local device API

The device should optionally support local access from a phone or app when both are on the same LAN.

### Discovery method

- **mDNS / Bonjour / DNS-SD** advertisement on the local network

### Example discovery payload / service naming intent

```text
Service type: _keybox._tcp.local
Instance: keybox-<device-id>
TXT fields: device_id, model, fw_version, local_api_port, site_name
```

### Local access model

- phone app discovers the device by mDNS on the same subnet
- phone app connects to the device's local HTTPS API
- local access should require either:
  - a cloud-issued short-lived token, or
  - an explicit local pairing flow initiated by an authorized admin

The local device API is only for **same-LAN direct access**. It is not the internet-facing API.

### Important constraints

- local discovery works only on the same LAN / broadcast domain
- local discovery should be configurable and disableable for security-sensitive deployments
- local API should not bypass authorization, auditing, or role checks

## 12.8 Which interface is used for which path

```text
PHONE APP (remote)             -> Interface A: Cloud public API
ADMIN WEB APP                  -> Interface A: Cloud public API
PARTNER SERVER                 -> Interface A: Cloud public API
PARTNER EVENT RECEIVER         -> Interface B: Cloud event delivery API
CLOUD DEVICE GATEWAY           -> Interface C: Cloud-device transport
DEVICE FIRMWARE                -> Interface C: Cloud-device transport
PHONE APP ON SAME LAN          -> Interface D: Local device API
LOCAL INSTALLER TOOL ON LAN    -> Interface D: Local device API
```

## 12.9 Cloud vs local command routing behavior

If a mobile app wants to open a compartment, the system may work in either of two modes:

### Mode A: Cloud-routed

1. phone app calls **Interface A: Cloud public API**
2. cloud sends command to device over **Interface C: Cloud-device transport**
3. device executes command
4. cloud returns command status to app

Best for:

- remote access
- normal enterprise operation
- full auditability with centralized policy

### Mode B: Local-routed

1. phone app discovers device over mDNS
2. phone app authenticates to **Interface D: Local device API**
3. device executes command locally
4. device syncs command result back to cloud when online

Best for:

- same-LAN user experiences
- lower local latency
- degraded-cloud or intermittent-WAN situations

### Recommended default

Use **cloud-routed control** as the default product behavior.

Allow **local-routed control** only when explicitly enabled by deployment policy.

## 12.10 Example compartment state model

```json
{
  "compartment_id": "A-03",
  "size": "small",
  "door_state": "closed",
  "latch_state": "latched",
  "lock_state": "locked",
  "occupancy_state": "occupied",
  "jam_state": false,
  "nfc_tag": "optional-tag-id",
  "last_updated_at": "2026-04-07T12:00:00Z"
}
```

## 12.11 Example command status model

```json
{
  "command_id": "cmd_01HXYZ123456",
  "device_id": "device-123",
  "type": "unlock_compartment",
  "target_compartment_id": "A-03",
  "status": "succeeded",
  "accepted_at": "2026-04-07T12:00:01Z",
  "completed_at": "2026-04-07T12:00:02Z",
  "error_code": null
}
```

## 12.12 Required webhook events for Interface B: Cloud event delivery API

```text
compartment.unlocked
compartment.opened
compartment.closed
compartment.latched
compartment.occupied
compartment.emptied
compartment.jam_detected
command.accepted
command.succeeded
command.failed
device.offline
device.online
```

---

# 13. State Machine

## 13.1 Recommended compartment state model

```text
                 +----------------+
                 |    LOCKED      |
                 +--------+-------+
                          |
                     unlock cmd
                          |
                          v
                 +----------------+
                 |   UNLOCKED     |
                 +--------+-------+
                          |
                    door opens
                          |
                          v
                 +----------------+
                 |   OPEN         |
                 +--------+-------+
                          |
                   door closes
                          |
                          v
                 +----------------+
                 |   CLOSED       |
                 +--------+-------+
                          |
                 latch verified?
                  /            \
                yes             no
                /                \
               v                  v
     +----------------+   +----------------+
     | LOCKABLE       |   | AJAR / ERROR   |
     +--------+-------+   +--------+-------+
              |                    |
          auto lock             notify user
              |                    |
              v                    v
       +--------------+      +------------+
       |   LOCKED     |      | unresolved |
       +--------------+      +------------+
```

---

# 14. Fault Handling Requirements

## 14.1 Fault categories

### Compartment-level faults

- door left open,
- latch not engaged,
- lock jam,
- sensor failure,
- occupancy mismatch,
- NFC read error.

### Module-level faults

- power issue,
- internal I/O board fault,
- lock-driver board fault.

### System-level faults

- cloud disconnected,
- LAN disconnected,
- Wi‑Fi disconnected,
- OTA failure,
- storage/logging failure.

## 14.2 Fault responses

The system should:

- mark affected compartment unavailable,
- notify backend,
- keep unaffected compartments operational,
- show a local UI warning on the integrated screen.

---

# 15. Security Requirements

## 15.1 Device security

- unique per-device identity,
- encrypted communications,
- signed firmware updates preferred,
- no open inbound ports required for normal operation.

## 15.2 Operational security

- every open/close/unlock event logged,
- user and admin actions logged,
- temporary credentials expire automatically,
- role-based permissions for remote actions.

## 15.3 Local network security

- local HTTPS API, if enabled, must require authentication and encryption in transit
- local API access should support short-lived cloud-issued tokens or explicit local admin pairing
- mDNS advertisement should be configurable and disableable
- local commands must be logged the same way as cloud-routed commands
- local access must not require opening inbound ports from the public internet

---

# 16. Prototype Deliverables Requested from Manufacturer

We want the manufacturer / prototype maker to respond with:

## 16.1 Mechanical proposal

- enclosure concept,
- tabletop chassis concept,
- future wall-mount chassis concept,
- compartment size proposal,
- lock mechanism proposal,
- door sensor placement proposal,
- clear-door option proposal.

## 16.2 Electrical proposal

- controller board architecture,
- sensor wiring architecture,
- internal I/O architecture recommendation,
- power budget,
- PoE++ feasibility,
- per-compartment electronics approach.

## 16.3 Prototype scope proposal

Please provide quote options for:

### Prototype A: v1 build

- 1 integrated tabletop unit
- 9 small compartments
- screen
- Wi‑Fi + Ethernet
- door + latch + occupancy sensing
- remote unlock + state reporting

### Prototype B: future-family concept package

- tabletop + wall-mount industrial design direction
- mixed sizes (S / M / L) based on the same 120 × 120 mm base grid
- PoE++ feasibility test
- jam detection proposal

---

# 17. Questions for Manufacturer / Prototype Maker

1. What lock type do you recommend for long cycle life and jam detection?
2. What occupancy sensing combination would you recommend for small key compartments?
3. Is **PoE++** realistic as the primary power method for the full integrated v1 system?
4. What internal I/O and driver architecture do you recommend inside one integrated chassis?
5. What is the most serviceable way to replace one failed compartment lock?
6. Can clear doors be made tamper-resistant without significantly increasing cost?
7. Can one chassis support interchangeable S/M/L front modules?
8. What is the estimated minimum order quantity after prototype?

---

# 18. Suggested Prototype Priorities

## Phase 1: Feasibility prototype

Focus on proving:

- one reliable lock mechanism,
- door sensing,
- occupancy sensing,
- one screen-based flow,
- remote unlock API.

## Phase 2: Product-family prototype

Focus on proving:

- mixed-size compartments,
- wall-mount packaging,
- PoE++ / power distribution,
- jam detection reliability.

## Phase 3: Production design

Focus on:

- DFM,
- tooling,
- serviceability,
- certification path,
- cost reduction.

---

# 19. Summary of Must-Have Requirements

## Must-have

- Individually lockable mini-compartments
- Open/closed sensing per compartment
- Latched/not-latched sensing per compartment
- Occupied/empty sensing per compartment
- Remote unlock via API
- Wi‑Fi + Ethernet
- Integrated screen with QR-based user flow
- Small tabletop v1 product
- Mixed mini-box sizing
- Jam/error detection

## Nice-to-have

- Per-compartment NFC
- PoE++
- Clear doors
- remote lock verification enhancements
- offline cached operation

---

# 20. Appendix: Compact Design Summary Diagram

```text
PRODUCT FAMILY

  [Integrated Smart Box Unit]
   - screen
   - QR scan
   - CPU
   - LAN/WiFi
   - main power / PoE++
   - controls local compartments

  [Mini Compartments]
   - S / M / L sizes
   - lock
   - door sensor
   - latch sensor
   - occupancy sensor
   - optional NFC
   - optional clear door

  V1 NOW
   - tabletop
   - 3 x 3 grid
   - 9 small compartments
   - integrated screen

  LATER
   - wall-mount
   - mixed S / M / L
   - larger cabinet sizes
```
