# PRD for a Modular Smart Key and Item Exchange Box

## Context and reference research

Keycafe is a mature reference point for “unmanned key exchange” because it combines purpose-built hardware (“SmartBoxes”), a cloud management layer, and multiple user authentication options (codes, app, badge, QR) for real-world operational workflows. Keycafe describes its SmartBoxes as cloud-connected devices designed to provide key exchange and access technology across multiple industries, and notes that its service began with SmartBoxes installed at public locations and now also supports enterprise installations and branding/customization. citeturn1view0turn0search12

A particularly relevant design pattern from Keycafe is modularity through a “base station + expansion units” architecture. In Keycafe’s own documentation, the base station is the only unit at a location that communicates with the server and includes components such as an NFC scanner, touch screen, key bins, and a one-touch button; expansion units add capacity and communicate to the base station, but lack the touch screen/scanner/one-touch button. citeturn1view0turn21search6 This pattern maps closely to your requirement for a configurable wall/box that can be assembled into different grids (3×3, 4×3, mixed sizes) while keeping a single “brains + UI” module.

Keycafe also shows a pragmatic approach to connectivity redundancy: SmartBoxes can connect via multiple methods simultaneously, and they prioritize Ethernet, then Wi‑Fi, then cellular (when available). They emphasize that internet connectivity is required for most operating aspects, and that devices periodically check in and alert on connection loss. citeturn20view0turn20view1 From a PRD standpoint, this supports your requirement for both Wi‑Fi and LAN, and it further suggests that “connectivity health + alerting” is not optional in unattended deployments.

On the power side, Keycafe’s MS5 expansion units explicitly list PoE (Power over Ethernet) as their power method, while the MS5 base station lists USB‑C power input. citeturn13view3 Keycafe’s installation documentation also describes chaining expansion SmartBoxes to the base (expansion out → expansion in), with a termination dongle on the final unit—another strong precedent for “easy to hook up mini boxes” in a scalable configuration. citeturn21search8

For unattended flows, Keycafe’s current-generation MS5 adds a camera and uses QR-based authentication for pickup/drop-off (feature noted as MS5-only), with the on-device screen guiding the user through retrieval and return. citeturn20view2turn20view3 This is directly aligned with your “screen version” concept: scan a QR code, show the user which compartment is opening, and guide them until doors are properly closed.

Keycafe’s platform also demonstrates an “API-first” stance: they provide a REST API, let customers generate API keys, and support webhooks for integrations. citeturn6view0turn0search12 Their API reference includes endpoints that return a QR code for guest access (instead of entering a booking code) on capable SmartBoxes, indicating that authentication artifacts can be delivered programmatically to downstream apps. citeturn6view2

Finally, Keycafe’s documentation exposes operational failure modes that your PRD should directly address:
- Keycafe reports bin-door jams caused by oversized key sets pushing against the door from inside, as well as hinge/solenoid jamming; their troubleshooting guidance assumes an on-site person may need to apply pressure or lubricate the mechanism. citeturn13view1
- Keycafe also documents inventory desynchronization scenarios, including when a user closes a bin door without removing the key, causing the software to assume the bin is empty. citeturn13view1
- Their “remote open” workflow for bins is intentionally presence-gated: an admin can authorize a release in the dashboard, but someone must press the flashing physical button at the SmartBox to actually open the bin. citeturn20view4turn20view2

These issues strongly motivate your requirements for (a) per-compartment door-state sensing, (b) “something is inside” sensing rather than purely database inventory, and (c) jam detection—especially if you want true remote opening without requiring a person at the box.

image_group{"layout":"carousel","aspect_ratio":"16:9","query":["Keycafe MS5 SmartBox touchscreen","Keycafe MS5E-42 expansion unit key bins","modular smart locker touchscreen kiosk compartment sizes","smart locker modular compartments transparent doors"],"num_per_query":1}

## Product overview

**Product concept**  
A modular “smart exchange box” system: a physical chassis containing many individually lockable mini-compartments (“mini boxes”) for keys and other small items, enabling unmanned pickup/drop-off with robust sensing, auditable access control, and an API for custom apps.

**Two hardware versions**  
- **Console version (with screen):** a primary controller with a touch display and QR scanning (camera-based) used to authenticate and guide users through pickup/drop-off and closure verification. This mirrors the proven pattern in Keycafe’s MS5 workflow (on-device UI + QR scan + compartment access). citeturn20view2turn13view3  
- **Expansion version (screenless):** modular compartment blocks that physically and electrically attach to the console unit (or to an intermediate hub) to form configurations like 3×3, 4×3, or mixed compartment sizes. This aligns with Keycafe’s base station + expansion approach (one “brains/UI” + scalable capacity). citeturn1view0turn21search8

**Market precedent for modular lockers + status reporting**  
Modern smart locker systems commonly market (a) modular/customizable deployments and (b) remote monitoring, including locker state (open/closed/full/empty) and remote door-open commands—useful as external validation for the feasibility and expected feature set. For example, entity["company","Meridian Kiosks","kiosk and locker vendor"] describes “locker status” reporting (open, closed, full, empty, etc.) and remote triggering with door open commands plus real-time status confirmations. citeturn9view0 entity["company","Pitney Bowes","mailing and shipping tech"] describes smart lockers as “modular and customisable,” including “1 kiosk with any combination of towers.” citeturn19view0 entity["company","Traka","asset management lockers"] (part of entity["company","ASSA ABLOY","access solutions company"]) highlights modular lockers with a range of compartment sizes, access methods, RFID tagging options, and integration. citeturn15view1

**Primary goals**  
- Enable unmanned exchange of keys *and* small items with strong auditability.
- Support mixed compartment sizes within a single installation.
- Provide robust, sensor-backed truth for door state and occupancy.
- Provide Wi‑Fi + LAN connectivity, with PoE support where feasible.
- Provide an API + eventing model enabling third-party apps to control access and monitor state.

**Non-goals for initial release**  
- Parcel-carrier delivery workflow optimization (barcodes, carrier UIs) unless explicitly prioritized later.
- High-security evidence-locker compliance regimes unless targeted for a specific regulated vertical.

## User journeys

**Operator/admin (web or mobile console)**  
Creates compartments/groups, assigns permissions, monitors health and exceptions (doors left open, jammed, suspected occupancy mismatch), and integrates via API/webhooks. This is consistent with Keycafe’s admin model (dashboard control plus webhooks and API keys for custom apps). citeturn6view0turn20view4turn10view0

**End user pickup (screen version)**  
User arrives at the box → scans QR code (or other auth) at the screen → system highlights the target compartment and unlocks it → user retrieves item → system verifies door closure and updates the event log. This flow is strongly validated by Keycafe’s MS5 QR pickup UX (screen interaction + QR scan + selected compartment opens + user closes door). citeturn20view2turn13view3

**End user drop-off (screen version)**  
User authenticates (QR/code/badge) → system allocates a compartment sized appropriately for the drop-off → compartment unlocks and user deposits item → system verifies occupancy change and door closure. Keycafe’s drop-off flow demonstrates similar on-device guidance plus scanning of a key-attached identifier (their NFC fob) to associate the physical asset with the transaction. citeturn20view3turn13view3

**Remote operations (API-driven)**  
A third-party app triggers “open compartment X for user Y,” checks “door closed,” checks “occupied,” and receives asynchronous events when state changes. This is consistent with how Keycafe positions its API/webhook model, and it is also consistent with external smart-lock API patterns where “remote lock/unlock” capabilities are exposed with device capability flags (e.g., entity["company","Seam","smart lock api platform"] describes remote lock/unlock and flags indicating whether a device supports remote lock/unlock). citeturn6view0turn14view4

**Exception handling**  
- **Door left open:** system alerts immediately and blocks subsequent assignments to that compartment until resolved. (This aligns with common smart locker alerting, e.g., “door open alerts.”) citeturn9view0  
- **Jammed door / failed unlock:** system detects failed actuation and raises a “jam” condition; admin can triage remotely. Keycafe’s troubleshooting shows real-world “bin with keys inside won’t open” and “hinge/solenoid jamming,” validating that jams are common and must be productized. citeturn13view1  
- **Occupancy mismatch:** if sensors indicate an item remains inside when the system thinks it’s empty (or vice versa), quarantine the compartment and notify an admin. This directly addresses Keycafe’s documented inventory desync risk, where software assumptions can diverge from physical reality. citeturn13view1

## Functional requirements

**Modular physical system and configurability**  
- The system shall support assembling compartment modules into variable grids (e.g., 3×3, 4×3) and mixed-compartment layouts (small + large compartments in the same installation). This draws on proven modular locker patterns (kiosk + towers, modular compartment frameworks). citeturn19view0turn15view1turn15view0  
- The system shall support at least three mini-compartment size classes at launch (S/M/L), with a mechanical interface that permits adding new size types without redesigning the controller. (Rationale: modular locker vendors explicitly support different door sizes/compartment mixes.) citeturn15view1turn15view0  
- The system shall provide a standardized mechanical/electrical coupling mechanism so production can build different “arrays” from repeatable modules (similar to daisy-chained expansion units with a termination concept). citeturn21search8turn21search6

**Door state sensing**  
- Each mini-compartment shall detect **open vs closed** reliably, exposed both in the UI (screen version) and via API. A common industry mechanism is a magnetic reed/contact sensor for open/close state; for instance, entity["company","Honeywell","building automation company"] describes a magnetic door switch used to monitor open/closed status (reed contacts + magnet). citeturn13view2  
- The system shall detect “door not latched” (closed-but-not-secure) when feasible, since door-resting-without-latch is a known ambiguity in real deployments; entity["company","Honeywell","building automation company"] notes configurations intended to detect doors that are against the frame but not latched. citeturn13view2

**Occupancy sensing**  
- Each mini-compartment shall expose an **occupied / empty** status, designed explicitly to avoid database-only assumptions that can desynchronize from physical reality (a failure mode documented in Keycafe workflows). citeturn13view1  
- Occupancy shall be implemented with a sensor strategy appropriate to small items (keys, fobs, envelopes, small packages). The PRD should allow multiple sensor options by compartment size, such as:
  - optical / IR presence (fast, low cost)  
  - weight/force sensing (better for “something is inside” regardless of shape)  
  - time-of-flight depth/presence (useful for larger compartments)  
- Occupancy state shall be logged and evented similar to how commercial locker platforms present “full/empty” as a first-class status (e.g., locker status reporting includes full/empty). citeturn9view0

**NFC per compartment**  
- Nice-to-have: each compartment shall include NFC detection for tagged items (e.g., NFC sticker on a key ring, asset tag on equipment).  
- The NFC approach shall support 13.56 MHz proximity operation consistent with the ISO/IEC 14443 family of standards (commonly used for proximity/contactless cards and tags). citeturn9view1turn7search7  
- The system should allow a hybrid model: occupancy sensor provides “something is present,” and NFC provides “what asset is present” (when the asset is tagged). This mirrors Keycafe’s “key tracking via NFC fobs” approach, though in your design it would be compartment-local rather than relying on a shared scanner. citeturn13view3

**Locking and actuation**  
- Each compartment shall have an electromechanical lock supporting “unlock to open,” and should support “lock once door is closed” (remote *lock* rather than remote *close*).  
- The lock/actuator shall support **status queries** (e.g., latch position) and be compatible with jam detection. entity["company","Kendrion","electromechanical locks maker"] describes electromechanical locks with features such as position and status queries and soft-close functions, illustrating that “lock status telemetry” is feasible at the component level. citeturn14view0  
- If “remote close” is interpreted as physically pulling a door shut, that shall be treated as a separate, high-complexity feature (requires motorized closing or auto-close door mechanisms). Industry references exist for “automatic close door design” in some locker systems, but it is atypical for small-compartment key boxes and should be a later-phase decision. citeturn19view2

**Jam detection and recovery**  
- The system shall detect and surface “unlock attempted but door did not open” and “door cannot close/lock” as explicit fault states. Keycafe documents both “keys inside won’t open” (internal obstruction) and “hinge/solenoid jamming,” validating the need for this category of fault handling. citeturn13view1  
- For motorized latches (or any motor-driven actuation), jam detection should use stall/overload detection. entity["company","Texas Instruments","semiconductor company"] describes stall conditions where motor load exceeds capabilities and outlines stall detection approaches based on back-EMF behavior (back-EMF dropping toward zero on stall). citeturn18view0turn18view1  
- The system shall provide recoverability hooks: e.g., “retry unlock,” “mark compartment out of service,” “dispatch technician,” and “override procedure” (with audit logging).

**Screen version UI requirements**  
- The screen version shall support QR scanning for user authentication and/or assignment lookup, and shall guide the user to the correct compartment(s) with clear on-screen prompts and compartment indicators (LEDs). This is consistent with Keycafe’s MS5 QR flows and on-device UI guidance. citeturn20view2turn20view3turn13view3  
- The UI shall present “doors requiring attention” (left open, not latched, jam) and block completion until closure where required (or explicitly accept an exception with logging). Door-open alerts are a common smart locker pattern. citeturn9view0

**Door materials and visibility**  
- The product shall support a mini-compartment door option in clear material (e.g., polycarbonate) for workflows where visual confirmation is desired, while preserving tamper resistance. Keycafe’s own materials/construction emphasis and many locker vendors’ configurable designs suggest that material variants are part of the expected solution space. citeturn10view0turn15view0

## Technical architecture and API

**System architecture**  
- **Controller (console) unit:** compute + connectivity + optional touchscreen/camera; manages local modules and mediates cloud/API. The “single controller per location with expansions” approach is well proven in Keycafe’s modular design. citeturn1view0turn21search6  
- **Expansion modules:** compartment banks that connect to the controller over a dedicated bus (power + data), supporting daisy-chain installation patterns (with termination) to reduce wiring complexity. Keycafe’s expansion chaining documentation provides a concrete precedent for this approach. citeturn21search8turn21search10  
- **Cloud service (optional but recommended):** multi-tenant device management, audit log store, user/role management, QR issuance, webhook/event distribution, and fleet monitoring.

**Connectivity requirements**  
- The system shall support both **Ethernet (LAN)** and **Wi‑Fi** connectivity, with clear health reporting and signal-quality monitoring. Keycafe’s Wi‑Fi and Ethernet docs demonstrate both the need and the operational realities of monitoring connectivity quality. citeturn20view0turn20view1  
- The system should support multi-uplink redundancy and an explicit priority order (e.g., Ethernet → Wi‑Fi → cellular) consistent with Keycafe’s approach. citeturn20view0turn20view1

**PoE considerations**  
- The system should support PoE where feasible, especially for installations that prefer single-cable power+data. Keycafe explicitly powers expansion units via PoE, validating that PoE is practical for compartment modules. citeturn13view3turn21search10  
- PoE design shall account for standard PoE power classes and negotiation. entity["organization","IEEE","standards organization"] PoE regimes (802.3af/at/bt) are commonly summarized as Type 1/2/3/4 with power delivered to the powered device increasing across types; entity["company","Skyworks Solutions","semiconductor company"] provides a PoE standard overview including types/classes and delivered power ranges. citeturn9view3turn9view2  
- The PRD should require explicit PoE power budgeting per module (controller + expansions + worst-case simultaneous actuations), since lock actuation can be a peak-power event.

**API design goals**  
- The system shall provide a REST API suitable for third-party apps to:
  - remotely open (unlock) a compartment  
  - read door state (open/closed/not latched)  
  - read occupancy (empty/full/unknown)  
  - read device health (online/offline, module status, faults)  
  - subscribe to events (webhooks or event stream)  
- This is consistent with Keycafe’s documented approach of providing an API and webhook integrations, and of generating API keys for customers building their own applications. citeturn6view0turn0search12  
- The API shall include an authentication/authorization model appropriate for enterprise integrations (API keys, scoped tokens, RBAC). As an external reference for implementation style, the Smartalock/Floorsense master controller (documented on entity["company","Postman","api platform"]) uses a REST API that issues bearer tokens (JWT) for subsequent requests, illustrating a commonplace pattern for device-control APIs. citeturn13view4

**API surface proposal**  
(Names are illustrative; the PRD requirement is that equivalent capabilities exist.)

- `GET /devices` (list devices + health)  
- `GET /devices/{id}` (capabilities, connectivity, firmware)  
- `GET /devices/{id}/compartments` (layout + sizes + states)  
- `POST /devices/{id}/compartments/{cid}:unlock` (remote open)  
- `POST /devices/{id}/compartments/{cid}:lock` (remote lock; succeeds only if door is closed/latching conditions met)  
- `GET /devices/{id}/compartments/{cid}/state` (open/closed/ajar + occupied/empty + jam/fault states)  
- `POST /access/qr` (issue or retrieve a QR artifact for a reservation/access grant)  
- `POST /webhooks` (register webhooks)  
- Events: `compartment.opened`, `compartment.closed`, `compartment.occupied`, `compartment.emptied`, `compartment.jam_detected`, `device.offline`, `device.tamper`

Keycafe’s API includes an endpoint that retrieves a QR code guests can scan on capable SmartBoxes, demonstrating a validated pattern for “QR as an API-issued credential.” citeturn6view2

**Remote close vs remote lock**  
- The PRD shall interpret “remote close” in two distinct levels:
  - **Remote lock (recommended for core):** the system can secure/lock the compartment after verifying door closure, and can report “cannot lock because door is open/ajar.”  
  - **Remote physical close (stretch):** mechanical design that can pull a door shut (rare in small compartments; higher cost/complexity). Some locker systems advertise “automatic close door design,” supporting feasibility but not necessarily desirability for a key/item box MVP. citeturn19view2

## Nonfunctional requirements and risks

**Security and privacy requirements**  
- Device-to-cloud and app-to-cloud communications shall be encrypted in transit; secrets shall not be exposed via open inbound ports; devices shall have unique credentials/keys; and firmware shall be updateable (OTA) to address vulnerabilities over time. Keycafe explicitly claims encrypted SmartBox communication, no incoming open ports, unique device encryption keys, and OTA updates, representing a reasonable baseline expectation for this category of product. citeturn21search3turn10view0  
- The system shall support strong audit logs and event notifications for key actions. Keycafe’s platform emphasizes real-time notifications (including via webhook) for key exchanges and events, which is directly relevant to unattended accountability. citeturn10view0turn2search3  
- If the screen version includes a camera for QR scanning, the PRD must define privacy expectations (e.g., whether images are stored, retention period, opt-in policies). Keycafe positions camera capability for recording pickup/drop-off footage; this highlights privacy as a first-order consideration, not an afterthought. citeturn10view0turn13view3

**Reliability and operational durability**  
- The mechanical design shall target high cycle life with explicit jam detection and compartment quarantine mode, because real-world jams are not edge cases (Keycafe documents jams caused by oversized items and by hinge/solenoid issues). citeturn13view1  
- The system shall expose “truthful state” (door + occupancy) as product primitives, because database-only assumptions can break quickly in unattended workflows (again, a documented failure mode). citeturn13view1  
- Environmental targets (indoor/outdoor) should be specified. Keycafe publishes operating environment ranges and ingress protection levels (e.g., weather-resistant ratings and outdoor enclosure variants), which can be used as a competitive benchmark when deciding whether your system must support semi-outdoor installations. citeturn13view3turn1view1

**Connectivity resilience**  
- The PRD shall require connectivity health monitoring, offline handling strategy, and alerting when connectivity is degraded. Keycafe’s documentation notes periodic device check-ins and notifications on lost connection, and that most operating aspects require internet connectivity. citeturn20view0turn20view1  
- If offline operation is required (not explicitly requested, but often demanded in physical infrastructure), the PRD should specify whether offline access codes, cached authorizations, or local-only modes are supported; Keycafe supports offline code concepts for connectivity backup in its specs, indicating customer demand for continuity plans. citeturn1view1

**Key risks and tradeoffs**  
- **Occupancy sensing accuracy:** Small items vary widely in weight/shape; a single sensor modality may produce false positives/negatives. Mitigation is multi-sensor fusion (door state + optical presence + optional NFC identity), plus a controlled exception workflow. Industry positioning around “full/empty” status suggests customers will expect this, but the sensing implementation will be a major determinant of product satisfaction. citeturn9view0turn9view1  
- **True remote opening security:** Keycafe’s choice to require an on-site button press after “authorize release” suggests a deliberate risk control against fully remote unlocks. If your system supports full remote open, the PRD must include strict permissions, time-limited grants, strong logging, and possibly “second factor at device” options (e.g., scan QR at box). citeturn20view4turn20view2  
- **Remote physical closing complexity:** Adding motorized closing is mechanically complex and increases both BOM and failure modes. Treat as a stretch feature distinct from locking. citeturn19view2  
- **Jam detection implementation:** Motor stall detection is well-studied, but translating it into a compact latch/lock design requires careful selection of actuators and sensing. TI’s stall detection discussion supports technical feasibility, but integration and calibration remain substantial engineering work. citeturn18view0turn18view1  
- **PoE power budget vs peak actuation:** PoE is attractive for deployment simplicity and is used in Keycafe expansion units, but the PRD must require explicit “worst-case actuation” analysis so multiple simultaneous door unlocks do not brown out the system. citeturn13view3turn9view3turn9view2