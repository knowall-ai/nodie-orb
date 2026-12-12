"""Rounded B with integral feet and the discrete-audio fit envelopes (SolidCraft 0.61)."""
import json
from build import CLI, ROOT, Model, computer, display, run
from rounded import cover, collar, perforations

STEM = ROOT / 'B-moulded'


def housing(m):
    # Join the feet to the outside before hollowing so the bore remains continuous.
    axis = {'type': 'world', 'axis': 'Y'}
    m.add('sketch.create', name='Outer', plane='XY')
    m.add('sketch.arc.three_point', start=[70, 12.48], through=[69.5, 52.64], end=[54, 94])
    m.add('sketch.line', points=[[54, 94], [0, 94], [0, 12.48], [70, 12.48]])
    m.add('sketch.finish')
    m.add('solid.revolve', name='Shell', sketch='Outer', axis=axis, angle=360,
          operation='new', body_name='Housing')
    m.colors['Housing'] = '#2b2e34'
    for side in [-1, 1]:
        x = side * 29
        name = 'Left foot' if side < 0 else 'Right foot'
        m.add('sketch.create', plane='XY', offset=-76, name=name)
        m.add('sketch.slot.overall', p0=[x, 18], p1=[x, 66], width=18)
        m.add('sketch.finish')
        m.add('solid.extrude', sketch=name, distance=36, operation='join',
              targets=['Housing'], name=name+' join')
        m.add('solid.fillet', body='Housing', edges=[[x, 18, -76]], radius=4, name=name+' toe')
        m.add('solid.fillet', body='Housing', edges=[[x+9*side, 35, -60.4]], radius=2.3,
              name=name+' blend')
    m.add('sketch.create', plane='XY', name='Inside')
    m.add('sketch.arc.three_point', start=[51, 90], through=[66.5, 52.64], end=[67, 12.48])
    m.add('sketch.line', points=[[67, 12.48], [67, 10], [0, 10], [0, 96], [51, 96], [51, 90]])
    m.add('sketch.finish')
    m.add('solid.revolve', name='Hollow', sketch='Inside', axis=axis, angle=360,
          operation='cut', targets=['Housing'])
    perforations(m, 94)


def electronics(m):
    computer(m)
    # Shift the speaker forward of the USB-C recess. The circular seat avoids
    # the interference of the old rectangular shelf corners with the taper.
    m.cyl('3968 driver', 40.2, 21.5, [0, 65.5, -49], axis='Z', color='#ce7543')
    m.cyl('Driver baffle', 43, 2.5, [0, 65.5, -51.5], axis='Z', color='#495762')
    m.cut_cyl('Baffle aperture', 34, 4, [0, 65.5, -52], axis='Z', target='Driver baffle')
    m.cyl('Driver throat', 37, 2, [0, 65.5, -53.5], axis='Z', color='#495762')
    m.cut_cyl('Throat bore', 34, 4, [0, 65.5, -55], axis='Z', target='Driver throat')
    m.box('Amp shelf', [23, 29, 2], [-30, 74.5, -5], color='#495762')
    m.box('MAX98357A 3006', [19.4, 17.8, 3], [-30, 73, -2.5], color='#287caf')
    m.box('Amp terminal space', [20, 18, 11], [-30, 73, 4.5], color='#72a4b5')
    m.box('3367 USB mic', [18.3, 7, 22.2], [0, 61, 50.9], color='#e6ae49')
    m.box('Mic USB extension space', [20, 14, 24], [0, 61, 27.8], color='#967958')


def build():
    m = Model()
    collar(m)
    housing(m)
    cover(m, 94, 51)
    display(m)
    electronics(m)
    save_and_check(m, STEM)


def save_and_check(m, stem):
    m.finish()
    script, sc, step = (stem.with_suffix(ext) for ext in ('.json', '.sc', '.step'))
    script.write_text(json.dumps(dict(commands=m.commands), indent=2)+'\n')
    native = run('run', script, '--save', sc, '--out', step)
    print('Saved', sc, step, flush=True)
    body = next(b for b in native['bodies'] if b['name']=='Housing')
    assert body['kernel']['shells'] == 1
    supports = [b for b in native['bodies'] if b['name'].startswith('Foot ')] or [body]
    assert all(abs(b['bbox']['min'][2]+76)<1e-5 for b in supports)
    exchange = run('eval', step)
    for data in [native, exchange]:
        assert len(data['bodies']) == len(m.colors)
        assert all(b['closed'] and b['volume_mm3']>0 for b in data['bodies'])
    print('STEP and native bodies', len(m.colors), flush=True)
    report = run('exec', '--in', sc, 'inspect.interference',
                 json.dumps(dict(bodies=list(m.colors), budget_s=180)))
    report['closed_bodies_sc_step'] = [len(d['bodies']) for d in [native, exchange]]
    report['housing'] = body
    if supports != [body]:
        report['feet'] = supports
    stem.with_suffix('.checks.json').write_text(json.dumps(report, indent=2)+'\n')
    print('Overlaps', report['interferences'], 'unchecked', report['unchecked'])
    assert not any(report[k] for k in ('count','unchecked','budget_exceeded','pairs_not_checked','truncated'))


if __name__ == '__main__':
    build()
