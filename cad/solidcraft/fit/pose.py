"""Rotate between the screen-aligned design and the assembled desk coordinates."""
import math

TILT = 5
PIVOT = 44
SUPPORTS = [(-36, 20), (36, 20), (0, 56)]


def pitch(point, degrees):
    x, y, z = point
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return (x, PIVOT+(y-PIVOT)*c-z*s, (y-PIVOT)*s+z*c)


def screen(point):
    return pitch(point, TILT)


def desk(point):
    return pitch(point, -TILT)
