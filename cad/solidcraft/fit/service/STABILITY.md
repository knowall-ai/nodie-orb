# Desk stability of Nodie B

**The model stands unaided, but a firm touch high on the screen can make it rock.** The rounded underside can take over from the small flat and bring it back. This is an estimate for a hard, level desk. No physical push, drop or friction test has been performed.

## First movement

The [two Ø15 mm soles and Ø16 mm rear flat](acoustic-check.json) support an estimated **579 g**. The centre of mass lies about 1 mm right of centre, 37 mm behind the screen datum and 71 mm above the desk. The nearest support boundary is about 14 mm away, diagonally towards the rear. The equivalent static slope at first lift in that direction is about 11° with full contact.

| Slowly applied force | Nominal contact | Half effective contact radius |
|---|---:|---:|
| Press perpendicular to screen, centre | 1.25 N | 0.93 N |
| Same, 50 mm above centre | **0.74 N** | **0.55 N** |
| Horizontal push at 75 mm height towards rear | 1.19 N | 0.89 N |
| Towards front at same height | 1.87 N | 1.59 N |
| Towards either side at same height | 1.81–1.95 N | 1.30–1.44 N |
| Rearward horizontal cable pull at socket | 1.40 N | 1.04 N |

These loads move the required centre of pressure to the boundary of the contact footprint. Smaller effective patches model uneven seating. With only the contact centres carrying load, the upper press threshold falls to 0.33 N. Sliding or yaw can come first. For instance, an effective friction coefficient below 0.21 would permit sliding before the nominal straight rearward push threshold in a simple friction model. Leave slack behind the socket and steady the shell when unplugging.

## Pulling the USB-C cable

**Leave a loop of slack and hold the case when unplugging.** For a steady horizontal pull straight back, the socket sits about 64 mm above the desk. The estimated weight is 5.68 N. The centre of mass sits about 15.8 mm forward of the rear edge of the flat. Balancing those moments puts first rocking at about **1.4 N**. The other two mass scenarios give 1.06 and 1.73 N.

- If the desk can resist less than 1.4 N horizontally, the nominal unit should slip or turn first. This corresponds to an effective static friction coefficient below roughly 0.25 for the full contact patches.
- With enough grip, the feet can lift. In a constrained straight roll, the horizontal load needed to balance gravity drops to about 0.86 N at 10° and 1.00 N at 30°. A sustained 1.4 N pull could take the unit over the balance point if the plug stays engaged and nothing else contacts the desk.

As the front TPU soles unload, the rear plastic flat carries more weight. The two materials can have different friction. The socket sits 24 mm off centre, so the case may also turn. The estimate applies the force at the socket and excludes plug release, cable angle, cable or plug contact with the desk, and sudden snags. Measure on the intended desk before assuming the case will slide.

## Rocking versus rolling over

A straight rearward roll raises the estimated centre of mass by **5.9 mm** to a peak near **43°** of body rotation, then lowers it onto the rear hatch. This explains why a small rock can reverse under gravity. For a straight forward roll the largest rise is 6.3 mm near 34°, with a small shoulder near 19°. Pure sideways rolls give 12–13 mm near 31–32°. These are restricted paths calculated from the external print meshes with the power cable unplugged. A diagonal knock can follow another path. The rearward rise corresponds to about 0.033 J of gravitational potential energy. It does not predict the force or energy of a real impact.

## Inputs and reproduction

Run `python3 stability.py` here. The [calculator](stability.py) uses only the standard library. It samples the contact hull normal every 0.1° and balances moments about its supporting lines. The roll check also steps by 0.1°, projecting the outer STL vertices onto the desk at each angle. The three scenarios vary the display and wiring masses. The two lighter and heavier display cases give **0.56–0.91 N** for an upper press with full contact. This range illustrates sensitivity and is not a tolerance guarantee.

- The printed mass estimates use relative extrusion on part moves from the [MK3S+ slices](../../../../print/MK3S/README.md), excluding support, brim and test pieces. Segment midpoints weighted by extrusion approximate the rigid part centres. The feet use a Generic FLEX trial and their CAD centres. The installed sleeve accounts for about 151 g.
- Inserts, spacers and screws use simplified model volumes with assumed densities of 8.5 and 7.8 g/cm³. [Adafruit lists 27.3 g for the driver](https://www.adafruit.com/product/3968). Other bought mass and placement inputs are estimates. The [display listing](https://malina314.com/proizvod/4-dsi-touch-c/) gives 144 g without isolating the bare panel. The calculator tries 90, 135 and 180 g. Weigh the actual components and replace the estimates in `PARTS` before relying on them.
- The rigid model omits TPU compliance, surface roughness, thermal distortion, cable stiffness and dynamic effects. The 5° face angle is already included.

## Bench check

Fit both feet, cover, electronics and wiring. Check all three contact patches with a paper strip. Over a padded surface with the unit restrained against a fall, press gently with a padded force gauge at the centre and near the top. Record the load at first lift, slip and return. Repeat with the intended cable routed normally. If rocking interferes with use, increase the fore–aft support span, particularly at the rear, and recheck grille clearance before changing the feet. Widening the front pair alone barely changes resistance to a centred rearward press.
