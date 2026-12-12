"""Rounded Nodie B with three separate ball feet and a split mains-adaptor lead insert."""
from pose import TILT, PIVOT, SUPPORTS, screen
from build import ROOT, Model, display
from rounded import cover, rounded, sleeve
from moulded import electronics, save_and_check


def feet(m):
    names = []
    for i, (x, y) in enumerate(SUPPORTS, 1):
        name = f'Foot {i}'
        names.append(name)
        m.feature('solid.sphere', name, '#15171a', None, center=screen((x, y, -66)), radius=12.5)
    # Subtract the same swept outside surface as the rounded B sleeve.
    m.add('sketch.create', plane='XY', name='Seat envelope')
    m.add('sketch.arc.three_point', start=[70,12.48], through=[69.5,52.64], end=[54,94])
    m.add('sketch.line', points=[[54,94],[0,94],[0,12.48],[70,12.48]])
    m.add('sketch.finish')
    m.add('solid.revolve', sketch='Seat envelope', axis={'type':'world','axis':'Y'},
          angle=360, operation='cut', targets=names, name='Conformal seats')
    # The entire electronics stack follows the screen. Trim all three soles
    # in desk coordinates AFTER pitching the body, so each flat stays level.
    m.add('solid.move', bodies=list(m.colors), axis=[1,0,0], origin=[0,PIVOT,0],
          angle=-TILT, name='Desk angle')
    for name, (x, y) in zip(names, SUPPORTS):
        m.cut_box(name+' flat', [28, 28, 10], [x, y, -81], target=name)


def insert(m):
    # Split along X for assembly on an already terminated DC lead.
    for side, sign in [('Left', -1), ('Right', 1)]:
        name = side+' insert'
        rounded(m, name, 21.6, 12.6, 4.8, 89, 5)
        m.cut_cyl(name+' bore', 5.4, 7, [0,88,-22], target=name)
        m.cut_box(name+' split', [16,8,17], [-sign*7.96,91,-22], target=name)


def build():
    m = Model()
    sleeve(m, 94, 51)
    cover(m, 94, 51, socket=False)
    insert(m)
    display(m)
    electronics(m)
    feet(m)
    save_and_check(m, ROOT/'B-tripod')


if __name__ == '__main__':
    build()
