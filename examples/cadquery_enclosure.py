"""
GPT-6.3 Astra — Parametric Electronics PCB Enclosure (CadQuery Python)
Exports manufacturing-ready STEP & STL files with mounting standoffs and vents.

Usage:
    pip install cadquery
    python examples/cadquery_enclosure.py
"""

import cadquery as cq

# Parametric dimensions (mm)
LENGTH = 96.0
WIDTH = 64.0
HEIGHT = 28.0
WALL = 2.4
FILLET = 4.0
STANDOFF_H = 5.0
PCB_HOLES = [(-40, -24), (40, -24), (-40, 24), (40, 24)]

# Outer shell hollowed from top
enclosure = (
    cq.Workplane("XY")
    .box(LENGTH, WIDTH, HEIGHT)
    .edges("|Z")
    .fillet(FILLET)
    .faces(">Z")
    .shell(-WALL)
)

# Add 4 internal M3 PCB mounting standoffs
for x, y in PCB_HOLES:
    standoff = (
        cq.Workplane("XY")
        .workplane(offset=-HEIGHT / 2 + WALL)
        .center(x, y)
        .circle(3.6)
        .circle(1.55)
        .extrude(STANDOFF_H)
    )
    enclosure = enclosure.union(standoff)

# USB-C front cutout
usb_cutout = (
    cq.Workplane("YZ")
    .workplane(offset=LENGTH / 2)
    .center(0, -HEIGHT / 2 + WALL + STANDOFF_H + 3.0)
    .slot2D(9.4, 3.6)
    .extrude(-WALL * 3)
)
enclosure = enclosure.cut(usb_cutout)

cq.exporters.export(enclosure, "exports/pcb_enclosure.step")
cq.exporters.export(enclosure, "exports/pcb_enclosure.stl")
print("Exported exports/pcb_enclosure.step and exports/pcb_enclosure.stl")
