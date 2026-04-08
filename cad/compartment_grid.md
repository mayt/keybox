# Compartment Grid Concept

## Goal

Create a fixed internal 3 x 3 structure that:

- defines the nine compartment volumes
- supports the front door-module openings
- provides mounting structure for chassis-side lock brackets
- ties the cabinet front to the rear structure

## Current CAD concept

`compartment_grid.scad` models:

- front grid plate
- outer side rails
- top and bottom rails
- horizontal dividers
- vertical dividers
- rear tie rails
- reference zones for lock mounts
- reference volumes for compartment clear space

## Interface assumptions

### Door module interface

- each `120 x 120 mm` opening has a hole pattern compatible with the removable small door cartridge concept
- door cartridge mounts into the front grid plane

### Lock mount interface

- each opening has a right-side lock bracket reference zone
- lock bracket is mounted to fixed structure behind the front grid
- door latch tab enters the strike area from the door side

## Why this structure is useful

- turns the grid into a repeatable unit
- gives one fixed datum for door alignment
- keeps lock forces in the fixed chassis instead of the removable module
- makes later full-assembly CAD much easier

## What is still missing

- exact rear wall or rear panel structure
- sensor mount tabs and routing holes
- controller board mount points
- cable-management features
- manufacturing bends vs flat-pattern decomposition
