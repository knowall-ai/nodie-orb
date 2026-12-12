# Nodie Orb desk stability

These estimates cover the Pi-only assembly. Weigh the HAT and its hardware before estimating stability with the optional board. The four [keyed feet](README.md#fit-the-four-feet) place the rear support line 58 mm behind the front pair. A steady pull straight back at the USB-C socket needs an estimated **3.75 N** to start lifting the front pair if grip permits. No physical push, friction or cable test has been performed.

## First movement

The [four Ø15 mm soles](acoustic-check.json) support an estimated **616 g**. The centre of mass lies about 1.5 mm right of centre, 42.0 mm behind the screen datum and 71 mm above the desk. The nearest support boundary is about 29.5 mm forward of that point. With full contact the equivalent static slope at first lift in that direction is about 22.6°.

| Slowly applied force | Nominal contact | Half effective contact radius |
|---|---:|---:|
| Press perpendicular to screen, centre | 3.68 N | 3.35 N |
| Same, 50 mm above centre | **2.17 N** | **1.97 N** |
| Horizontal push at 75 mm height towards rear | 3.50 N | 3.20 N |
| Towards front at same height | 2.38 N | 2.08 N |
| Towards either side at same height | 3.26–3.51 N | 2.96–3.20 N |
| Rearward horizontal cable pull at socket | 3.75 N | 3.43 N |

These estimates assume a level desk and all four feet carrying load. Smaller effective patches model uneven contact on each sole. With only the four contact centres carrying load, the upper press threshold falls to 1.78 N. A warped part can leave one foot unloaded. Check for rocking before relying on these estimates.

## Pulling the USB-C cable

**Leave a loop of slack and hold the case when unplugging.** The model places the socket mouth 1 mm beyond the hatch, about 70 mm above the desk. The estimated weight is 6.04 N. The centre of mass sits 43.5 mm forward of the rear edge of the footprint. Balancing those moments puts first rocking at **3.75 N**. The other two mass scenarios give 3.32 and 4.22 N.

- With an effective static friction coefficient below roughly 0.62, a slow horizontal pull straight back should slide or turn the nominal unit before the front feet lift. The actual friction of printed PETG-CF depends on the surface.
- With enough grip, the load required to continue a constrained rearward roll drops to 2.80 N at 10° and 1.67 N at 20°. A sustained pull can take the body past its balance point.

The socket is centred on the hatch. These estimates exclude plug release, cable angle, cable or plug contact with the desk, and sudden snags. Adding soft pads may increase grip and change which movement happens first.

## Rocking versus rolling over

A straight rearward roll raises the estimated centre of mass by **12.3 mm** to a peak near **31.5°** of body rotation. A straight forward roll rises 6.95 mm near 38.3°. Pure sideways rolls rise 11.5–13.1 mm near 31–32°. These are restricted paths calculated from the external print meshes with the power cable unplugged. A diagonal knock can follow another path. The rearward rise corresponds to about 0.074 J of gravitational potential energy. It does not predict the force of a real impact.

## Inputs and reproduction

Run `python3 stability.py` here. The [calculator](stability.py) uses only the standard library. It samples the contact hull normal every 0.1° and balances moments about its supporting lines. The roll check also steps by 0.1°, projecting the outer STL vertices onto the desk at each angle. The three scenarios vary the display and wiring masses. The two lighter and heavier display cases give **1.91–2.44 N** for an upper press with full contact. This range illustrates sensitivity and is not a tolerance guarantee.

- The printed mass estimates use relative extrusion on part moves from the [MK3S+ slices](../../../../print/MK3S/README.md), excluding support, brim and test pieces. Mesh centroids approximate the rigid part centres. The PETG-CF feet account for about 14 g and the sleeve for about 165 g.
- Inserts, spacers and screws use simplified model volumes with assumed densities of 8.5 and 7.8 g/cm³. [Adafruit lists 27.3 g for the driver](https://www.adafruit.com/product/3968). Other bought mass and placement inputs are estimates. The [display listing](https://malina314.com/proizvod/4-dsi-touch-c/) gives 144 g without isolating the bare panel. The calculator tries 90, 135 and 180 g. Weigh the actual components and replace the estimates in `PARTS` before relying on them.
- The rigid model omits material compliance, surface roughness, thermal distortion, cable stiffness and dynamic effects. The 5° face angle is already included.

## Bench check

Fit the four feet, cover, electronics and wiring. Check each sole with a paper strip. Over a padded surface with the unit restrained against a fall, press gently with a padded force gauge at the centre and near the top. Record the load at first lift, slip and return. Repeat with the intended cable routed normally. Check grip on the intended desk and confirm all four soles still touch after tightening.
