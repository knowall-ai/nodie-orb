"""C-specific replacement for Harness/Mic branch in either audio overlay."""

import cadquery as cq


def mic_lead():
    v = cq.Vector
    points = [
        [v(39, 62, -8), v(39, 62, 9)],
        [v(39, 62, 9), v(39, 62, 18), v(21, 73, 26), v(20, 78, 38)],
        [v(20, 78, 38), v(19.7, 79.5, 41.6), v(19, 86.5, 42), v(13, 86.5, 42)],
        [v(13, 86.5, 42), v(10, 86.5, 42), v(9.4, 86.5, 46.35), v(6.95, 86.5, 46.35)],
    ]
    path = cq.Wire.assembleEdges([cq.Edge.makeBezier(section) for section in points])
    jacket = cq.Wire.makeCircle(1.45, points[0][0], v(0, 0, 1))
    lead = cq.Solid.sweep(jacket, [], path, True, False)
    assert lead.isValid()
    return lead
