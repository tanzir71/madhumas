"""Models made for Madhumas: orchard people, mango trees in four stages, vans, the mango train, arots, baskets and crates, and the landmarks of the mango belt.
Same kit and rules as boats.py, props.py and sylhet.py (borrowed from Two Leaves). Front at -Y in Blender, +Z in the game. Origin where it touches the ground."""
from kit import *
from sylhet import dress, trousers, both, cap, wheel, one, A, R, cs, HIP, HZ, MAN, head_cloth
NEW = {'mango': '#CDA43E', 'mango_g': '#8FA34B', 'mango_r': '#B8743A', 'bloom': '#D8CB8C', 'bloom_d': '#B9A86A', 'bag': '#B08E62', 'bag_d': '#8E7150', 'tarp': '#3F6F98', 'crate': '#3E7C5E', 'crate_b': '#3C6E9A',
       'red_soil': '#9C6B4C', 'red_soil_d': '#7F5640', 'terracotta': '#A55B40', 'terracotta_d': '#874733', 'stone_m': '#8F8C83', 'loco_r': '#9C3B33', 'loco_c': '#DCD3B8', 'van_b': '#3C6E9A', 'lungi_c': '#5D6E8C', 'shirt3': '#C9C3AE', 'panjabi': '#E3E1D6', 'box': '#C2A57A', 'paan': '#5E8A46'}
PAL.update(NEW); LIN.update({k: lin(v) for k, v in NEW.items()})
# ---------------------------------------------------------------- people
HAT = ('hat_mathal', 'hat_gamcha')
folk = [
 dress('farmer_man', 'majhi', {'genji': 'shirt3', 'lungi': 'lungi_c', 'lungi2': 'cream'}, HAT),
 dress('farmer_woman', 'majhi_woman', {'sari': 'sari_g', 'sari2': 'marigold'}, HAT),
 dress('picker', 'majhi', {'lungi': 'green_d', 'lungi2': 'cream'}, ('hat_mathal', 'gamcha_shoulder')),
 dress('picker_woman', 'majhi_woman', {'sari': 'sari_r', 'sari2': 'sari_y'}, HAT, head_cloth('sari_y', 'sari_r')),
 dress('aratdar', 'fisherman', {'blue_l': 'panjabi', 'green_d': 'lungi_c', 'cream': 'cream'}, ('hat_mathal', 'hat_gamcha')),
 dress('bepari', 'majhi', {'genji': 'shirt', 'lungi': 'jeans', 'lungi2': 'jeans'}, MAN, trousers()),
 dress('clerk', 'majhi', {'genji': 'shirt2', 'lungi': 'jeans', 'lungi2': 'jeans'}, MAN, trousers('bark')),
 dress('night_picker', 'fisherman', {'blue_l': 'grey_w', 'green_d': 'grey_d', 'cream': 'grey_w'}, MAN, lambda a: None)]
# ---------------------------------------------------------------- road and rail
def motor_van():      # the three-wheel motor van of the north: a pump engine in front, a flat bed behind
    a = A('motor_van', 'vehicles'); m = M(); m.box((0, .55, .62), (1.3, 2.3, .1), 'wood'); [m.box((s*.66, .55, .7), (.05, 2.3, .14), 'van_b') for s in (1, -1)]; m.box((0, 1.7, .7), (1.3, .05, .14), 'van_b')
    m.tube([(0, -.6, .6), (0, -1.0, .75), (0, -1.2, .45)], .05, 'steel_d', 5); m.box((0, -.55, .82), (.6, .55, .34), 'red'); m.cyl((.3, -.55, .82), (.42, -.55, .82), .22, .22, 'steel_d', 10); m.cyl((-.2, -.45, 1.0), (-.2, -.45, 1.35), .04, .04, 'black', 6); m.box((0, -.15, .8), (.5, .4, .1), 'black')
    m.tube([(0, -1.02, .55), (0, -.98, 1.15)], .035, 'steel', 5); m.tube([(-.36, -.92, 1.2), (.36, -.92, 1.2)], .025, 'black', 5); m.cyl((0, -1.3, .75), (0, -1.36, .75), .09, .09, 'lamp', 7)
    a.part('body', m); w = M(); wheel(w, 0, -1.15, .32, .12); [wheel(w, s*.62, .95, .34, .12) for s in (1, -1)]; a.part('wheels', w)
    for n, p in dict(seat=(0, -.15, .86), cargo_0=(-.3, .2, .68), cargo_1=(.3, .2, .68), cargo_2=(-.3, .8, .68), cargo_3=(.3, .8, .68), cargo_4=(-.3, 1.4, .68), cargo_5=(.3, 1.4, .68), lamp=(0, -1.38, .75), smoke=(-.2, -.45, 1.36)).items(): a.empty(n, p)
    return a
def cycle_van():
    a = A('cycle_van', 'vehicles'); m = M(); m.box((0, .55, .55), (1.2, 1.9, .08), 'wood_l'); [m.box((s*.6, .55, .62), (.04, 1.9, .12), 'red') for s in (1, -1)]; m.tube([(0, -1.0, .95), (0, -.35, .52), (0, .0, .55)], .03, 'red', 4); m.tube([(0, -.95, 1.0), (0, -1.1, .35)], .025, 'steel', 4); m.tube([(-.28, -.85, 1.1), (.28, -.85, 1.1)], .02, 'steel', 4); m.box((0, -.5, .92), (.16, .26, .06), 'black'); m.tube([(0, -.5, .9), (0, -.35, .52)], .02, 'steel', 4)
    a.part('body', m); w = M()
    for x, y in ((0, -1.1), (.55, .7), (-.55, .7)): w.cyl((x-.025, y, .34), (x+.025, y, .34), .34, .34, 'black', 12); w.cyl((x-.03, y, .34), (x+.03, y, .34), .29, .29, 'steel', 12)
    a.part('wheels', w); [a.empty(n, p) for n, p in dict(seat=(0, -.5, .95), cargo_0=(-.3, .3, .6), cargo_1=(.3, .3, .6), cargo_2=(-.3, .9, .6), cargo_3=(.3, .9, .6)).items()]; return a
def pickup():
    a = A('pickup', 'vehicles'); m = M(); m.box((0, -1.35, .95), (1.7, 1.5, .9), 'white', top=.95); m.box((0, -1.2, 1.65), (1.6, 1.1, .55), 'glass', top=.88); m.box((0, -1.25, 1.95), (1.62, 1.0, .08), 'white'); m.box((0, -2.1, .7), (1.72, .1, .3), 'steel_d'); [m.cyl((s*.62, -2.12, .85), (s*.62, -2.16, .85), .1, .1, 'lamp', 7) for s in (1, -1)]
    m.box((0, .75, .62), (1.7, 2.7, .12), 'steel_d'); [m.box((s*.84, .75, .9), (.06, 2.7, .5), 'white') for s in (1, -1)]; m.box((0, 2.08, .9), (1.7, .06, .5), 'white'); a.part('body', m); w = M(); [wheel(w, s*.78, y, .34, .2) for s in (1, -1) for y in (-1.3, 1.2)]; a.part('wheels', w)
    for n, p in dict(seat=(.35, -1.25, 1.0), cargo_0=(0, .2, .7), cargo_1=(0, 1.2, .7), lamp=(0, -2.2, .85)).items(): a.empty(n, p)
    return a
def crates_load(m, x0, y0, nx, ny, nz, z0, col='crate'):
    for i in range(nx):
        for j in range(ny):
            for k in range(nz): crate(m, (x0+i*.62, y0+j*.44, z0+k*.32), col if (i+j+k) % 3 else 'crate_b', fruit=k == nz-1)
def crate(m, c, col='crate', fruit=True):
    x, y, z = c; m.box((x, y, z+.14), (.58, .4, .28), col); m.box((x, y, z+.27), (.6, .42, .03), col)
    if fruit: [m.ball((x-.18+.18*i, y-.1+.2*j, z+.29), .085, ('mango_g', 'mango', 'mango_g', 'mango_r')[(i+j) % 4], 5, 3, (1, 1.25, .9)) for i in range(3) for j in range(2)]
def truck_mango():
    a = A('truck_mango', 'vehicles'); m = M(); m.box((0, -2.65, 1.35), (2.1, 1.5, 1.5), 'truck_y', top=.96); m.box((0, -3.41, 1.72), (1.8, .04, .6), 'glass'); m.box((0, -3.42, 1.05), (1.9, .06, .42), 'truck_b'); m.box((0, -2.6, 2.2), (2.2, 1.7, .24), 'truck_b'); m.box((0, -3.46, .62), (2.2, .16, .24), 'steel_d'); [m.cyl((s*.8, -3.44, .95), (s*.8, -3.5, .95), .13, .13, 'lamp', 8) for s in (1, -1)]
    m.box((0, .75, .86), (1.1, 6.2, .26), 'black'); m.box((0, .85, 1.12), (2.3, 5.1, .16), 'wood_d'); [m.box((s*1.12, .85, 1.62), (.08, 5.1, .9), 'truck_y') for s in (1, -1)]; m.box((0, 3.38, 1.62), (2.3, .08, .9), 'truck_y'); m.box((0, -1.68, 1.8), (2.3, .08, 1.3), 'truck_b'); [m.box((s*1.05, -2.6, 1.4), (.06, 1.0, .5), 'glass') for s in (1, -1)]
    a.part('body', m); w = M(); [wheel(w, s*.95, y, .46, .26) for s in (1, -1) for y in (-2.5, 1.7, 2.65)]; a.part('wheels', w); l = M(); crates_load(l, -.62, -1.3, 3, 10, 3, 1.2); l.quad([(-1.15, -1.5, 2.25), (1.15, -1.5, 2.25), (1.15, .2, 2.4), (-1.15, .2, 2.4)], 'tarp'); a.part('load', l); a.empty('lamp', (0, -3.6, .95)); return a
def loco():
    a = A('loco', 'rail'); m = M(); m.box((0, 0, 1.0), (2.6, 15, .5), 'black'); m.box((0, 0, 2.4), (2.4, 12.4, 2.4), 'loco_r', top=.96); m.box((0, 0, 2.0), (2.42, 12.42, .5), 'loco_c'); m.box((0, -6.6, 2.6), (2.5, 1.8, 2.8), 'loco_r'); m.box((0, -7.52, 3.2), (2.0, .04, .8), 'glass'); m.box((0, 6.6, 2.6), (2.5, 1.8, 2.8), 'loco_r'); m.box((0, 7.52, 3.2), (2.0, .04, .8), 'glass'); [m.box((s*1.22, y, 2.6), (.04, .8, .6), 'glass') for s in (1, -1) for y in (-6.6, 6.6)]
    m.cyl((0, -7.55, 2.0), (0, -7.6, 2.0), .18, .18, 'lamp', 8); m.box((0, 0, 3.7), (1.6, 6, .3), 'steel_d'); [m.cyl((x, y, .55), (x, y, .55), .5, .5, 'black', 8) for x in (0,) for y in ()]
    a.part('body', m); w = M(); [w.cyl((s*.75, y, .5), (s*.95, y, .5), .5, .5, 'steel_d', 10) for s in (1, -1) for y in (-5, -3.6, 3.6, 5)]; a.part('wheels', w); a.empty('lamp', (0, -7.7, 2.0)); return a
def luggage_van():
    a = A('luggage_van', 'rail'); m = M(); m.box((0, 0, 1.0), (2.6, 16, .4), 'black'); m.box((0, 0, 2.5), (2.8, 15.6, 2.6), 'loco_r', top=.98); m.box((0, 0, 3.85), (2.8, 15.6, .2), 'steel_d', top=.8); [m.box((s*1.41, y, 2.4), (.04, 1.8, 2.0), 'red_d') for s in (1, -1) for y in (-3.5, 3.5)]; [m.box((s*1.42, 0, 2.5), (.03, 12, .12), 'loco_c') for s in (1, -1)]
    c = M(); crates_load(c, -.62, -1.2, 3, 3, 3, 1.25); a.part('body', m); a.part('load', c); w = M(); [w.cyl((s*.75, y, .5), (s*.95, y, .5), .5, .5, 'steel_d', 10) for s in (1, -1) for y in (-6, -4.6, 4.6, 6)]; a.part('wheels', w); a.empty('door_l', (1.45, -3.5, 1.3)); a.empty('door_r', (-1.45, -3.5, 1.3)); return a
def platform():
    a = A('station_platform', 'rail'); m = M(); m.box((0, 0, .45), (4, 44, .9), 'concrete'); m.box((-1.98, 0, .9), (.08, 44, .05), 'sig_yellow'); [m.cyl((1.0, y, .9), (1.0, y, 4.0), .12, .12, 'steel_d', 6) for y in range(-14, 15, 7)]
    for s in (1, -1): m.quad([(-.6, -16, 3.9), (2.4, -16, 4.3), (2.4, 16, 4.3), (-.6, 16, 3.9)][::s], 'tin_r' if s > 0 else 'tin')
    m.box((1.7, -18, 1.6), (.12, 2.4, .7), 'cream'); m.box((1.64, -18, 1.6), (.02, 2.2, .5), 'black'); [m.cyl((1.7, y, .9), (1.7, y, 1.25), .05, .05, 'steel_d', 4) for y in (-19, -17)]; m.box((2.6, 6, 1.9), (2.2, 6, 2.0), 'cream'); m.quad([(1.4, 2.8, 3.0), (3.8, 2.8, 3.0), (3.8, 9.2, 3.0), (1.4, 9.2, 3.0)], 'tin_r'); a.part('platform', m)
    for n, p in dict(load_0=(-1.2, -4, .9), load_1=(-1.2, 0, .9), load_2=(-1.2, 4, .9), clerk=(1.6, 6, .9)).items(): a.empty(n, p)
    return a
VEH = [motor_van, cycle_van, pickup, truck_mango, loco, luggage_van, platform]
# ---------------------------------------------------------------- mango trees. Each tree has overlays drawn at the same place: fruit, bloom, bags
def canopy_pts(seed, rx, top, low, n):
    r = R(seed); P = []
    for i in range(n):
        t = r.random()*6.283; u = r.random(); z = low+(top-low)*(.15+.75*u); rr = rx*math.sqrt(max(.05, 1-((z-(low+top)/2)/((top-low)/1.6))**2))*(.82+.2*r.random()); P.append((rr*math.cos(t), rr*math.sin(t), z, t))
    return P
def old_tree(seed=3, name=None):
    a = A(name, 'orchard'); m = M(); r = R(seed); m.cyl((0, 0, 0), (0, 0, 2.3), .45, .34, 'bark', 7); [m.cyl((0, 0, 1.9), (math.cos(t)*2.0, math.sin(t)*2.0, 3.4+r.random()*.6), .2, .1, 'bark', 5, False) for t in (.3, 2.4, 4.4)]
    n = 10; m.loft([[(*cs(i, n, rr), z) for i in range(n)] for rr, z in ((2.3, .0), (2.0, .16), (1.0, .14), (.5, .02))], 'mud', close=True, colfn=lambda j, i: 'mud' if j < 2 else 'red_soil_d'); a.part('trunk', m); c = M()
    for i, (x, y, z, q) in enumerate(((0, 0, 5.6, 2.9), (2.1, .6, 4.5, 2.2), (-2.0, -.8, 4.5, 2.2), (.6, 2.2, 4.4, 2.1), (-.5, -2.2, 4.6, 2.1), (1.5, -1.7, 4.0, 1.7), (-1.6, 1.6, 4.0, 1.7))): c.ball((x, y, z), q, ('leaf_d', 'leaf', 'leaf_d', 'mangrove', 'leaf', 'leaf_d', 'mangrove')[i], 8, 5, (1, 1, .72), .2, seed*10+i)
    a.part('canopy', c); return a
def old_fruit(seed=3, col=('mango_g', 'mango_g', 'mango', 'mango_r')):
    m = M(); r = R(seed+50)
    for x, y, z, t in canopy_pts(seed, 3.25, 6.4, 2.9, 26):
        for k in range(r.randint(1, 3)): m.ball((x+r.uniform(-.2, .2), y+r.uniform(-.2, .2), z-.22-r.random()*.25), .13, r.choice(col), 4, 3, (.9, .9, 1.35))
        m.cyl((x, y, z), (x, y, z-.25), .01, .01, 'leaf_d', 3, False)
    return m
def old_bloom(seed=3):
    m = M(); r = R(seed+80)
    for x, y, z, t in canopy_pts(seed+1, 3.0, 7.2, 4.0, 46): m.cyl((x, y, z), (x*1.08, y*1.08, z+.55+r.random()*.2), .17, .02, r.choice(('bloom', 'bloom', 'bloom_d')), 5)
    return m
def old_bags(seed=3):
    m = M(); r = R(seed+70)
    for x, y, z, t in canopy_pts(seed, 3.25, 6.0, 2.7, 34): m.box((x, y, z-.3), (.22, .14, .34), r.choice(('bag', 'bag', 'bag_d')), top=1.15, rz=t)
    return m
def young_tree(seed=5):
    a = A('mango_young', 'orchard'); m = M(); r = R(seed); m.cyl((0, 0, 0), (0, 0, 1.0), .14, .1, 'bark', 6); [m.cyl((0, 0, .8), (math.cos(t)*.6, math.sin(t)*.6, 1.6), .06, .04, 'bark', 4, False) for t in (0, 2.1, 4.2)]
    n = 8; m.loft([[(*cs(i, n, rr), z) for i in range(n)] for rr, z in ((1.0, .0), (.85, .1), (.4, .08))], 'mud', close=True); a.part('trunk', m); c = M()
    for i, (x, y, z, q) in enumerate(((0, 0, 2.3, 1.25), (.7, .2, 1.8, .85), (-.6, -.4, 1.8, .85), (.1, .75, 1.75, .8))): c.ball((x, y, z), q, ('leaf', 'leaf_d', 'leaf_l', 'leaf')[i], 7, 4, (1, 1, .8), .2, seed*10+i)
    a.part('canopy', c); return a
def young_fruit(seed=5):
    m = M(); r = R(seed+40)
    for x, y, z, t in canopy_pts(seed, 1.35, 2.9, 1.2, 18): m.ball((x, y, z-.2), .1, r.choice(('mango_g', 'mango_g', 'mango_r')), 5, 3, (.8, .8, 1.5))
    return m
def young_bags(seed=5):
    m = M(); r = R(seed+60)
    for x, y, z, t in canopy_pts(seed, 1.35, 2.9, 1.2, 18): m.box((x, y, z-.26), (.18, .12, .28), r.choice(('bag', 'bag_d')), top=1.1, rz=t)
    return m
def tal_palm():
    m = M(); r = R(4); m.tube([(0, 0, 0), (.1, 0, 5), (.05, .1, 10.5)], .32, 'bark_l', 7); m.ball((0, 0, 10.6), .55, 'bark', 6, 4)
    for i in range(14): t = i*.45+r.random()*.2; e = .6+r.random()*.5; c = (math.cos(t)*2.1, math.sin(t)*2.1, 10.6+e*.8); m.cyl((0, 0, 10.5), c, .04, .03, 'bark_l', 3, False); n = 7; m.add([c]+[(c[0]+1.1*math.cos(t+(k-3)*.28), c[1]+1.1*math.sin(t+(k-3)*.28), c[2]+.25*math.cos((k-3)*.5)) for k in range(n)], [(0, k+1, k+2) for k in range(n-1)], r.choice(('palm', 'leaf_d', 'leaf')))
    return one('tal_palm', m, 'trees')
def fallen():
    m = M(); r = R(9); [m.ball((r.uniform(-2.2, 2.2), r.uniform(-2.2, 2.2), .07), .11, r.choice(('mango_g', 'mango_g', 'mango', 'mango_r')), 5, 3, (1, 1.35, .7)) for _ in range(30)]; [m.box((r.uniform(-2.4, 2.4), r.uniform(-2.4, 2.4), .02), (.35, .14, .02), r.choice(('leaf_d', 'leaf')), rz=r.random()*3) for _ in range(14)]; return one('mango_fall', m, 'orchard')
TREE = [lambda: old_tree(3, 'mango_old'), lambda: old_tree(8, 'mango_old_b'), lambda: one('mango_old_fruit', old_fruit(3), 'orchard'), lambda: one('mango_old_b_fruit', old_fruit(8), 'orchard'), lambda: one('mango_old_ripe', old_fruit(3, ('mango', 'mango_r', 'mango', 'mango_g')), 'orchard'), lambda: one('mango_old_b_ripe', old_fruit(8, ('mango', 'mango_r', 'mango', 'mango_g')), 'orchard'),
        lambda: one('mango_old_bloom', old_bloom(3), 'orchard'), lambda: one('mango_old_b_bloom', old_bloom(8), 'orchard'), lambda: one('mango_old_bags', old_bags(3), 'orchard'), lambda: one('mango_old_b_bags', old_bags(8), 'orchard'),
        lambda: young_tree(5), lambda: one('mango_young_fruit', young_fruit(5), 'orchard'), lambda: one('mango_young_bags', young_bags(5), 'orchard'), tal_palm, fallen]
# ---------------------------------------------------------------- orchard and haat things
def jhuri(full=True):
    m = M(); n = 12; m.loft([[(*cs(i, n, rr), z) for i in range(n)] for rr, z in ((.32, 0), (.42, .25), (.48, .55), (.5, .6))], 'bamboo', close=True, colfn=lambda j, i: 'bamboo' if (i+j) % 2 else 'wood_l'); m.quad([(*cs(i, n, .32), .01) for i in range(n)], 'wood_l')
    if full: r = R(4); [m.ball((r.uniform(-.3, .3), r.uniform(-.3, .3), .55+r.random()*.12), .11, r.choice(('mango_g', 'mango', 'mango_g', 'mango_r')), 5, 3, (1, 1, 1.3)) for _ in range(22)]; m.ball((0, 0, .6), .38, 'leaf', 7, 3, (1, 1, .2))
    return m
def crate_stack():
    m = M(); crates_load(m, -.31, -.22, 2, 2, 3, 0); return one('crate_stack', m, 'orchard')
def kota():
    m = M(); m.cyl((0, 0, 0), (0, 0, 4.6), .05, .04, 'bamboo', 5); [m.cyl((0, 0, z), (0, 0, z+.05), .035, .035, 'wood_d', 5) for z in (1.2, 2.4, 3.6)]; m.tube([(0, 0, 4.6), (.12, -.05, 4.75), (.08, -.1, 4.9)], .012, 'steel', 3); n = 8; m.loft([[(cs(i, n, rr)[0]+.18, cs(i, n, rr)[1], z) for i in range(n)] for rr, z in ((.16, 4.55), (.13, 4.3), (.04, 4.05))], 'rope', close=True); m.tube([(*cs(i, n, .16), 4.55) for i in range(n+1)], .012, 'steel', 3)
    return one('kota', m, 'items')
def machan():
    a = A('machan', 'orchard'); m = M(); [m.cyl((x, y, 0), (x, y, 4.3), .07, .06, 'bamboo', 5) for x in (-1, 1) for y in (-1, 1)]; m.box((0, 0, 2.2), (2.3, 2.3, .12), 'bamboo'); [m.box((0, s*1.12, 2.55), (2.3, .05, .5), 'bamboo') for s in (1, -1)]; m.box((1.12, 0, 2.55), (.05, 2.3, .5), 'bamboo')
    for s in (1, -1): m.quad([(-1.4, s*1.5, 3.9), (1.4, s*1.5, 3.9), (1.4, 0, 4.7), (-1.4, 0, 4.7)][::s], 'thatch')
    [m.tube([(-1.6, -.3+d, .0), (-1.05, -.3+d, 2.2)], .04, 'bamboo', 4) for d in (0, .45)]; [m.tube([(-1.6+.55*k/5, -.3, 2.2*k/5), (-1.6+.55*k/5, .15, 2.2*k/5)], .03, 'bamboo', 3) for k in range(1, 5)]; m.box((.3, .3, 2.32), (1.2, .7, .1), 'sari_g'); m.box((.7, .5, 2.45), (.25, .2, .25), 'red'); a.part('machan', m); a.empty('lamp', (.7, .5, 2.7)); a.empty('watch', (0, -.4, 2.3)); return a
def arot():
    a = A('arot', 'haat'); m = M(); m.box((0, 0, .12), (6.4, 4.6, .24), 'concrete'); [m.cyl((x, y, .2), (x, y, 3.1), .08, .08, 'steel_d', 6) for x in (-3, 0, 3) for y in (-2.1, 2.1)]
    for s in (1, -1): m.quad([(-3.4, s*2.6, 2.9), (3.4, s*2.6, 2.9), (3.4, 0, 3.9), (-3.4, 0, 3.9)][::s], 'tin_r'); m.quad([(-3.4, s*2.6, 2.86), (3.4, s*2.6, 2.86), (3.4, 0, 3.86), (-3.4, 0, 3.86)][::-s], 'tin')
    m.box((0, 2.2, 1.6), (6.2, .08, 2.8), 'tin'); m.box((0, -2.7, 3.15), (3.4, .07, .7), 'green_d'); m.box((0, -2.75, 3.15), (2.9, .02, .14), 'cream'); m.box((-1.1, -2.75, 3.32), (.6, .02, .1), 'mango')
    m.box((-1.8, .4, .27), (2.4, 2.0, .04), 'tarp'); r = R(3); [m.ball((-1.8+r.uniform(-.9, .9), .4+r.uniform(-.7, .7), .3+r.random()*.15), .13, r.choice(('mango_g', 'mango', 'mango_g', 'mango_r')), 5, 3, (1, 1, 1.25)) for _ in range(60)]
    crates_load(m, 1.2, .2, 2, 3, 2, .24); m.box((1.6, -1.4, .3), (.9, .7, .12), 'steel'); m.box((1.6, -1.4, .38), (.8, .6, .04), 'steel_d'); m.cyl((1.6, -1.05, .38), (1.6, -1.05, 1.1), .03, .03, 'steel', 5); m.box((1.6, -1.02, 1.15), (.3, .08, .22), 'white')
    m.box((-2.4, 1.6, .5), (1.0, .6, .5), 'wood'); m.box((-2.4, 1.6, .78), (1.1, .7, .06), 'wood_l'); a.part('arot', m); a.empty('scale', (1.6, -1.4, .44)); a.empty('aratdar', (-2.4, 1.0, .24)); a.empty('drop', (0, -2.2, .24)); return a
def scale():
    m = M(); m.box((0, 0, .15), (.95, .75, .14), 'steel'); m.box((0, 0, .23), (.85, .65, .03), 'steel_d'); m.cyl((0, .36, .2), (0, .36, 1.0), .03, .03, 'steel', 5); m.box((0, .39, 1.05), (.34, .09, .26), 'white'); m.box((0, .34, 1.05), (.24, .02, .1), 'sig_green'); return one('platform_scale', m, 'haat')
def heap():
    m = M(); m.box((0, 0, .02), (3.0, 2.4, .03), 'tarp'); r = R(6); [m.ball((r.gauss(0, .5), r.gauss(0, .4), .12+max(0, .6-math.hypot(*[r.random()-.5 for _ in range(2)]))*.5), .13, r.choice(('mango_g', 'mango', 'mango_g', 'mango_r', 'mango')), 5, 3, (1, 1, 1.25)) for _ in range(90)]; return one('mango_heap', m, 'haat')
def sort_tarp():
    m = M(); m.box((0, 0, .02), (4.2, 2.6, .03), 'tarp'); r = R(8)
    for k, (cx, cols, nn) in enumerate(((-1.4, ('mango_g', 'mango_g', 'mango_r'), 34), (0, ('mango_g', 'mango', 'mango_g'), 26), (1.4, ('mango', 'mango_r', 'mud'), 14))): [m.ball((cx+r.gauss(0, .32), r.gauss(0, .45), .13), .12, r.choice(cols), 5, 3, (1, 1.3, .9)) for _ in range(nn)]
    m.box((0, 1.6, .25), (.9, .6, .5), 'bamboo', top=1.15); return one('sort_tarp', m, 'orchard')
def pump():
    a = A('pump', 'orchard'); m = M(); m.box((0, 0, .3), (.9, .6, .45), 'red'); m.cyl((.5, 0, .4), (.62, 0, .4), .28, .28, 'steel_d', 10); m.cyl((-.2, .15, .55), (-.2, .15, .95), .04, .04, 'black', 6); m.box((0, 0, .06), (1.2, .8, .12), 'wood_d')
    m.cyl((-.45, 0, .2), (-2.5, 0, .15), .07, .07, 'blue', 6, False); m.cyl((0, -.35, .3), (0, -.9, .02), .06, .06, 'steel_d', 5, False); a.part('pump', m); a.empty('out', (-2.5, 0, .15)); a.empty('smoke', (-.2, .15, .96)); return a
def pump_house():
    m = M(); m.box((0, 0, 1.25), (3, 2.6, 2.5), 'brick'); m.box((0, 0, 2.55), (3.4, 3.0, .14), 'concrete'); m.box((0, -1.32, 1.0), (.9, .05, 1.8), 'blue'); m.box((1.6, .2, .3), (1.2, .6, .5), 'concrete_d'); m.cyl((1.5, .2, .55), (2.3, .2, .45), .12, .12, 'steel_d', 7); m.box((3.6, .2, .1), (2.8, .7, .12), 'concrete_d'); m.box((0, -1.35, 2.15), (1.5, .03, .3), 'white'); return one('pump_house', m, 'orchard', out=(2.3, .2, .45))
def trap():
    m = M(); m.cyl((0, 0, -.6), (0, 0, 0), .006, .006, 'rope', 3); m.cyl((0, 0, -.6), (0, 0, -.9), .06, .06, 'glass', 8); m.cyl((0, 0, -.6), (0, 0, -.63), .065, .065, 'sig_yellow', 8); m.box((0, -.06, -.75), (.06, .01, .05), 'black'); return one('item_trap', m, 'items')
def sprayer():
    m = M(); m.box((0, 0, .35), (.42, .22, .6), 'sig_yellow', top=.9); m.cyl((0, 0, .66), (0, 0, .72), .08, .08, 'red', 7); m.tube([(-.2, .05, .1), (-.4, -.2, .35), (-.42, -.6, .55)], .02, 'black', 4); m.cyl((-.42, -.6, .55), (-.44, -1.1, .62), .015, .015, 'steel', 4); return one('item_sprayer', m, 'items')
def fruit_bag():
    m = M(); m.box((0, 0, .2), (.24, .14, .36), 'bag', top=1.1); m.box((0, 0, .4), (.1, .08, .06), 'bag_d'); m.cyl((0, 0, .43), (0, 0, .6), .01, .01, 'leaf_d', 3); return one('item_bag', m, 'items')
def box_mango():
    m = M(); m.box((0, 0, .17), (.5, .34, .34), 'box'); m.box((0, -.172, .2), (.3, .01, .12), 'mango_g'); m.box((0, 0, .345), (.52, .06, .01), 'tarp'); return one('box_mango', m, 'items')
def box_stack():
    m = M(); r = R(2)
    for i in range(3):
        for j in range(2):
            for k in range(3 - (i == 2)): m.box((i*.52-.52, j*.36-.18, .17+k*.34), (.5, .34, .34), 'box'); m.box((i*.52-.52, j*.36-.18-.172, .2+k*.34), (.3, .01, .12), 'mango_g')
    return one('box_stack', m, 'haat')
def courier():
    a = A('courier', 'haat'); m = M(); m.box((0, 1.0, 1.6), (5, 2.4, 3.2), 'cream'); m.box((0, 1.0, 3.3), (5.4, 2.8, .2), 'concrete_d'); m.box((0, -.25, 1.25), (4.2, .05, 2.3), 'steel_d'); m.box((0, -.3, 2.85), (4.6, .07, .6), 'red'); m.box((-.8, -.35, 2.85), (2.4, .02, .16), 'white'); m.box((1.5, -.35, 2.85), (.6, .02, .3), 'mango')
    m.box((0, -.9, .5), (3.2, .7, 1.0), 'wood'); m.box((0, -.9, 1.02), (3.3, .8, .05), 'wood_l'); [m.box((x, -.9, 1.2), (.5, .34, .34), 'box') for x in (-1.1, -.5, .9)]; a.part('shop', m); a.empty('clerk', (0, -.2, 0)); a.empty('drop', (0, -1.6, 0)); return a
def tarp_shade():
    m = M(); [m.cyl((x, y, 0), (x, y, 2.6), .05, .05, 'bamboo', 4) for x in (-2, 2) for y in (-1.6, 1.6)]; m.quad([(-2.3, -1.9, 2.5), (2.3, -1.9, 2.5), (2.3, 1.9, 2.7), (-2.3, 1.9, 2.7)], 'tarp'); return one('tarp_shade', m, 'haat')
def haat_sign():
    m = M(); [m.cyl((x, 0, 0), (x, 0, 3.4), .07, .07, 'steel_d', 5) for x in (-1.6, 1.6)]; m.box((0, 0, 2.9), (3.6, .08, .9), 'green_d'); m.box((0, -.05, 2.9), (3.2, .02, .16), 'cream'); m.ball((-1.25, -.06, 2.9), .2, 'mango', 6, 4, (1, .3, 1.3)); return one('haat_sign', m, 'haat')
HAAT = [lambda: one('jhuri', jhuri(), 'orchard'), lambda: one('jhuri_empty', jhuri(False), 'orchard'), crate_stack, kota, machan, arot, scale, heap, sort_tarp, pump, pump_house, trap, sprayer, fruit_bag, box_mango, box_stack, courier, tarp_shade, haat_sign]
# ---------------------------------------------------------------- landmarks and fields
def temple():      # a tall brick temple by a pond, in the manner of Puthia
    m = M(); m.box((0, 0, .5), (9, 9, 1.0), 'terracotta_d'); m.box((0, 0, 4.0), (7.2, 7.2, 6.0), 'terracotta', top=.96); [m.box((x, -3.62, 3.0), (1.2, .06, 2.6), 'black') for x in (-2.2, 0, 2.2)]; [m.box((x, -3.64, 6.1), (1.6, .06, .2), 'cream') for x in (-2.2, 0, 2.2)]
    for x, y, h, r in ((0, 0, 9, 2.0), (3, 3, 3.2, .9), (-3, 3, 3.2, .9), (3, -3, 3.2, .9), (-3, -3, 3.2, .9)): n = 8; m.loft([[(x+cs(i, n, rr)[0], y+cs(i, n, rr)[1], 7.0+z) for i in range(n)] for rr, z in ((r, 0), (r*.92, h*.35), (r*.6, h*.75), (.05, h))], 'terracotta', close=True, colfn=lambda j, i: 'terracotta_d' if (i % 2) else 'terracotta')
    return one('temple_puthia', m, 'places')
def domes(m, xs, y, z, r, col):
    for x in xs: n = 8; m.loft([[(x+cs(i, n, rr)[0], y+cs(i, n, rr)[1], z+h) for i in range(n)] for rr, h in ((r, 0), (r*.95, r*.4), (r*.7, r*.8), (r*.3, r*1.05), (.02, r*1.15))], col, close=True)
def mosque(name, col, col2, nx, ny):
    def f():
        m = M(); L = nx*2.6+1; Wd = ny*2.6+1; m.box((0, 0, .3), (L+2, Wd+2, .6), 'concrete_d'); m.box((0, 0, 2.8), (L, Wd, 4.4), col, top=.99); [m.box((-L/2+1.3+i*2.6, -Wd/2-.03, 2.2), (1.0, .06, 2.6), 'black') for i in range(nx)]
        [m.cyl((x, y, .6), (x, y, 6.2), .5, .45, col2, 8) for x in (-L/2, L/2) for y in (-Wd/2, Wd/2)]; [domes(m, [-L/2+1.3+i*2.6 for i in range(nx)], -Wd/2+1.3+j*2.6, 5.0, 1.15, col2) for j in range(ny)]; return one(name, m, 'places')
    return f
def paan_boroj():
    m = M(); [m.cyl((x, y, 0), (x, y, 1.9), .03, .03, 'bamboo', 4) for x in (-4, 0, 4) for y in (-2.5, 2.5)]; m.box((0, 0, 1.95), (8.4, 5.4, .06), 'thatch'); [m.box((0, s*2.7, 1.0), (8.4, .05, 1.9), 'thatch') for s in (1, -1)]; [m.box((s*4.2, 0, 1.0), (.05, 5.4, 1.9), 'thatch') for s in (1, -1)]; r = R(3); [m.box((x, s*2.75, .8), (.4, .02, .5), 'paan') for x in (-3, -1.5, 1, 2.5) for s in (1, -1)]; return one('paan_boroj', m, 'places')
def barind_plot():
    m = M(); m.box((0, 0, .02), (9, 9, .04), 'red_soil'); [m.box((0, -4+i*.9, .07), (8.8, .3, .07), 'red_soil_d') for i in range(10)]; m.box((0, -4.6, .12), (9.2, .3, .18), 'red_soil_d'); m.box((-4.6, 0, .12), (.3, 9.2, .18), 'red_soil_d'); return one('barind_plot', m, 'fields')
def dog():
    m = M(); m.box((0, 0, .45), (.26, .7, .26), 'mud', top=.9); [m.cyl((x, y, 0), (x, y, .35), .04, .045, 'mud', 4) for x in (-.09, .09) for y in (-.26, .26)]; m.box((0, -.45, .62), (.2, .26, .2), 'mud'); m.box((0, -.6, .58), (.12, .14, .1), 'bark'); [m.box((s*.07, -.42, .76), (.05, .04, .09), 'bark') for s in (1, -1)]; m.tube([(0, .34, .52), (0, .5, .7), (0, .56, .66)], .03, 'mud', 4); return one('dog', m, 'animals')
def goat():
    m = M(); m.box((0, 0, .6), (.3, .75, .34), 'black', top=.9); [m.cyl((x, y, 0), (x, y, .45), .035, .04, 'black', 4) for x in (-.1, .1) for y in (-.28, .28)]; m.box((0, -.48, .8), (.16, .26, .2), 'black', rx=.5); m.box((0, -.6, .72), (.1, .14, .12), 'grey_d'); [m.box((s*.12, -.44, .86), (.14, .04, .06), 'black') for s in (1, -1)]; m.box((0, .4, .7), (.06, .08, .14), 'black'); return one('goat', m, 'animals')
PLACE = [temple, mosque('mosque_bagha', 'terracotta', 'terracotta_d', 5, 2), mosque('mosque_sona', 'stone_m', 'stone_d', 5, 3), paan_boroj, barind_plot, dog, goat]
MODELS = folk+VEH+TREE+HAAT+PLACE
