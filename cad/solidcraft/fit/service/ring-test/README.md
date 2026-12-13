# Four grooved O-ring seats

[MK3S+ test plate](Seal-test.3mf) · [Hatch, sleeve and cup STEP](Ring-seats.step) · [Ring sizes and suppliers](../../../../../BOM.md#four-stock-o-rings)

Use this separate test plate to check four off-the-shelf O-rings in grooved seats. All dimensions are in mm. The standard print files have flat seats for foam seals. Never stack foam and O-rings.

| Location | Outside × inside × section | Groove width × depth | Nominal installed height |
|---|---|---|---|
| Driver | 40 × 36 × 2 | 2.40 × 0.80 | 1.80 |
| Cup | 45 × 41 × 2 | 2.35 × 1.00 | 1.80 |
| Duct | 36 × 34 × 1 | 1.40 × 0.60 | 0.80 |
| Mic | 6 × 4 × 1 | 1.40 × 0.70 | 0.90 |

The two speaker grooves share a 0.55 mm divider. The cup ring stretches slightly over its Ø41.2 guide. The duct and microphone grooves sit in the sleeve. These open grooves locate the rings sideways. The mating faces hold them down when assembled. An inverted or sliding part can still dislodge a ring.

## Bench check

1. Open the 3MF as a project. It inherits the [fit plate settings](../../../../../print/MK3S/README.md) for PETG-CF, 0.20 mm layers and a 0.4 mm hardened nozzle. Preview the thin divider and both lips around the mic port. The two small samples are standalone gauges. Do not install them as loose spacers in the orb.
2. Seat both black rings on the [speaker shelf](Speaker-seat.stl) without twisting. Try the actual driver, magnet pad and chamber with two M2.5 inserts and screws. Both ears must reach their stops under light pressure. Stop if the driver rocks, the cup bows, the ring rides up or the cone or terminals touch. Measure the driver before selecting the pad.
3. Check the [duct](Duct-seat.stl) and [mic](Mic-seat.stl) rings individually against a smooth flat surface. Use 0.20 mm feelers on opposite lands to simulate the mating clearance. Slide the face across and check for rolling, pinching or blocked openings. The mic sample prints face up. Its 0.7 mm groove depth is sensitive to layer rounding.
4. After checking the samples, test the grooved sleeve and hatch together. Dry-fit with the electronics unpowered. Inspect both rings after inserting and withdrawing the hatch. Never pull it home with screws. Check for leaks, vibration, mic pickup and speaker buzz. Keep the wire seal and magnet pad. Leave both front mating surfaces bare and perform the [dry-fit checks](../../../../../BOM.md#assembly-checks).

Run `python ring_test.py` then `python ring_plate.py` from the parent directory with the vendor references available. The checks cover groove geometry, nominal bearing bands and rigid intersections. Elastomer forces, sliding retention, printed tolerances and acoustic performance remain untested.
