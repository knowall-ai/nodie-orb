"""One screen clamp. All geometry is in the untilted Nodie frame, in mm."""

from math import sqrt

import cadquery as cq

from enclosure import NY, Y, block, ring, tube

# Both glass faces stay at y=1.0, with 0.55 to the fascia. The M4 bosses
# on the 31522 end 10 mm behind the glass. The Pi display ends at 13.3.
GLASS = 1.0
POST = GLASS + 10
SEAT = 14.3
SHIM = SEAT - POST
POSTS = [(x, z) for x in (-37.5, 37.5) for z in (-37.5, 37.5)]


def shared_clamp(original):
    # Trace the outer corners of Waveshare's PMMA guard, plus 0.6 clearance.
    # The two inset R8 corners on the lower edge preserve the screw lands.
    # Do not simply enlarge the entire 94 mm central opening.
    d = (8 - 0.6) / sqrt(2)
    relief = (
        cq.Workplane("XZ", origin=(0, 18, 0))
        .moveTo(-43.35, 28.6)
        .lineTo(43.35, 28.6)
        .lineTo(43.35, -28.6)
        .lineTo(40.6, -28.6)
        .threePointArc((40.6 - d, -36 + d), (33.2, -36))
        .lineTo(33.2, -37.6)
        .lineTo(-33.2, -37.6)
        .lineTo(-33.2, -36)
        .threePointArc((-40.6 + d, -36 + d), (-40.6, -28.6))
        .lineTo(-43.35, -28.6)
        .close()
        .extrude(5)
        .val()
    )
    # Inner USB-C port, plug tail towards centre. Cut through the ring so
    # the clamp still prints flat. Retain the original DSI notch on the left.
    elbow = block(-22, 13, 33, 20, 5, 12)
    return original.cut(relief).cut(elbow).clean()


def p4_parts(pi):
    """Exchange only the processor stack hardware. Keep the external I2S pair."""
    parts = {
        k: v
        for k, v in pi.items()
        if not k.startswith(("Riser ", "Screw board ", "Screw display "))
    }
    for i, (x, z) in enumerate(POSTS):
        parts[f"P4 spacer {i}"] = ring((x, POST, z), Y, 3.55, 2.25, SHIM)
        # Extend only the shaft. Retain the head and drive of the M4 x 6.
        bolt = pi[f"Screw display {i} M4x6"]
        parts[f"Screw display {i} M4x10"] = bolt.fuse(
            tube((x, SEAT - 2.5, z), 1.96, 4.5, NY)
        ).clean()
    return parts
