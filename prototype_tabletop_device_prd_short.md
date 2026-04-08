# Prototype Tabletop Device PRD

## Short Version

## 1. Core Product Intent

This product is a **key box solution** for storing and releasing keys, coupons, or other small physical items. The main use case is that a person arrives to pick up a key or other item, the correct mini box is unlocked remotely, and the person opens that door and retrieves the item.

## 2. What We Are Building

Build one **tabletop smart cabinet prototype** with a screen/tablet area at the top front and **9 small front-facing mini-box drawers** arranged in a `3 x 3` layout below it. The cabinet should have a finished front shroud around the drawer fronts, a rear backplate / interface area that the mini boxes connect into, a Raspberry Pi-class controller in the chassis, a chassis interface board inside the cabinet, and one small microcontroller inside each mini box. The preferred starting power architecture is PoE++.



## 3. Visual Reference

Use this image as the primary build reference for the prototype form factor.

![Full tabletop assembly 3D CAD view](./cad/cadquery/full_tabletop_assembly.svg)

This should read like a **small drawer cabinet** with a screen at the top and 9 smart drawers below.

## 4. Main Mechanical Architecture

The system has two main parts.

The first part is the **enclosure**. The enclosure is the main cabinet that stays in place. It contains the screen/LCD, the Raspberry Pi-class controller, the PoE++ power input and power conversion, the chassis interface board, the front shroud, and the rear connection area for the mini boxes.

The second part is the **mini box**. Each mini box is a self-contained unit with its own box body and its own door. Each mini box can be opened programmatically. Each mini box also contains its own local electronics, including a small microcontroller, so it can understand its own state and communicate back to the chassis.

Each mini box plugs into the enclosure using **USB-C** or a similar compact connector, and the enclosure then connects that mini box back to the Raspberry Pi-class controller through the chassis board.

The user should experience this as one clean product. The technician should understand that each mini box is a replaceable smart module.


## 5. Main Electronics Architecture

The prototype should use a three-level electronics split: a **Raspberry Pi-class host controller** in the main cabinet, a **chassis interface board** inside the cabinet, and an **Arduino Nano-class microcontroller or similar** inside each mini box. The required communication chain is:

`mini box MCU -> USB-C -> chassis interface board -> Raspberry Pi-class host controller`

In practice, that means each mini box understands its own local state while the Raspberry Pi manages cabinet-level logic and screen flow.

## 6. Main Functional Requirements

Each mini box should support electronic lock and unlock, door open/closed detection, latch / secure-close detection, and optionally occupancy sensing and fault / jam reporting. The cabinet should support a local touchscreen flow, QR-based user identification, local logging and diagnostics, Ethernet and Wi-Fi, and PoE++ power input.

## 7. Main Dimensions

Target cabinet dimensions are **430-480 mm** wide, **520-620 mm** high, and **180-220 mm** deep for the current shallower concept. The base drawer opening is **120 mm W x 120 mm H**. The mini-box clear target is **100 mm W x 100 mm H x 150 mm D**.

## 8. Prototype Priorities

The prototype is successful if it demonstrates stable PoE++ operation, stable Raspberry Pi plus chassis board plus mini-box communication, a working drawer insertion / latching / removal flow, working lock and unlock per mini box, a usable local screen flow, and reliable basic compartment state reporting.
