"""Models made for this game: people, road vehicles, stone boats, tea, stones, trees, buildings and animals of Sylhet. Same kit and rules as boats.py and props.py."""
from kit import *
from boats import person, longtail, oar
R = random.Random
A = lambda n, g: Asset(n, g)
def one(n, m, g, **e):
    a = A(n, g); a.part(n+'_mesh', m); [a.empty(k, v) for k, v in e.items()]; return a
cs = lambda i, n, r: (r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n))
HIP = .82; HZ = HIP+.87
# ---------------------------------------------------------------- people: the kit's two bodies in other clothes
def dress(name, base, swap, drop=(), extra=None):
    def f():
        a = person(base); a.name = name; a.nodes = [q for q in a.nodes if q[0] not in drop]
        for _, m, _, _ in a.nodes: m.c = [swap.get(c, c) for c in m.c]
        if extra: extra(a)
        return a
    return f
def basket_parts(a, strap=True):
    m = M(); n = 10; z0 = HIP+.02
    m.loft([[(cs(i, n, r)[0], .36+cs(i, n, r)[1]*.82, z) for i in range(n)] for r, z in ((.17, z0), (.23, z0+.2), (.27, z0+.46), (.285, z0+.5))], 'bamboo', close=True, colfn=lambda j, i: 'bamboo' if (i+j) % 2 else 'rope'); m.quad([(cs(i, n, .17)[0], .36+cs(i, n, .17)[1]*.82, z0) for i in range(n)], 'wood_l')
    if strap: [m.tube([(s*.22, .3, z0+.46), (s*.2, .12, HZ+.02), (s*.12, -.15, HZ+.12)], .018, 'gamcha2', 4) for s in (1, -1)]
    a.part('basket', m, (0, .36, z0), 'torso'); m = M(); m.ball((0, .36, z0+.47), .255, 'tea_top', 8, 5, (1, .82, .55), .25, 3); [m.ball((R(i).uniform(-.14, .14), .36+R(i+9).uniform(-.1, .1), z0+.58), .07, 'tea', 5, 4) for i in range(5)]; a.part('leaf', m, (0, .36, z0+.36), 'torso')
def head_cloth(c, c2):
    def f(a):
        m = M(); n = 9; m.loft([[(cs(i, n, r)[0], cs(i, n, r)[1]*1.04+.03, HZ+z) for i in range(n)] for r, z in ((.215, .03), (.222, .1), (.19, .2), (.03, .245))], c, close=True, colfn=lambda j, i: c2 if j == 0 else c); m.loft([[(-.17, .17, HZ+.08), (0, .235, HZ+.08), (.17, .17, HZ+.08)], [(-.2, .2, HZ-.16), (0, .27, HZ-.16), (.2, .2, HZ-.16)], [(-.15, .19, HIP+.5), (0, .23, HIP+.48), (.15, .19, HIP+.5)]], c); a.part('head_cloth', m, (0, 0, HZ), 'head')
    return f
def both(*fs): return lambda a: [f(a) for f in fs]
def vest(c='vest'):
    def f(a):
        m = M(); m.box((0, 0, HIP+.3), (.5, .4, .42), c, top=.94); [m.box((s*.12, -.205, HIP+.3), (.04, .02, .42), 'gamcha2') for s in (1, -1)]; a.part('life_vest', m, (0, 0, HIP), 'torso')
    return f
def cap(c):
    def f(a):
        m = M(); n = 9; m.loft([[(cs(i, n, r)[0], cs(i, n, r)[1]+.02, HZ+z) for i in range(n)] for r, z in ((.2, .08), (.195, .17), (.03, .235))], c, close=True); m.box((0, -.25, HZ+.085), (.24, .17, .025), c); a.part('cap', m, (0, 0, HZ), 'head')
    return f
def headlamp(a): m = M(); m.cyl((0, -.19, HZ+.12), (0, -.24, HZ+.12), .045, .055, 'black', 7); m.cyl((0, -.24, HZ+.12), (0, -.245, HZ+.12), .045, .045, 'lamp', 7); a.part('headlamp', m, (0, 0, HZ), 'head'); a.empty('beam', (0, -.26, HZ+.12), 'head')
def mask(a): m = M(); m.box((0, -.09, HZ-.07), (.36, .24, .17), 'grey_w', top=.92); m.box((0, .04, HZ+.13), (.38, .38, .11), 'grey_d', top=.85); a.part('cloth_mask', m, (0, 0, HZ), 'head')
def trousers(c='jeans', shoe='black'):
    def f(a):
        a.nodes = [q for q in a.nodes if q[0] not in ('lower_stand', 'leg_l', 'leg_r')]; m = M(); m.cyl((0, 0, HIP-.14), (0, 0, HIP+.07), .215, .215, c, 9); a.part('lower_stand', m, (0, 0, HIP))
        for s, nm in ((1, 'leg_l'), (-1, 'leg_r')): m = M(); m.cyl((s*.115, 0, .1), (s*.115, 0, HIP-.06), .085, .12, c, 7); m.box((s*.115, -.05, .05), (.13, .29, .1), shoe); a.part(nm, m, (s*.115, 0, HIP))
    return f
MAN = ('hat_mathal', 'hat_gamcha', 'gamcha_shoulder')
folk = [
 dress('picker_woman', 'majhi_woman', {'sari': 'sari_r', 'sari2': 'sari_y'}, ('hat_mathal', 'hat_gamcha'), both(head_cloth('sari_y', 'sari_r'), basket_parts)),
 dress('picker_woman_b', 'majhi_woman', {'sari': 'sari_g', 'sari2': 'marigold'}, ('hat_mathal', 'hat_gamcha'), both(head_cloth('cream', 'sari_g'), basket_parts)),
 dress('picker_man', 'majhi', {'lungi': 'green_d', 'lungi2': 'cream'}, ('gamcha_shoulder',), basket_parts),
 dress('keeper', 'majhi', {'genji': 'keeper', 'lungi': 'jeans', 'lungi2': 'jeans'}, MAN, both(trousers(), headlamp)),
 dress('keeper_woman', 'majhi_woman', {'sari': 'keeper', 'sari2': 'cream'}, ('hat_mathal', 'hat_gamcha'), headlamp),
 dress('thief', 'fisherman', {'blue_l': 'grey_w', 'green_d': 'grey_d', 'cream': 'grey_w'}, MAN, mask),
 dress('tourist_man', 'majhi', {'genji': 'shirt', 'lungi': 'jeans', 'lungi2': 'jeans'}, MAN, both(trousers(), vest(), cap('navy'))),
 dress('tourist_woman', 'majhi_woman', {'sari': 'kameez', 'sari2': 'cream'}, ('hat_mathal', 'hat_gamcha'), vest()),
 dress('tourist_man_b', 'majhi', {'genji': 'shirt2', 'lungi': 'jeans', 'lungi2': 'jeans'}, MAN, trousers('bark')),
 dress('tourist_woman_b', 'majhi_woman', {'sari': 'kameez2', 'sari2': 'kameez2'}, ('hat_mathal', 'hat_gamcha')),
 dress('driver', 'majhi', {'genji': 'shirt', 'lungi': 'jeans', 'lungi2': 'jeans'}, ('hat_mathal', 'hat_gamcha'), trousers()),
 dress('stall_keeper', 'fisherman', {'blue_l': 'cream', 'green_d': 'lungi', 'cream': 'lungi2'}, ('hat_mathal',))]
# ---------------------------------------------------------------- road vehicles: front at -Y, wheels on the ground
def wheel(m, x, y, r, w=.16, hub='steel'): m.cyl((x-w/2, y, r), (x+w/2, y, r), r, r, 'black', 10); m.cyl((x-w/2-.01, y, r), (x+w/2+.01, y, r), r*.5, r*.5, hub, 8)
def cng():
    a = A('cng', 'vehicles'); m = M(); g = 'cng'
    m.box((0, .5, .62), (1.3, 1.5, .5), g, cols=None); m.box((0, -.55, .42), (1.16, .8, .14), 'cng_d'); m.box((0, 1.05, .95), (1.3, .5, .3), g)
    m.loft([[(x*1.0, y, z) for x in (-w, w)] for w, y, z in ((.5, -.92, .42), (.42, -1.2, .62), (.45, -1.16, .98), (.52, -.98, 1.12))], g); m.box((0, -1.02, .74), (.78, .34, .5), g, top=.9)
    m.loft([[(-.5, -.98, 1.12), (.5, -.98, 1.12)], [(-.52, -.74, 1.72), (.52, -.74, 1.72)]], 'glass'); [m.tube([(s*.52, -.98, 1.1), (s*.54, -.74, 1.74)], .035, 'black', 4) for s in (1, -1)]
    m.loft([[(x, y, z) for x, z in ((-.66, .98), (-.64, 1.62), (-.5, 1.8), (0, 1.86), (.5, 1.8), (.64, 1.62), (.66, .98))] for y in (.42, 1.28)], 'canvas'); m.loft([[(x, y, z) for x, z in ((-.62, 1.62), (-.5, 1.8), (0, 1.86), (.5, 1.8), (.62, 1.62))] for y in (-.78, .45)], 'canvas'); m.quad([(-.64, 1.28, .98), (.64, 1.28, .98), (.5, 1.28, 1.8), (-.5, 1.28, 1.8)], 'canvas')
    for s in (1, -1): [m.tube([(s*.655, -.28, z), (s*.655, .44, z)], .016, 'steel', 3) for z in (.78, .98, 1.18, 1.38)]; [m.tube([(s*.655, y, .62), (s*.64, y, 1.62)], .02, 'steel', 3) for y in (-.3, .06, .44)]
    m.box((0, .62, .9), (1.15, .5, .12), 'red_d'); m.box((0, .95, 1.2), (1.15, .12, .5), 'red_d'); m.box((0, -.3, .78), (.6, .34, .12), 'black'); m.cyl((0, -1.2, .82), (0, -1.26, .82), .1, .1, 'lamp', 8); [m.box((s*.5, 1.31, .86), (.12, .03, .1), 'sig_red') for s in (1, -1)]; m.box((0, 1.31, .66), (.5, .03, .14), 'white'); m.box((0, -1.06, 1.0), (.4, .05, .1), 'white')
    a.part('body', m)
    for nm, x, y in (('wheel_f', 0, -1.02), ('wheel_l', .56, .78), ('wheel_r', -.56, .78)): w = M(); wheel(w, x, y, .25, .12); a.part(nm, w, (x, y, .25))
    h = M(); h.tube([(-.3, -.72, 1.06), (.3, -.72, 1.06)], .022, 'black', 5); h.cyl((0, -.72, 1.05), (0, -.95, .7), .02, .02, 'black', 4); a.part('handle', h, (0, -.72, 1.05))
    for n, p in dict(seat=(0, -.26, .84), cargo_0=(-.32, .6, .96), cargo_1=(.32, .6, .96), lamp=(0, -1.28, .82), smoke=(.4, 1.35, .35)).items(): a.empty(n, p)
    return a
def truck():
    a = A('truck', 'vehicles'); m = M(); m.box((0, -2.65, 1.35), (2.1, 1.5, 1.5), 'truck_y', top=.96); m.box((0, -3.41, 1.72), (1.8, .04, .6), 'glass'); m.box((0, -3.42, 1.05), (1.9, .06, .42), 'truck_b'); m.box((0, -2.6, 2.2), (2.2, 1.7, .24), 'truck_b'); m.box((0, -3.46, .62), (2.2, .16, .24), 'steel_d'); [m.cyl((s*.8, -3.44, .95), (s*.8, -3.5, .95), .13, .13, 'lamp', 8) for s in (1, -1)]
    m.box((0, .75, .86), (1.1, 6.2, .26), 'black'); m.box((0, .85, 1.12), (2.3, 5.1, .16), 'wood_d'); [m.box((s*1.12, .85, 1.62), (.08, 5.1, .9), 'truck_y') for s in (1, -1)]; [m.box((s*1.17, .85, 1.62), (.03, 4.8, .3), 'truck_b') for s in (1, -1)]; m.box((0, 3.38, 1.62), (2.3, .08, .9), 'truck_y'); m.box((0, -1.68, 1.8), (2.3, .08, 1.3), 'truck_b'); [m.box((s*1.05, -2.6, 1.4), (.06, 1.0, .5), 'glass') for s in (1, -1)]
    a.part('body', m); w = M(); [wheel(w, s*.95, y, .46, .26) for s in (1, -1) for y in (-2.5, 1.7, 2.65)]; a.part('wheels', w); l = M(); r = R(2); [l.ball((r.uniform(-.85, .85), r.uniform(-1.4, 3.0), 1.45+r.random()*.55), .3+r.random()*.12, r.choice(('stone_w', 'stone_g', 'stone_w')), 6, 4, (1.1, 1, .8), .3, i) for i in range(46)]; a.part('load', l, (0, .8, 1.2)); a.empty('lamp', (0, -3.6, .95)); return a
def bus():
    a = A('bus', 'vehicles'); m = M(); m.box((0, 0, 1.05), (2.3, 8.6, .95), 'blue'); m.box((0, 0, 1.95), (2.26, 8.5, .85), 'glass', top=.97); m.box((0, 0, 2.5), (2.3, 8.6, .3), 'cream', top=.94); m.box((0, 0, 1.5), (2.33, 8.62, .1), 'marigold'); [m.box((s*1.13, y, 1.95), (.07, .14, .85), 'blue') for s in (1, -1) for y in (-4.2, -2.8, -1.4, 0, 1.4, 2.8, 4.2)]; m.box((0, -4.33, .7), (2.3, .1, .3), 'steel_d'); [m.cyl((s*.85, -4.3, 1.0), (s*.85, -4.36, 1.0), .14, .14, 'lamp', 8) for s in (1, -1)]; m.box((0, .4, 2.75), (1.9, 5, .22), 'steel_d'); r = R(6); [m.box((r.uniform(-.6, .6), r.uniform(-1.8, 2.6), 3.02), (.7, .8, .4), r.choice(('bamboo', 'red', 'green', 'tin'))) for _ in range(6)]
    a.part('body', m); w = M(); [wheel(w, s*1.0, y, .48, .26) for s in (1, -1) for y in (-2.9, 2.6)]; a.part('wheels', w); a.empty('lamp', (0, -4.5, 1)); return a
def laguna():
    a = A('laguna', 'vehicles'); m = M(); m.box((0, -1.35, .82), (1.4, 1.1, .7), 'truck_b', top=.95); m.box((0, -1.3, 1.45), (1.36, .9, .6), 'glass', top=.86); m.box((0, .65, .62), (1.5, 2.9, .2), 'steel_d'); [m.box((s*.72, .7, .95), (.06, 2.8, .5), 'truck_b') for s in (1, -1)]; [m.box((s*.5, .7, .9), (.34, 2.7, .1), 'red_d') for s in (1, -1)]; [m.cyl((s*.72, y, 1.1), (s*.72, y, 1.95), .025, .025, 'steel', 4) for s in (1, -1) for y in (-.6, .6, 2.0)]; m.box((0, .45, 2.0), (1.56, 3.3, .12), 'truck_y', top=.95); m.cyl((.5, -1.9, .8), (.5, -1.94, .8), .1, .1, 'lamp', 7); m.cyl((-.5, -1.9, .8), (-.5, -1.94, .8), .1, .1, 'lamp', 7); a.part('body', m); w = M(); [wheel(w, s*.62, y, .3, .16) for s in (1, -1) for y in (-1.3, 1.4)]; a.part('wheels', w); return a
def rickshaw():
    a = A('rickshaw', 'vehicles'); m = M(); m.tube([(0, -1.0, .95), (0, -.1, .5), (0, .6, .55)], .03, 'red', 4); m.tube([(0, -.95, 1.0), (0, -1.15, .35)], .025, 'steel', 4); m.tube([(-.28, -.85, 1.1), (.28, -.85, 1.1)], .02, 'steel', 4); m.box((0, -.3, .92), (.16, .26, .06), 'black'); m.tube([(0, -.3, .9), (0, -.1, .5)], .02, 'steel', 4); m.box((0, .75, .72), (.92, .5, .1), 'red'); m.box((0, 1.02, 1.0), (.92, .1, .5), 'kameez'); m.box((0, .42, .42), (.86, .34, .05), 'wood'); [m.box((s*.46, .75, .9), (.06, .5, .26), 'sig_yellow') for s in (1, -1)]; m.loft([[(x, y, z) for x, z in ((-.5, .95), (-.46, 1.6), (0, 1.78), (.46, 1.6), (.5, .95))] for y in (1.1, .78, .5)], 'blue', colfn=lambda j, i: ('blue', 'marigold')[j % 2]); a.part('body', m); w = M()
    for x, y in ((0, -1.12), (.5, .72), (-.5, .72)): w.cyl((x-.025, y, .36), (x+.025, y, .36), .36, .36, 'black', 12); w.cyl((x-.03, y, .36), (x+.03, y, .36), .31, .31, 'steel', 12)
    a.part('wheels', w); a.empty('seat', (0, -.3, .95)); a.empty('cargo_0', (0, .72, .78)); return a
VEH = [cng, truck, bus, laguna, rickshaw]
# ---------------------------------------------------------------- boats
def tourist_nouka():
    a = A('tourist_nouka', 'boats'); m = M(); hull(m, 11.5, [(0, 1.0), (.15, 1.7), (.5, 1.95), (.85, 1.3), (1, .12)], [(0, .12), (.2, -.2), (.5, -.26), (.8, -.14), (1, .75)], [(0, .75), (.25, .5), (.55, .48), (.8, .62), (1, 1.35)], n=18, floor=-.05, col='green', band='marigold', wl=.05)
    for i, y in enumerate((2.6, 1.5, .4, -.7, -1.8, -2.9)): m.box((0, y, .42), (1.55 if abs(y) < 2 else 1.3, .34, .07), ('red', 'blue', 'marigold')[i % 3])
    m.box((0, 4.4, .6), (1.2, 1.0, .06), 'wood_l'); m.cyl((0, -5.1, 1.2), (0, -5.1, 1.95), .03, .03, 'bamboo', 5); m.add([(0, -5.1, 1.95), (0, -5.1, 1.6), (0, -4.5, 1.78)], [(0, 1, 2)], 'sig_red'); a.part('hull', m); longtail(a, (0, 3.5, .12), 3.8)
    for n, p in dict(seat=(-.35, 4.35, .65), cargo_0=(-.4, 1.5, .47), cargo_1=(.4, 1.5, .47), cargo_2=(-.4, .4, .47), cargo_3=(.4, .4, .47), cargo_4=(-.4, -.7, .47), cargo_5=(.4, -.7, .47), cargo_6=(-.35, -1.8, .47), cargo_7=(.35, -1.8, .47), bow=(0, -3.8, .5), hook=(.7, -2.6, .6), lamp=(0, -5.1, 1.7), wake_l=(.9, 5, 0), wake_r=(-.9, 5, 0)).items(): a.empty(n, p)
    a2 = M(); r = R(8); [a2.ball((r.uniform(-.55, .55), r.uniform(-3.6, -1.4), .32+r.random()*.2), .22+r.random()*.1, r.choice(('stone_w', 'stone_g')), 6, 4, (1.1, 1, .8), .3, i) for i in range(16)]; a.part('load', a2, (0, -2.5, .1)); return a
def barki():
    a = A('barki', 'boats'); m = M(); hull(m, 9.6, [(0, .35), (.18, 1.15), (.5, 1.45), (.82, 1.05), (1, .1)], [(0, .3), (.2, -.14), (.5, -.22), (.8, -.12), (1, .42)], [(0, .62), (.25, .34), (.5, .3), (.8, .38), (1, .8)], n=16, floor=-.1, col='wood_d', lip='tar', wl=.04); [m.box((0, y, .24), (1.2, .16, .05), 'wood') for y in (3.2, 2.2, -2.4, -3.2)]; a.part('hull', m)
    l = M(); r = R(3); [l.ball((r.uniform(-.42, .42), r.uniform(-2.0, 1.8), .22+r.random()*.26), .2+r.random()*.1, r.choice(('stone_w', 'stone_g', 'stone_w')), 6, 4, (1.1, 1, .8), .3, i) for i in range(30)]; a.part('load', l, (0, 0, .0)); p = M(); p.cyl((0, 0, -1.2), (0, 0, 2.6), .03, .03, 'bamboo', 5); p.xf(Matrix.Translation((.5, 3.2, .9)) @ Matrix.Rotation(.35, 4, 'X')); a.part('pole', p, (.5, 3.2, .9))
    for n, q in dict(seat=(0, 3.5, .32), crew_0=(0, -3.0, .2), cargo_0=(0, 0, .1), hook=(.6, 0, .4), wake_l=(.5, 4, 0), wake_r=(-.5, 4, 0)).items(): a.empty(n, q)
    return a
BOAT = [tourist_nouka, barki]
# ---------------------------------------------------------------- tea
def tea_bush():   # one flat-topped bush. The game tints it: fresh, plucked or coarse
    m = M(); n = 8; r = R(5); ring = lambda rr, z, j: [(cs(i+j*.5, n, rr*(1+.12*(r.random()-.5)))[0], cs(i+j*.5, n, rr*(1+.12*(r.random()-.5)))[1], z+.05*(r.random()-.5)) for i in range(n)]
    a, b, c = ring(.42, .0, 0), ring(.78, .42, 0), ring(.7, .72, 1); m.loft([a, b, c], 'white', close=True, colfn=lambda j, i: 'steel' if j == 0 else 'alu'); m.add(c+[(0, 0, .8)], [(i, (i+1) % n, n) for i in range(n)], ['white' if i % 3 else 'cream' for i in range(n)]); return one('tea_bush', m, 'tea')
def shade_tree():
    m = M(); r = R(4); m.tube([(0, 0, 0), (.12, .05, 3.2), (-.05, .1, 6.6)], .16, 'bark_l', 6); 
    for i, (x, y, z, q) in enumerate(((0, .1, 7.5, 1.9), (1.6, .3, 6.9, 1.3), (-1.5, -.3, 6.7, 1.35), (.3, 1.6, 6.8, 1.2), (-.2, -1.5, 7.0, 1.2))): m.ball((x, y, z), q, ('leaf', 'leaf_l', 'leaf', 'leaf_l', 'leaf')[i], 7, 4, (1, 1, .34), .2, i); (m.cyl((0, .05, 5.4), (x*.8, y*.8, z-.2), .07, .04, 'bark_l', 4, False) if i else None)
    return one('shade_tree', m, 'tea')
def weigh_shed():
    a = A('weigh_shed', 'tea'); m = M(); m.box((0, 0, .1), (7.4, 5, .2), 'concrete'); [m.cyl((x, y, 0), (x, y, 2.9), .09, .08, 'wood_d', 6) for x in (-3.3, 0, 3.3) for y in (-2.1, 2.1)]
    for s in (1, -1): m.quad([(-4, s*2.9, 2.6), (4, s*2.9, 2.6), (4, 0, 3.9), (-4, 0, 3.9)][::s], 'tin_r'); m.quad([(-4, s*2.9, 2.55), (4, s*2.9, 2.55), (4, 0, 3.85), (-4, 0, 3.85)][::-s], 'tin')
    m.tube([(-3.3, -2.1, 2.7), (3.3, -2.1, 2.7)], .06, 'wood_d', 5); m.cyl((1.4, -2.1, 2.65), (1.4, -2.1, 2.2), .02, .02, 'steel', 4); m.cyl((1.4, -2.16, 2.0), (1.4, -2.04, 2.0), .24, .24, 'white', 12); m.cyl((1.4, -2.17, 2.0), (1.4, -2.16, 2.0), .03, .03, 'sig_red', 6); m.cyl((1.4, -2.1, 1.78), (1.4, -2.1, 1.5), .02, .02, 'steel', 4); m.box((1.4, -2.1, 1.1), (.7, .7, .5), 'bamboo', top=1.2); m.ball((1.4, -2.1, 1.35), .36, 'tea_top', 7, 4, (1, 1, .5), .2)
    m.box((-1.7, .7, .24), (3.0, 2.6, .06), 'blue_l'); m.ball((-1.7, .7, .3), 1.25, 'tea_top', 9, 4, (1, .85, .42), .2, 2); m.ball((-1.0, 1.0, .3), .8, 'tea', 8, 4, (1, .9, .42), .2, 4); m.box((2.6, .9, .55), (1.1, .7, .75), 'wood'); m.box((2.6, .9, .95), (.5, .4, .04), 'white'); m.box((0, -2.95, 3.0), (2.6, .07, .6), 'green_d'); m.box((0, -2.99, 3.0), (2.2, .02, .1), 'cream'); a.part('shed', m); a.empty('scale', (1.4, -2.6, 0)); a.empty('clerk', (2.6, 1.6, .2)); return a
def tea_factory():
    m = M(); m.box((0, 0, 2.3), (19, 8, 4.6), 'white')
    for s in (1, -1): m.quad([(-9.9, s*4.5, 4.5), (9.9, s*4.5, 4.5), (9.9, 0, 7), (-9.9, 0, 7)][::s], 'tin'); m.add([(s*9.5, -4, 4.6), (s*9.5, 4, 4.6), (s*9.5, 0, 6.8)], [(0, 1, 2)], 'white')
    [m.box((x, -4.02, 3.2), (1.5, .06, 1.3), 'glass') for x in (-8, -5.6, -3.2, 3.2, 5.6, 8)]; m.box((0, -4.03, 1.6), (2.6, .08, 3.2), 'green_d'); m.box((0, -4.05, 4.0), (5, .08, .7), 'green'); m.cyl((6.5, 2.4, 4), (6.5, 2.4, 11.5), .5, .4, 'steel_d', 9); m.box((-12.2, .5, 1.6), (5, 6, 3.2), 'cream'); m.quad([(-15, -2.8, 3.1), (-9.5, -2.8, 3.1), (-9.5, 3.8, 4.1), (-15, 3.8, 4.1)], 'tin_r'); return one('tea_factory', m, 'tea', smoke=(6.5, 2.4, 11.6))
TEA = [tea_bush, shade_tree, weigh_shed, tea_factory]
# ---------------------------------------------------------------- stones and water
def stone(name, seed, size, c):
    def f(): m = M(); m.ball((0, 0, size*.28), size, c, 8, 5, (1.15, .95, .68), .34, seed); return one(name, m, 'stones')
    return f
def stone_patch(name, seed, n=34, c=('stone_w', 'stone_w', 'stone_g')):
    def f():
        m = M(); r = R(seed)
        for i in range(n): t = r.random()*6.283; q = 3.4*math.sqrt(r.random()); s = .2+.34*r.random()**2; m.ball((q*math.cos(t), q*math.sin(t), s*.2), s, r.choice(c), 6, 4, (1.2, 1, .66), .36, seed*99+i)
        return one(name, m, 'stones')
    return f
def stone_heap():
    m = M(); r = R(11)
    for i in range(52): t = r.random()*6.283; k = r.random(); q = 1.7*math.sqrt(k); s = .22+.16*r.random(); m.ball((q*math.cos(t), q*math.sin(t), .1+(1-k)*1.1*r.uniform(.6, 1)), s, r.choice(('stone_w', 'stone_g', 'stone_w')), 6, 4, (1.15, 1, .8), .3, i)
    return one('stone_heap', m, 'stones')
def sand_mound(): m = M(); m.ball((0, 0, .1), 1.9, 'sand', 9, 4, (1.2, .9, .42), .16, 3); r = R(2); [m.ball((r.uniform(-1.4, 1.4), r.uniform(-1, 1), .35+r.random()*.25), .2, 'stone_w', 6, 4, (1.1, 1, .7), .3, i) for i in range(5)]; m.cyl((1.5, -.6, .2), (1.9, -1.1, 1.4), .03, .03, 'wood_l', 5); m.box((1.48, -.57, .14), (.26, .06, .34), 'steel', rx=.3); return one('sand_mound', m, 'stones')
def crusher_yard():
    m = M(); [m.cyl((x, y, 0), (x, y, 3.4), .1, .1, 'steel_d', 5) for x in (-3, 1) for y in (-2, 2)]; m.quad([(-3.6, -2.6, 3.3), (1.6, -2.6, 3.3), (1.6, 2.6, 4.0), (-3.6, 2.6, 4.0)], 'rust'); m.box((-1, 0, 1.2), (2.2, 1.6, 1.8), 'rust', top=1.25); m.box((2.8, 0, 2.0), (5.6, .7, .14), 'black', ry=-.42); [m.cyl((x, s*.35, 0), (x, s*.35, 1.1+(x-1)*.42), .06, .06, 'steel', 4) for x in (2, 4) for s in (1, -1)]
    r = R(4); [m.ball((7+r.uniform(-1.6, 1.6), r.uniform(-1.6, 1.6), .1+.6*r.random()), .3, 'stone_g', 6, 4, (1.1, 1, .8), .3, i) for i in range(34)]; [m.ball((-5.4+r.uniform(-1.2, 1.2), r.uniform(-1.4, 1.4), .1+.6*r.random()), .34, 'stone_w', 6, 4, (1.1, 1, .8), .3, i) for i in range(26)]; return one('crusher_yard', m, 'stones', lamp=(1.2, -2.2, 3.4))
def waterfall(name='waterfall', hgt=20, w=34, fw=5.5, seed=1):
    def f():
        a = A(name, 'stones'); r = R(seed); m = M(); nx, nz = 17, 7; slope = lambda c: 1-.88*(lambda q: q*q*(3-2*q))(min(1, max(0, (c-.34)/.66)))      # the cliff runs down into the ground at both ends
        P = [[None]*nx for _ in range(nz)]
        for j in range(nz):
            for i in range(nx): x = -w/2+w*i/(nx-1); z = hgt*j/(nz-1); c = abs(x)/(w/2); y = 1.5+2.2*math.sin(i*1.7+j)*.5+r.uniform(-.8, .8)-c*c*7+(0 if j else -.6)+z*.16; P[j][i] = (x, y, z*slope(c)+r.uniform(-.5, .5)*(j > 0))
        m.loft(P, 'bark', colfn=lambda j, i: 'fern' if (j > nz-3 and (i < 5 or i > nx-7)) or (i*7+j*3) % 11 == 0 else ('bark', 'bark_l', 'bark', 'cliff', 'cliff')[(i*3+j*2) % 5]); top = P[-1]; m.loft([top, [(x, y+5, z*.97+.6) for x, y, z in top], [(x*.96, y+11, z*.5) for x, y, z in top], [(x*.9, y+16, -.6) for x, y, z in top]], 'leaf_d')
        for i in range(22): x = w*.49*(-1+2*(i+.5)/22)+r.uniform(-.4, .4); q = top[min(nx-1, max(0, round((x/w+.5)*(nx-1))))]; m.ball((x, q[1]+r.uniform(1.5, 6), q[2]+.3), 1.3+r.random()*1.1, r.choice(('leaf', 'leaf_d', 'fern')), 7, 4, (1.1, 1.1, .85), .22, i)
        [m.ball((s*r.uniform(fw*.7, w*.5), -2.4-r.random()*2.6, .2), .8+r.random()*.8, r.choice(('stone_d', 'stone_g', 'bark_l')), 6, 4, (1.2, 1, .8), .3, i+50) for i in range(12) for s in (1, -1)]; a.part('cliff', m)
        q = M(); n = 6; q.loft([[(-fw/2*k+fw*k*i/n, -.9+z*.16-.35*math.sin(i*2.1+z), z) for i in range(n+1)] for z, k in ((.1, 1.15), (hgt*.25, 1.0), (hgt*.5, .85), (hgt*.75, .74), (hgt*.99, .66))], 'fall', colfn=lambda j, i: 'fall' if (i+j) % 3 else 'fall_d'); a.part('water', q); s = M(); [s.ball((r.uniform(-fw*.6, fw*.6), -1.6+r.uniform(-.9, .6), .1), .5+r.random()*.5, 'fall', 6, 4, (1.2, 1, .5), .2, i) for i in range(12)]; a.part('foam', s); a.empty('spray', (0, -2, .6)); return a
    return f
def lily(): 
    m = M(); r = R(6)
    for i in range(24): t = r.random()*6.283; q = 2.6*math.sqrt(r.random()); x, y, s = q*math.cos(t), q*math.sin(t), .22+.16*r.random(); m.add([(x, y, .05)]+[(x+s*math.cos(k*.95+.3), y+s*math.sin(k*.95+.3), .07) for k in range(7)], [(0, k+1, k+2) for k in range(6)], r.choice(('leaf', 'leaf_d', 'leaf_l')))
    for i in range(9): t = r.random()*6.283; q = 2.3*math.sqrt(r.random()); m.cyl((q*math.cos(t), q*math.sin(t), .05), (q*math.cos(t), q*math.sin(t), .3), .04, .16, 'lily', 6)
    return one('lily_patch', m, 'stones')
def rope(): m = M(); pts = [(-6+i, .12*math.sin(i), .07) for i in range(13)]; m.tube(pts, .03, 'rope', 3); [m.ball(p, .17, 'sig_red' if i % 2 else 'white', 6, 4) for i, p in enumerate(pts)]; return one('rope_floats', m, 'stones')
STONE = [stone('stone_a', 1, 1.0, 'stone_w'), stone('stone_b', 2, .72, 'stone_g'), stone('stone_c', 5, 1.5, 'stone_w'), stone('boulder_dark', 8, 1.8, 'stone_d'), stone_patch('stone_patch_a', 1), stone_patch('stone_patch_b', 2, 24), stone_patch('pebble_patch', 3, 46, ('stone_g', 'stone_w', 'sand')), stone_heap, sand_mound, crusher_yard, waterfall(), waterfall('waterfall_small', 12, 24, 2.6, 4), lily, rope]
# ---------------------------------------------------------------- trees
def hijal(name, seed, c=('leaf', 'leaf_d', 'mangrove')):
    def f():
        m = M(); r = R(seed); k = r.randint(3, 4)
        for q in range(k):
            t = q*2*math.pi/k+r.random(); x, y = math.cos(t), math.sin(t); b = .9+r.random()*.5; m.tube([(x*.35, y*.35, -2.2), (x*.55*b, y*.55*b, .5), (x*.9*b+y*.3, y*.9*b-x*.3, 1.9), (x*1.5*b, y*1.5*b, 3.1)], .15, 'bark', 5); m.tube([(x*.9*b+y*.3, y*.9*b-x*.3, 1.9), (x*.5-y*.7, y*.5+x*.7, 3.0)], .09, 'bark', 4); m.ball((x*1.6*b, y*1.6*b, 3.7), 1.35+r.random()*.4, c[q % 3], 7, 5, (1.1, 1.1, .68), .26, seed*9+q)
        m.ball((0, 0, 4.3), 1.6, c[0], 7, 5, (1.1, 1.1, .7), .24, seed); return one(name, m, 'trees')
    return f
def bamboo():
    m = M(); r = R(3)
    for i in range(17):
        t = r.random()*6.283; q = .8*math.sqrt(r.random()); x, y = q*math.cos(t), q*math.sin(t); h = 5.5+r.random()*3; l = .5+q; pts = [(x+math.cos(t)*l*s*s*1.6, y+math.sin(t)*l*s*s*1.6, h*(s-.12*s**4)) for s in (0, .35, .7, 1)]; m.tube(pts, .055, r.choice(('leaf_l', 'bamboo', 'palm')), 4)
        for s in (.6, .78, .95): p = [pts[2][k]+(pts[3][k]-pts[2][k])*((s-.6)/.4) for k in range(3)]; u = r.random()*6.283; m.add([(p[0], p[1], p[2]), (p[0]+.9*math.cos(u-.3), p[1]+.9*math.sin(u-.3), p[2]-.35), (p[0]+1.1*math.cos(u), p[1]+1.1*math.sin(u), p[2]-.1), (p[0]+.9*math.cos(u+.3), p[1]+.9*math.sin(u+.3), p[2]-.4)], [(0, 1, 2, 3)], r.choice(('palm', 'leaf_l', 'leaf')))
    return one('bamboo_clump', m, 'trees')
def tall(name, seed, h, c):
    def f():
        m = M(); r = R(seed); m.tube([(0, 0, 0), (.1, 0, h*.35), (-.05, .1, h*.72)], .3, 'bark_l' if seed % 2 else 'bark', 7); [m.add([(0, 0, 1.6), (1.0*math.cos(t), 1.0*math.sin(t), -.1), (.5*math.cos(t+.35), .5*math.sin(t+.35), -.1)], [(0, 1, 2)], 'bark') for t in (0, 1.6, 3.1, 4.7)]
        for i in range(8): t = i*.9; q = 0 if not i else 1.5+r.random()*.8; m.ball((q*math.cos(t), q*math.sin(t), h*(.98 if not i else r.uniform(.68, .9))), 1.5+r.random()*.6, c[i % len(c)], 7, 5, (1, 1, .74), .24, seed*9+i)
        return one(name, m, 'trees')
    return f
def fern():
    m = M(); r = R(7)
    for i in range(13): t = r.random()*6.283; L = .7+r.random()*.6; x, y = r.uniform(-.7, .7), r.uniform(-.7, .7); w = .16; m.loft([[(x+math.cos(t)*L*s-math.sin(t)*w*k, y+math.sin(t)*L*s+math.cos(t)*w*k, .1+.75*math.sin(s*2.2)), (x+math.cos(t)*L*s+math.sin(t)*w*k, y+math.sin(t)*L*s-math.cos(t)*w*k, .1+.75*math.sin(s*2.2))] for s, k in ((0, .4), (.45, 1), (1, .1))], r.choice(('fern', 'leaf', 'leaf_l')))
    return one('fern_clump', m, 'trees')
def shimul():
    m = M(); r = R(9); m.tube([(0, 0, 0), (.05, 0, 3), (0, .1, 7.6)], .26, 'bark_l', 7)
    for k in range(9):
        t = k*2.4; z = 3.2+k*.48; L = 3.5-k*.24; e = (L*math.cos(t), L*math.sin(t), z+.9); m.cyl((0, 0, z), e, .09, .04, 'bark_l', 4, False)
        for j in range(6): s = .4+.13*j; m.ball((e[0]*s+r.uniform(-.3, .3), e[1]*s+r.uniform(-.3, .3), z+.9*s+r.uniform(.05, .35)), .24+r.random()*.14, r.choice(('blossom', 'blossom', 'sig_red')), 6, 4, (1, 1, .8), .3, k*9+j)
    return one('shimul_tree', m, 'trees')
def pineapple():
    m = M(); r = R(5)
    for i in range(5):
        for j in range(3):
            x, y = -2+i, -1+j
            for k in range(7): t = k*.9+i; m.add([(x-.05*math.sin(t), y+.05*math.cos(t), .05), (x+.05*math.sin(t), y-.05*math.cos(t), .05), (x+.45*math.cos(t), y+.45*math.sin(t), .42)], [(0, 1, 2)], r.choice(('leaf_l', 'leaf', 'fern')))
            if (i+j) % 2: m.ball((x, y, .42), .14, 'marigold', 6, 4, (1, 1, 1.4)); m.cyl((x, y, .58), (x, y, .8), .09, .02, 'leaf', 5)
    return one('pineapple_row', m, 'trees')
TREE = [hijal('hijal_tree', 1), hijal('koroch_tree', 4, ('leaf_d', 'leaf', 'leaf')), hijal('koroch_tree_b', 7, ('leaf', 'fern', 'leaf_d')), bamboo, tall('forest_tree', 1, 11, ('leaf_d', 'leaf', 'mangrove')), tall('forest_tree_b', 4, 8.5, ('leaf', 'fern', 'leaf_d')), fern, shimul, pineapple]
# ---------------------------------------------------------------- places and buildings
def job_board():
    m = M(); [m.cyl((x, 0, 0), (x, 0, 2.5), .07, .06, 'wood_d', 5) for x in (-1.15, 1.15)]; m.box((0, 0, 1.5), (2.5, .1, 1.35), 'wood'); m.box((0, -.06, 1.5), (2.3, .02, 1.15), 'green_d'); [m.quad([(-1.6, s*.5, 2.4), (1.6, s*.5, 2.4), (1.6, 0, 2.8), (-1.6, 0, 2.8)][::s], 'tin_r') for s in (1, -1)]; r = R(2); [m.box((x, -.085, z), (.46, .02, .36), r.choice(('white', 'cream', 'sig_yellow')), ry=r.uniform(-.08, .08)) for x in (-.75, 0, .75) for z in (1.25, 1.75)]; return one('job_board', m, 'places')
def tea_stall():
    a = A('tea_stall', 'places'); m = M(); [m.cyl((x, y, 0), (x, y, 2.4), .06, .06, 'bamboo', 5) for x in (-1.7, 1.7) for y in (-1.1, 1.1)]; m.quad([(-2.1, -1.8, 2.2), (2.1, -1.8, 2.2), (2.0, 1.4, 2.75), (-2.0, 1.4, 2.75)], 'tin_r'); m.quad([(-2.1, -1.8, 2.16), (2.1, -1.8, 2.16), (2.0, 1.4, 2.71), (-2.0, 1.4, 2.71)][::-1], 'tin'); m.box((0, -.7, .55), (3.2, .7, 1.1), 'wood'); m.box((0, -.7, 1.12), (3.4, .86, .06), 'wood_l'); m.box((0, 1.12, 1.4), (3.4, .06, 1.6), 'bamboo')
    m.cyl((-1, -.7, 1.15), (-1, -.7, 1.45), .2, .17, 'alu', 8); m.cyl((-1, -.7, 1.45), (-1, -.7, 1.5), .06, .05, 'black', 6); m.cyl((-.82, -.7, 1.3), (-.6, -.7, 1.42), .03, .02, 'alu', 5)
    for k in range(4): [m.cyl((-.2+k*.28, -.82, 1.15+i*.045), (-.2+k*.28, -.82, 1.195+i*.045), .07, .07, c, 7) for i, c in enumerate(('rust', 'marigold', 'sari_r', 'cream', 'tea', 'orange', 'wood_d')[:7 if k == 1 else 4])]
    [m.ball((1.2+.09*math.cos(i), -1.0+.09*math.sin(i*2), 1.9-i*.05), .06, 'sig_yellow', 5, 3, (1, 1, 2)) for i in range(7)]; m.box((.4, -2.2, .42), (2.6, .36, .06), 'wood_l'); [m.box((x, -2.2, .2), (.08, .3, .4), 'wood_d') for x in (-.7, 1.5)]; m.box((1.2, 1.05, 1.85), (1.1, .05, .5), 'red'); a.part('stall', m); a.empty('keeper', (0, .2, 0)); a.empty('bench', (.4, -2.2, .45)); a.empty('lamp', (0, -1.4, 2.1)); return a
def cng_pump():
    m = M(); [m.cyl((x, 0, 0), (x, 0, 4), .2, .2, 'white', 8) for x in (-2.6, 2.6)]; m.box((0, 0, 4.2), (8.4, 5.4, .5), 'cng'); m.box((0, 0, 4.2), (8.5, 5.5, .16), 'white'); m.box((0, 0, .1), (6.8, 1.6, .2), 'concrete')
    for x in (-1.1, 1.1): m.box((x, 0, .95), (.8, .6, 1.5), 'white'); m.box((x, -.31, 1.3), (.56, .03, .4), 'black'); m.box((x, 0, 1.75), (.84, .64, .14), 'cng'); m.tube([(x+.42, -.1, 1.2), (x+.62, -.2, .6), (x+.42, -.2, .9)], .03, 'black', 4)
    m.box((0, 5.4, 1.6), (6, 3, 3.2), 'cream'); m.box((0, 5.4, 3.3), (6.4, 3.4, .2), 'concrete_d'); m.box((-1.3, 3.88, 1.3), (1.2, .05, 2.2), 'blue'); m.box((1.3, 3.88, 1.8), (1.8, .05, 1.2), 'glass'); return one('cng_pump', m, 'places', pump=(2.4, -1.6, 0), lamp=(0, 0, 3.9))
def clock_tower():
    m = M(); m.box((0, 0, .3), (4.4, 3.2, .6), 'concrete_d'); m.box((0, 0, 3.2), (3.4, 2.2, 5.2), 'clock_r', top=.97); [m.box((x, -1.12, 3.1), (.5, .06, 4.6), 'cream') for x in (-1.45, 1.45)]; m.box((0, -1.14, 1.7), (1.2, .08, 2.2), 'wood_d'); m.cyl((0, -1.05, 4.55), (0, -1.2, 4.55), .92, .92, 'white', 16); m.cyl((0, -1.2, 4.55), (0, -1.22, 4.55), .98, .98, 'black', 16); m.cyl((0, -1.22, 4.55), (0, -1.24, 4.55), .86, .86, 'white', 16); m.box((0, -1.26, 4.8), (.07, .03, .55), 'black'); m.box((.2, -1.26, 4.55), (.42, .03, .07), 'black'); m.box((0, 0, 5.9), (3.7, 2.5, .24), 'cream'); m.loft([[(-1.8, y, 6.0+z) for y, z in ((-1.15, 0), (-.8, .55), (0, .85), (.8, .55), (1.15, 0))], [(1.8, y, 6.0+z) for y, z in ((-1.15, 0), (-.8, .55), (0, .85), (.8, .55), (1.15, 0))]], 'tin_r'); [m.add([(s*1.8, y, 6.0+z) for y, z in ((-1.15, 0), (-.8, .55), (0, .85), (.8, .55), (1.15, 0))], [(0, 1, 2, 3, 4)], 'tin_r') for s in (1, -1)]; return one('clock_tower', m, 'places')
def keane_bridge():      # 66 m, runs along Y. Deck at 4.6 m
    a = A('keane_bridge', 'places'); m = M(); L = 66; z0 = 4.6; m.box((0, 0, z0-.2), (6.6, L+16, .5), 'red_d'); m.box((0, 0, z0+.08), (5.4, L+16, .08), 'steel_d'); [m.box((0, y, z0+.13), (.14, 1.6, .02), 'white') for y in range(-38, 40, 5)]
    for s in (1, -1):
        x = s*3.1; m.box((x, 0, z0+.1), (.3, L+16, .5), 'red'); [m.box((x, y, z0+.75), (.07, L/3*.98, .07), 'red') for y in (-L/3, 0, L/3)]
        for k in range(3):
            c = (k-1)*L/3; h = 5.4 if k == 1 else 4.6; n = 8; arc = [(x, c-L/6+L/3*i/n, z0+h*math.sin(math.pi*i/n)**.8) for i in range(n+1)]; m.tube(arc, .2, 'red', 5); [m.tube([arc[i], (x, arc[i][1], z0)], .08, 'red', 4) for i in range(1, n)]; [m.tube([arc[i], (x, arc[i+1][1], z0)], .05, 'red', 3) for i in range(1, n-1)]
    for k in range(3): c = (k-1)*L/3; h = 5.4 if k == 1 else 4.6; [m.tube([(-3.1, c+d, z0+h*.97), (3.1, c+d, z0+h*.97)], .1, 'red', 4) for d in (-2.8, 0, 2.8)]
    for y in (-L/2, -L/6, L/6, L/2): [m.cyl((s*2.4, y, -3), (s*2.4, y, z0-.4), .8, .7, 'red_d', 8) for s in (1, -1)]; m.box((0, y, z0-.7), (6.2, 1.6, .7), 'red_d')
    a.part('bridge', m); a.empty('deck', (0, 0, z0+.12)); return a
def hanging_bridge():    # Dawki bridge, seen from Jaflong. 84 m along X
    m = M(); L = 84; z0 = 9; m.box((0, 0, z0), (L, 3, .4), 'steel_d')
    for s in (1, -1): 
        for q in (1, -1): m.tube([(s*27, q*1.8, 0), (s*27, q*1.5, z0+11)], .5, 'concrete', 6)
        m.box((s*27, 0, z0+10.6), (1, 3.6, .8), 'concrete'); m.box((s*27, 0, 2), (3, 5, 4), 'concrete_d')
    for q in (1, -1): cab = [(-42, q*1.5, z0+1), (-27, q*1.5, z0+11), (-18, q*1.5, z0+5.6), (-9, q*1.5, z0+2.4), (0, q*1.5, z0+1.4), (9, q*1.5, z0+2.4), (18, q*1.5, z0+5.6), (27, q*1.5, z0+11), (42, q*1.5, z0+1)]; m.tube(cab, .13, 'white', 4); [m.tube([(x, q*1.5, z0), (x, q*1.5, np_(cab, x))], .04, 'white', 3) for x in range(-39, 40, 3)]; m.box((0, q*1.5, z0+.8), (L, .06, .08), 'white')
    return one('hanging_bridge', m, 'places')
def np_(cab, x):
    for (a, _, u), (b, _, v) in zip(cab[:-1], cab[1:]):
        if a <= x <= b: return u+(v-u)*(x-a)/(b-a)
    return cab[-1][2]
def watchtower():
    m = M(); [m.cyl((x, y, -2), (x, y, 9.4), .2, .2, 'concrete', 6) for x in (-1.9, 1.9) for y in (-1.9, 1.9)]; [m.box((0, 0, z), (4.8, 4.8, .22), 'concrete_d') for z in (1.2, 4, 6.8, 9.5)]
    for k, z in enumerate((1.2, 4.0)): [m.box((-1.5+i*.42 if k % 2 else 1.5-i*.42, -1.2 if k % 2 else 1.2, z+.3+i*.34), (.5, 1.1, .12), 'concrete') for i in range(8)]
    for z in (4.0, 6.8): [m.box((0, s*2.35, z+.95), (4.8, .07, .08), 'sig_yellow') for s in (1, -1)]; [m.box((s*2.35, 0, z+.95), (.07, 4.8, .08), 'sig_yellow') for s in (1, -1)]; [m.cyl((x, y, z), (x, y, z+.95), .03, .03, 'white', 4) for x in (-2.35, 0, 2.35) for y in (-2.35, 2.35)]
    m.box((0, 0, 9.75), (5.3, 5.3, .24), 'tin_r', top=.4); return one('watchtower', m, 'places', view=(0, 0, 6.95))
def bamboo_bridge():
    m = M(); L = 12; pts = [(0, -L/2+L*i/10, 1.0-.5*math.sin(math.pi*i/10)) for i in range(11)]; [m.tube([(x, y, z) for _, y, z in pts], .07, 'bamboo', 5) for x in (-.24, 0, .24)]; m.tube([(-.6, y, z+1.0) for _, y, z in pts], .04, 'bamboo', 4); [m.tube([(-.7, y, -1.4), (.35, y, 1.35)], .05, 'bamboo', 4) or m.tube([(.7, y, -1.4), (-.65, y, 2.1)], .05, 'bamboo', 4) for y in (-4, 0, 4)]; return one('bamboo_bridge', m, 'places')
def steps(): m = M(); [m.box((0, -i*.6, .12+(7-i)*.24), (2.4, .66, .28), 'concrete' if i % 2 else 'concrete_d') for i in range(8)]; [m.cyl((s*1.2, -i*1.4, .3+(7-i*2.33)*.24), (s*1.2, -i*1.4, 1.3+(7-i*2.33)*.24), .04, .04, 'sig_yellow', 4) for i in range(4) for s in (1, -1)]; return one('trail_steps', m, 'places')
def rail(): m = M(); [m.box((0, -7.6+i*.8, .06), (2.2, .24, .12), 'wood_d') for i in range(20)]; [m.box((s*.5, 0, .18), (.08, 16, .12), 'rust') for s in (1, -1)]; return one('rail_track', m, 'places')
def milestone(): m = M(); m.box((0, 0, .45), (.5, .22, .9), 'white'); m.cyl((0, .11, .9), (0, -.11, .9), .25, .25, 'sig_yellow', 10); m.box((0, -.12, .55), (.3, .02, .06), 'black'); m.box((0, -.12, .4), (.2, .02, .06), 'black'); return one('milestone', m, 'places')
def border_pillar(): m = M(); m.box((0, 0, .2), (1, 1, .4), 'concrete_d'); m.box((0, 0, 1), (.5, .5, 1.6), 'white', top=.7); m.box((0, 0, 1.0), (.47, .47, .2), 'sig_red', top=.95); return one('border_pillar', m, 'places')
def umbrella(c, c2):
    def f(): m = M(); m.cyl((0, 0, 0), (0, 0, 2.3), .04, .04, 'white', 5); n = 10; m.loft([[(*cs(i, n, r), z) for i in range(n)] for r, z in ((1.5, 1.9), (.8, 2.25), (.02, 2.42))], c, close=True, colfn=lambda j, i: c if i % 2 else c2); m.box((.8, .1, .3), (.6, 1.5, .08), 'wood_l'); m.box((.8, .75, .5), (.6, .08, .5), 'wood_l', rx=-.4); return one('umbrella_'+c, m, 'places')
    return f
def footbridge_sign(): m = M(); m.cyl((0, 0, 0), (0, 0, 2.2), .05, .05, 'wood_d', 5); [m.box((s*.35, -.05, z), (1.1, .05, .28), c, rz=0) for s, z, c in ((1, 1.95, 'green'), (-1, 1.6, 'cream'), (1, 1.25, 'green'))]; return one('trail_sign', m, 'places')
def stalls():
    m = M(); r = R(8)
    for k, c in enumerate(('red', 'blue', 'marigold')):
        x = (k-1)*3.2; [m.cyl((x+a, b, 0), (x+a, b, 2.2), .05, .05, 'bamboo', 4) for a in (-1.3, 1.3) for b in (-1, 1)]; m.quad([(x-1.6, -1.6, 2.0), (x+1.6, -1.6, 2.0), (x+1.6, 1.3, 2.5), (x-1.6, 1.3, 2.5)], c); m.box((x, -.5, .6), (2.6, .9, .9), 'wood'); [m.box((x+r.uniform(-1, 1), -.5+r.uniform(-.3, .3), 1.12), (.3, .24, .16), r.choice(('orange', 'kameez', 'sig_yellow', 'teal', 'leaf_l'))) for _ in range(9)]
    return one('market_stalls', m, 'places')
PLACE = [job_board, tea_stall, cng_pump, clock_tower, keane_bridge, hanging_bridge, watchtower, bamboo_bridge, steps, rail, milestone, border_pillar, umbrella('red', 'white'), umbrella('blue', 'sig_yellow'), footbridge_sign, stalls]
# ---------------------------------------------------------------- animals
def gibbon():
    a = A('gibbon', 'animals'); m = M(); m.ball((0, 0, -.95), .22, 'black', 7, 5, (1, .85, 1.35)); m.ball((0, -.04, -.52), .16, 'black', 7, 5); m.box((0, -.18, -.54), (.18, .04, .14), 'bark_l'); [m.box((s*.05, -.205, -.46), (.08, .02, .035), 'white') for s in (1, -1)]; [m.tube([(s*.12, 0, -.75), (s*.3, 0, -.35), (s*.14, 0, .05)], .05, 'black', 5) for s in (1, -1)]; [m.tube([(s*.1, 0, -1.2), (s*.2, -.14, -1.4), (s*.12, -.05, -1.62)], .055, 'black', 5) for s in (1, -1)]; a.part('body', m); return a
def egret(): m = M(); [m.cyl((x, 0, 0), (x, .02, .42), .015, .015, 'black', 4) for x in (-.05, .05)]; m.ball((0, .06, .56), .17, 'white', 7, 5, (.8, 1.6, .8)); m.tube([(0, -.14, .62), (0, -.26, .82), (0, -.18, 1.0), (0, -.25, 1.08)], .035, 'white', 5); m.cyl((0, -.27, 1.08), (0, -.46, 1.04), .022, .005, 'sig_yellow', 4); return one('egret', m, 'animals')
def duck(): m = M(); m.ball((0, 0, .08), .18, 'rust', 7, 5, (.85, 1.5, .75)); m.tube([(0, -.18, .14), (0, -.24, .3)], .05, 'wood_l', 5); m.ball((0, -.25, .34), .075, 'wood_l', 6, 4); m.box((0, -.35, .33), (.05, .1, .03), 'black'); m.box((0, .28, .12), (.12, .14, .05), 'black'); return one('whistling_duck', m, 'animals')
def cow(): m = M(); m.box((0, 0, 1.0), (.56, 1.5, .66), 'cream', top=.9); [m.cyl((x, y, 0), (x, y, .75), .07, .08, 'cream', 5) for x in (-.2, .2) for y in (-.58, .58)]; m.box((0, -.95, 1.25), (.3, .56, .34), 'cream', rx=.4, top=.85); m.box((0, -1.2, 1.12), (.24, .14, .2), 'bark'); [m.tube([(s*.12, -.85, 1.44), (s*.24, -.88, 1.62), (s*.16, -.95, 1.78)], .025, 'black', 4) for s in (1, -1)]; m.ball((0, -.35, 1.38), .2, 'cream', 6, 4); m.cyl((0, .78, 1.2), (0, .86, .5), .025, .02, 'bark', 4); return one('cow', m, 'animals')
def snake(): m = M(); pts = [(.16*math.sin(i*1.3), .9-i*.18, .05) for i in range(11)]; m.tube(pts[:-1], .045, 'leaf_l', 5); m.tube(pts[-2:], .04, 'leaf_l', 5); m.ball((pts[-1][0], pts[-1][1]-.04, .08), .07, 'leaf_l', 6, 4, (1, 1.4, .7)); return one('green_snake', m, 'animals')
ANIMAL = [gibbon, egret, duck, cow, snake]
# ---------------------------------------------------------------- things you carry, buy or find
def item(n, f): return lambda: one(n, f(M()) or _last[0], 'items')
_last = [None]
def mk(n):
    def deco(f):
        def g(): m = M(); f(m); return one(n, m, 'items')
        ITEMS.append(g); return g
    return deco
ITEMS = []
@mk('item_basket')
def _(m): n = 10; m.loft([[(*cs(i, n, r), z) for i in range(n)] for r, z in ((.2, 0), (.28, .24), (.34, .56), (.36, .6))], 'bamboo', close=True, colfn=lambda j, i: 'bamboo' if (i+j) % 2 else 'wood_l'); m.ball((0, 0, .56), .32, 'tea_top', 8, 5, (1, 1, .5), .22, 3); m.tube([(-.34, 0, .5), (-.3, 0, 1.0), (.3, 0, 1.0), (.34, 0, .5)], .025, 'gamcha2', 4)
@mk('item_lamp')
def _(m): m.cyl((0, 0, 0), (0, 0, .12), .2, .18, 'red', 10); m.cyl((0, 0, .12), (0, 0, .46), .16, .16, 'lamp', 10); m.cyl((0, 0, .46), (0, 0, .58), .19, .08, 'red', 10); [m.cyl((*cs(i, 4, .18), .1), (*cs(i, 4, .18), .5), .015, .015, 'black', 4) for i in range(4)]; m.tube([(-.17, 0, .5), (-.14, 0, .84), (.14, 0, .84), (.17, 0, .5)], .018, 'black', 4)
@mk('item_tea_seven')
def _(m):
    [m.cyl((0, 0, .05+i*.09), (0, 0, .14+i*.09), .17+.005*i, .175+.005*i, c, 10) for i, c in enumerate(('wood_d', 'rust', 'marigold', 'sari_r', 'cream', 'tea', 'orange'))]; m.cyl((0, 0, .68), (0, 0, .76), .205, .21, 'glass', 10, False); m.cyl((0, 0, 0), (0, 0, .05), .3, .3, 'white', 10)
@mk('item_stones')
def _(m): m.box((0, 0, .14), (1.0, .8, .26), 'bamboo', top=1.15); r = R(1); [m.ball((r.uniform(-.32, .32), r.uniform(-.26, .26), .3+r.random()*.16), .2, r.choice(('stone_w', 'stone_g')), 7, 5, (1.1, 1, .8), .3, i) for i in range(10)]
@mk('item_hook')
def _(m): m.cyl((0, .9, .1), (0, -.8, .5), .035, .03, 'bamboo', 6); m.tube([(0, -.8, .5), (0, -1.0, .56), (0, -1.08, .44), (0, -.98, .34)], .035, 'steel', 5); m.tube([(0, .5, .2), (.3, .6, .05), (.1, .9, .04), (-.3, .7, .04)], .03, 'rope', 4)
@mk('item_whistle')
def _(m): m.cyl((-.09, 0, .16), (.09, 0, .16), .16, .16, 'marigold', 10); m.box((0, -.2, .25), (.16, .3, .12), 'marigold'); m.tube([(0, .16, .2), (.2, .4, .05), (-.1, .6, .03), (-.35, .3, .03)], .02, 'red', 4)
@mk('item_engine')
def _(m): m.box((0, 0, .34), (.5, .7, .44), 'steel_d'); m.box((0, 0, .62), (.36, .5, .16), 'red'); m.cyl((-.26, 0, .34), (-.33, 0, .34), .22, .22, 'black', 10); m.cyl((.16, -.1, .66), (.16, -.1, 1.0), .045, .045, 'black', 6); m.cyl((0, .3, .3), (0, .95, .12), .04, .04, 'steel', 5)
@mk('item_sack')
def _(m): m.box((0, 0, .34), (.6, .44, .68), 'rope', top=.8); m.ball((0, 0, .7), .24, 'tea_top', 7, 4, (1, .8, .5), .2); m.box((0, -.2, .34), (.3, .06, .2), 'green_d')
@mk('item_camera')
def _(m): m.box((0, 0, .24), (.62, .26, .4), 'black'); m.cyl((0, -.13, .24), (0, -.3, .24), .15, .15, 'steel_d', 10); m.cyl((0, -.3, .24), (0, -.31, .24), .11, .11, 'glass', 10); m.box((.18, 0, .48), (.16, .18, .08), 'steel')
@mk('item_boots')
def _(m): [(m.box((x, -.12, .09), (.2, .56, .16), 'green_d', top=.86), m.cyl((x, .06, .12), (x, .08, .66), .1, .12, 'green', 8), m.cyl((x, .08, .64), (x, .08, .7), .13, .13, 'cream', 8), m.box((x, -.12, .02), (.21, .58, .05), 'black')) for x in (-.17, .17)]
MODELS = folk+VEH+BOAT+TEA+STONE+TREE+PLACE+ANIMAL+ITEMS
