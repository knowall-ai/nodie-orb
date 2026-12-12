"""Discrete audio packing study. Coordinates and dimensions in mm."""


def audio(m):
    # The current 3968 supplier drawing shows a round basket, max Ø40.2 x 21.5.
    # Its peripheral rim rests on the ledge. The rear plane at Y91 supports it.
    x, y = 4, 70
    bracket = "#495762"
    m.cyl("3968 driver", 40.2, 21.5, [x, y, -33], axis="Z", color="#ce7543")
    m.box("Driver baffle", [44, 41.5, 2.5], [x, 70.25, -34.25], color=bracket)
    m.cut_cyl("Baffle aperture", 34, 5, [x, y, -36], axis="Z", target="Driver baffle")
    m.cyl("Driver throat", 37, 17.5, [x, y, -53], axis="Z", color=bracket)
    m.cut_cyl("Throat bore", 34, 20, [x, y, -54], axis="Z", target="Driver throat")
    m.cut_cyl("Down firing outlet", 34, 35, [x, y, -76], axis="Z")

    # Board plus extra room for terminal block and wiring above the PCB.
    m.box("Amp shelf", [23, 31, 2], [-30, 75.5, -5], color=bracket)
    m.box("MAX98357A 3006", [19.4, 17.8, 3], [-30, 73, -2.5], color="#287caf")
    m.box("Amp terminal space", [20, 18, 11], [-30, 73, 4.5], color="#72a4b5")

    # Dongle end faces up. A low-profile USB extension connects from below.
    m.box("3367 USB mic", [18.3, 7, 22.2], [0, 61, 50.9], color="#e6ae49")
    m.box("Mic USB extension space", [20, 14, 24], [0, 61, 27.8], color="#967958")
    m.cut_cyl("Mic port", 4, 14, [0, 61, 60], axis="Z")
