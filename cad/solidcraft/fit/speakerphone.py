"""Route A. Dimensions in mm. The intact M0 faces the rear opening (+Y)."""


def audio(m):
    rail = "#465461"
    pad = "#222934"
    cable = "#d78b36"
    # Allow insertion from the rear. The square bounds the entire face, including
    # buttons, without assuming a mic pattern or a specific corner radius.
    m.cut_box("M0 acoustic opening", [84, 20, 84], [0, 111, 0])
    m.box("EMEET M0", [80, 42, 80], [0, 80, 0], color="#1597b4")

    # The shelf and both rails terminate on the flat inside rear wall at Y109.
    # Pads touch the nominal envelope. Tolerances depend on foam compression.
    m.box("M0 shelf", [48, 54, 4], [0, 82, -45], color=rail)
    m.box("M0 seat pad", [46, 42, 3], [0, 80, -41.5], color=pad)
    m.box("M0 insertion stop", [44, 4, 10], [0, 57, -38], color=rail)
    for side, direction in (("L", -1), ("R", 1)):
        m.box(f"M0 guide {side}", [4, 50, 12], [45 * direction, 84, -21], color=rail)
        m.box(f"M0 pad {side}", [3, 42, 12], [41.5 * direction, 80, -21], color=pad)

    # Assumed low-profile USB-C elbow pointing towards the Pi. Keep-outs stop
    # at the audio bay boundary. The Pi USB-A end and flex loop need a dry fit.
    m.box("M0 plug allowance", [21, 16, 16], [50.5, 75, 0], color=cable)
    m.box("M0 lead allowance", [8, 16, 8], [57, 59, 0], color=cable)
