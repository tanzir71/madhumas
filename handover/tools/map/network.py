"""Roads, the railway, road distances, river names, and the working parts of every place.   python3 network.py <raw data folder> <public/world folder>   Run bake.py first."""
import sys, json, numpy as np, cv2, shapely, pyarrow.parquet as pq, collections
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra, connected_components; from scipy.spatial import cKDTree
from lens import *
RAW, OUT = sys.argv[1], sys.argv[2]; d = np.load(f'{RAW}/fine.npz'); Sd, Sf, B, hh, bd = d['Sd'].astype(np.float32), d['Sf'].astype(np.float32), d['B'], d['h'].astype(np.float32), d['bd']; F, PAD = 4, 8
ix = lambda x, z: (np.clip(np.round(np.asarray(z)/F+PAD-.5).astype(int), 0, Sd.shape[0]-1), np.clip(np.round(np.asarray(x)/F+PAD-.5).astype(int), 0, Sd.shape[1]-1))
xy = lambda r, c: ((c-PAD+.5)*F, (r-PAD+.5)*F); at = lambda a, x, z: a[ix(x, z)]
KEY = {p['key']: i for i, p in enumerate(P)}; J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
# ---------------- roads
q = pq.read_table(f'{RAW}/segment.parquet', columns=['subtype', 'class', 'connectors', 'geometry', 'names']); g = shapely.from_wkb(q['geometry'].to_pylist()); cl = q['class'].to_pylist(); sb = q['subtype'].to_pylist(); con = q['connectors'].to_pylist(); nmz = q['names'].to_pylist()
keep = [i for i in range(len(g)) if sb[i] == 'road' and cl[i] not in ('footway', 'steps', 'path', 'cycleway', 'pedestrian', 'track')]
V = np.concatenate([np.asarray(g[i].coords)[:, :2] for i in keep]); cut = np.cumsum([0]+[len(g[i].coords) for i in keep]); gx_, gz_ = to_game(V[:, 0], V[:, 1], 40); XY = np.c_[gx_, gz_]
node = {}; pos = []; E = []
def nid(k, p):
    if k not in node: node[k] = len(pos); pos.append(p)
    return node[k]
rank = {'motorway': 0, 'trunk': 0, 'primary': 1, 'secondary': 2, 'tertiary': 3}
for n_, i in enumerate(keep):
    p = XY[cut[n_]:cut[n_+1]]; L = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; raw_p = V[cut[n_]:cut[n_+1]]; RL = np.r_[0, np.cumsum(np.hypot(np.diff(raw_p[:, 0])*MX, np.diff(raw_p[:, 1])*MZ))]
    if L[-1] <= 0 or RL[-1] <= 0: continue
    cs = sorted((c['at'], c['connector_id']) for c in con[i]) if con[i] else []
    if len(cs) < 2: cs = [(0, f'{i}a'), (1, f'{i}b')]
    for (a, ka), (b, kb) in zip(cs[:-1], cs[1:]):
        ra, rb = a*RL[-1], b*RL[-1]; la, lb = np.interp([ra, rb], RL, L); m = (L > la) & (L < lb); pts = np.vstack([[np.interp(la, L, p[:, 0]), np.interp(la, L, p[:, 1])], p[m], [np.interp(lb, L, p[:, 0]), np.interp(lb, L, p[:, 1])]])
        E.append((nid(ka, pts[0]), nid(kb, pts[-1]), max(.1, lb-la), rank.get(cl[i], 4), pts, (nmz[i] or {}).get('primary')))
pos = np.array(pos); n = len(pos); a = np.array([e[0] for e in E]); b = np.array([e[1] for e in E]); w = np.array([e[2] for e in E]); r = np.array([e[3] for e in E]); cost = w*np.array([1, 1.05, 1.15, 1.3, 1.9])[r]
inb = at(bd, pos[:, 0], pos[:, 1]) > 0; cost = np.where(inb[a] & inb[b], cost, cost*60)
best = {}
for k in range(len(E)):
    u = (min(a[k], b[k]), max(a[k], b[k]))
    if a[k] != b[k] and (u not in best or cost[k] < cost[best[u]]): best[u] = k
K = np.array(list(best.values())); G = coo_matrix((np.r_[cost[K], cost[K]], (np.r_[a[K], b[K]], np.r_[b[K], a[K]])), shape=(n, n)).tocsr()
lab = connected_components(G)[1]; big = np.bincount(lab).argmax(); okn = np.where((lab == big) & inb)[0]; tree = cKDTree(pos[okn])
head = []
for i, p in enumerate(P):
    di, id_ = tree.query(C[i], 400); cand = [(dd+max(0, float(at(Sf, *pos[okn[k]]))+6)*4, okn[k]) for dd, k in zip(di, id_) if np.isfinite(dd)]; head.append(min(cand)[1])
Dm, pred = dijkstra(G, directed=False, indices=head, return_predecessors=True)
edge = dict(best); used = collections.Counter(); length = np.zeros((len(P), len(P))); lines_ = {}
for i in range(len(P)):
    for j in range(len(P)):
        if i == j: continue
        v = head[j]; L = 0; trace = []
        while v != head[i]:
            u = pred[i, v]; assert u >= 0, (P[i]['key'], P[j]['key']); k = edge[(min(u, v), max(u, v))]; used[k] += 1; L += w[k]; q_ = E[k][4]; trace.append(q_ if b[k] == u else q_[::-1]); v = u
        length[i, j] = L
        if i < j and L <= 4200: l_ = shapely.simplify(shapely.LineString(np.vstack(trace)[::-1]), 2.5); lines_[f'{i}-{j}'] = [[round(x), round(z)] for x, z in l_.coords]
show = {k for k in range(len(E)) if r[k] <= 2 and inb[a[k]] and inb[b[k]]} | set(used) | {k for k in range(len(E)) if r[k] <= 4 and inb[a[k]] and inb[b[k]] and (np.hypot(C[:, 0]-E[k][4][0][0], C[:, 1]-E[k][4][0][1])/R).min() < (.8 if r[k] <= 3 else .4)}
def chain(ks):
    nb = collections.defaultdict(list); [(nb[a[k]].append(k), nb[b[k]].append(k)) for k in ks]; left = set(ks); out = []
    while left:
        k = left.pop(); line = [tuple(p) for p in E[k][4]]
        for end in (0, 1):
            v = (a if end else b)[k]
            while len(nb[v]) == 2:
                m = [q for q in nb[v] if q in left]
                if not m: break
                m = m[0]; left.discard(m); p = [tuple(x) for x in E[m][4]]; p = p if a[m] == v else p[::-1]; v = b[m] if a[m] == v else a[m]
                line = line+p[1:] if end == 0 else p[::-1][:-1]+line
        out.append(line)
    return out
roads = []
for cls, test in (('main', lambda k: r[k] <= 1), ('road', lambda k: r[k] in (2, 3)), ('lane', lambda k: r[k] == 4)):
    for l in chain([k for k in show if test(k)]):
        s = shapely.simplify(shapely.LineString(l), 1.2 if cls != 'lane' else 1.6) if len(l) > 1 else None
        if s is not None and s.length > (12 if cls != 'lane' else 25): roads.append(dict(c=cls, p=[[round(x, 1), round(y, 1)] for x, y in s.coords]))
print('roads', collections.Counter(q['c'] for q in roads), 'km in game', round(sum(shapely.LineString(q['p']).length for q in roads)/1000, 1))
mains = [np.asarray(q['p']) for q in roads if q['c'] == 'main']; MP = np.vstack([np.c_[p, np.r_[np.arctan2(*np.diff(p, axis=0)[:, ::-1].T), 0]] for p in mains if len(p) > 1])
# ---------------- railway
rails = []
for i in range(len(g)):
    if sb[i] != 'rail' or g[i].geom_type != 'LineString': continue
    c = np.asarray(g[i].coords)[:, :2]; x, z = to_game(c[:, 0], c[:, 1], 40); m = (x > -50) & (x < W+50) & (z > -50) & (z < H+50)
    if m.sum() > 1: rails.append(np.c_[x[m], z[m]])
rl = [np.asarray(shapely.simplify(shapely.LineString(l), 1.5).coords) for l in shapely.line_merge(shapely.MultiLineString([shapely.LineString(p) for p in rails])).geoms] if rails else []
rails_out = [[[round(float(x), 1), round(float(z), 1)] for x, z in l] for l in rl if shapely.LineString(l).length > 40]; RP = np.vstack([np.asarray(l) for l in rails_out]); rtree = cKDTree(RP)
print('rail lines', len(rails_out), 'km in game', round(sum(shapely.LineString(l).length for l in rails_out)/1000, 1))
# ---------------- working parts of each place
rng = np.random.default_rng(7)
def near_cell(x, z, test, rad):
    r0, c0 = ix(x, z); k = int(rad/F); s = (slice(max(0, r0-k), r0+k), slice(max(0, c0-k), c0+k)); m = test[s]; rr, cc = np.nonzero(m)
    if not len(rr): return None
    X_, Z_ = xy(rr+s[0].start, cc+s[1].start); i = np.argmin(np.hypot(X_-x, Z_-z)); return float(X_[i]), float(Z_[i])
dryland = (Sf < -5) & (bd > 0)
STN = {'rajshahi': (88.6081, 24.3739, 'Rajshahi station'), 'chapai': (88.2804, 24.5989, 'Chapainawabganj station'), 'amnura': (88.3988, 24.6273, 'Amnura Junction'), 'rohanpur': (88.3195, 24.8207, 'Rohanpur station'), 'nachole': (88.4027, 24.7248, 'Nachole station'), 'naogaon': (88.9753, 24.7985, 'Santahar Junction')}
SIGHT = {'puthia': ('Puthia Rajbari and the Shiva temple', 88.8369, 24.3619), 'bagha': ('Bagha mosque', 88.8380, 24.1960), 'sona_masjid': ('Choto Sona Mosjid', 88.1433, 24.8136), 'rajshahi': ('Padma Garden on the T-badh', 88.5989, 24.3618), 'natore': ('Natore Rajbari', 88.9915, 24.4195)}
COUR = {'rajshahi': (88.6040, 24.3700), 'chapai': (88.2740, 24.5960), 'naogaon': (88.9420, 24.8090), 'natore': (88.9870, 24.4120), 'kansat': (88.1690, 24.7250), 'baneshwar': (88.7560, 24.3680), 'sapahar': (88.5910, 25.1250)}
orch_old = cv2.erode(((B == 4) & (Sf < -10) & (bd > 0)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
orch_young = cv2.erode(((B == 9) & (Sf < -10) & (bd > 0)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
any_ground = cv2.erode((np.isin(B, (1, 2, 3, 4, 9)) & (Sf < -12) & (bd > 0)).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
places = []
for i, p in enumerate(P):
    c = C[i]; o = dict(key=p['key'], id=i, en=p['en'], bn=p['bn'], spot=p['spot'], kind=p['kind'], x=round(float(c[0]), 1), z=round(float(c[1]), 1), r=round(float(R[i])), lon=p['lon'], lat=p['lat'])
    hd = pos[head[i]]; b_ = near_cell(hd[0], hd[1], dryland & (hh < 14), 260); o['board'] = [round(v, 1) for v in b_]; o['road'] = [round(float(v), 1) for v in hd]
    # orchard blocks: old trees 9 m apart, young ones 4 m. Each block is a grid round its centre, turned by rot
    want = {'orchard': 8, 'barind': 8, 'haat': 3, 'heritage': 4, 'station': 3, 'town': 2}[p['kind']]; S = []
    for young in ((False, True) if p['kind'] == 'barind' else (False,)):
        m_ = orch_young if young else orch_old; rr, cc = np.nonzero(m_); X_, Z_ = xy(rr, cc); mm = (np.hypot(X_-c[0], Z_-c[1]) < R[i]*.75) & (np.hypot(X_-c[0], Z_-c[1]) > 90); X_, Z_ = X_[mm], Z_[mm]
        if not len(X_):
            rr, cc = np.nonzero(any_ground); X_, Z_ = xy(rr, cc); mm = (np.hypot(X_-c[0], Z_-c[1]) < R[i]*.7) & (np.hypot(X_-c[0], Z_-c[1]) > 120); X_, Z_ = X_[mm], Z_[mm]
        for k in np.argsort(np.hypot(X_-b_[0], Z_-b_[1])+rng.random(len(X_))*120):
            if all(np.hypot(X_[k]-s['x'], Z_[k]-s['z']) > 96 for s in S): S.append(dict(x=round(float(X_[k])), z=round(float(Z_[k])), rot=int(rng.integers(0, 6))*15, young=bool(young)))
            if len([s for s in S if s['young'] == young]) >= (want//2 if p['kind'] == 'barind' else want): break
    o['baguns'] = S
    if p['kind'] == 'haat' or p['key'] in ('chapai', 'rajshahi', 'rohanpur'):
        d_ = np.hypot(MP[:, 0]-c[0], MP[:, 1]-c[1]); k = int(np.argmin(d_+np.where(at(Sf, MP[:, 0], MP[:, 1]) < -8, 0, 1e4))); x0, z0, ang = MP[k]; dx, dz = np.cos(ang), np.sin(ang); nx, nz_ = -dz, dx; ar = []
        for t in range(-5, 5):
            for side in (-1, 1):
                if len(ar) < 10 and t % 2 == (0 if side < 0 else 1): ar.append(dict(x=round(float(x0+dx*(t*14+7)+nx*side*13), 1), z=round(float(z0+dz*(t*14+7)+nz_*side*13), 1), face=int(round(np.degrees(np.arctan2(-nx*side, -nz_*side)))) % 360))
        o['arots'] = ar; o['haatRoad'] = [round(float(x0), 1), round(float(z0), 1), round(float(np.degrees(ang)), 1)]
    if p['key'] in STN:
        lo, la, nme = STN[p['key']]; x, z = [float(v[0]) for v in to_game(lo, la)]; dd, kk = rtree.query([x, z]); px_, pz_ = RP[kk]; k2 = min(kk+1, len(RP)-1); ang = np.degrees(np.arctan2(RP[k2][1]-RP[max(kk-1, 0)][1], RP[k2][0]-RP[max(kk-1, 0)][0]))
        o['station'] = dict(en=nme, x=round(float(px_), 1), z=round(float(pz_), 1), dir=round(float(ang), 1), off=round(float(dd), 1))
    if p['key'] in SIGHT:
        nme, lo, la = SIGHT[p['key']]; x, z = [float(v[0]) for v in to_game(lo, la)]; t = near_cell(x, z, dryland, 200); o['sight'] = dict(en=nme, x=round(t[0], 1), z=round(t[1], 1))
    if p['key'] in COUR:
        lo, la = COUR[p['key']]; x, z = [float(v[0]) for v in to_game(lo, la)]; t = near_cell(x, z, dryland, 200); o['courier'] = [round(t[0], 1), round(t[1], 1)]
    if p['key'] == 'rajshahi':
        x, z = [float(v[0]) for v in to_game(88.6001, 24.3660)]; o['retail'] = [round(v, 1) for v in near_cell(x, z, dryland, 120)]
        x, z = [float(v[0]) for v in to_game(88.5697, 24.3612)]; t = near_cell(x, z, (Sd > 2) & (Sd < 12), 300); o['ghat'] = dict(en='T-badh', x=round(t[0], 1), z=round(t[1], 1))
    o['links'] = sorted([[j, round(float(length[i, j]))] for j in range(len(P)) if j != i], key=lambda q: q[1]); places.append(o)
    print(p['key'].ljust(12), 'baguns', len(S), 'arots', len(o.get('arots', [])), 'station', o.get('station', {}).get('off'), 'board', o['board'])
want = {'পদ্মা': ('Padma', 'পদ্মা'), 'Ganga': ('Padma', 'পদ্মা'), 'Punarbhava river': ('Punarbhaba', 'পুনর্ভবা'), 'ছোট যমুনা নদী': ('Little Jamuna', 'ছোট যমুনা'), 'বড়াল নদী': ('Baral', 'বড়াল'), 'Pāgla Nadī': ('Pagla', 'পাগলা'), 'Pāgla Nadi': ('Pagla', 'পাগলা'), 'পাগলা নদী': ('Pagla', 'পাগলা'), 'Padma': ('Padma', 'পদ্মা'), 'Padma River': ('Padma', 'পদ্মা'), 'পদ্মা নদী': ('Padma', 'পদ্মা'), 'Ganges': ('Padma', 'পদ্মা'), 'Mahananda': ('Mahananda', 'মহানন্দা'), 'Mahananda River': ('Mahananda', 'মহানন্দা'), 'মহানন্দা নদী': ('Mahananda', 'মহানন্দা'), 'Punarbhaba': ('Punarbhaba', 'পুনর্ভবা'), 'Punarbhaba River': ('Punarbhaba', 'পুনর্ভবা'), 'পুনর্ভবা নদী': ('Punarbhaba', 'পুনর্ভবা'), 'Atrai': ('Atrai', 'আত্রাই'), 'Atrai River': ('Atrai', 'আত্রাই'), 'আত্রাই নদী': ('Atrai', 'আত্রাই'), 'Baral': ('Baral', 'বড়াল'), 'Baral River': ('Baral', 'বড়াল'), 'Pagla': ('Pagla', 'পাগলা'), 'Pagla River': ('Pagla', 'পাগলা'), 'Shib River': ('Shib', 'শিব'), 'Barnai': ('Barnai', 'বারনই'), 'Barnai River': ('Barnai', 'বারনই'), 'Little Jamuna': ('Little Jamuna', 'ছোট যমুনা'), 'Chhoto Jamuna': ('Little Jamuna', 'ছোট যমুনা')}
nr = json.load(open(f'{RAW}/named_rivers.json')); print('named rivers in data', list(nr)[:40]); rv = {}
for k, (e, bn) in want.items():
    if k in nr: rv.setdefault(e, dict(en=e, bn=bn, lines=[]))['lines'] += nr[k]
rivers = list(rv.values())
dq = pq.read_table(f'{RAW}/division_area.parquet'); BDg = max((gg for gg, s, c in zip(shapely.from_wkb(dq['geometry'].to_pylist()), dq['subtype'].to_pylist(), dq['country'].to_pylist()) if s == 'country' and c == 'BD'), key=lambda gg: gg.area)
bl = BDg.boundary.intersection(shapely.box(87.9, 24.0, 89.2, 25.35)); bl = [l for l in (bl.geoms if hasattr(bl, 'geoms') else [bl]) if l.length > .05]; border = []
for l in (shapely.line_merge(shapely.MultiLineString(bl)).geoms if len(bl) > 1 else bl):
    cc_ = np.asarray(shapely.segmentize(l, .002).coords); x, z = to_game(cc_[:, 0], cc_[:, 1], 40); m = (x > -200) & (x < W+200) & (z > -200) & (z < H+200)
    if m.sum() > 1: border.append(np.round(np.asarray(shapely.simplify(shapely.LineString(np.c_[x, z][m]), 3).coords)).astype(int).tolist())
open(f'{OUT}/places.json', 'w').write('[\n'+',\n'.join(J(o) for o in places)+'\n]\n'); open(f'{OUT}/routes.json', 'w').write(J(lines_)); open(f'{OUT}/roads.json', 'w').write(J(roads)); open(f'{OUT}/rivers.json', 'w').write(J(rivers)); open(f'{OUT}/border.json', 'w').write(J(border)); open(f'{OUT}/rails.json', 'w').write(J(rails_out))
json.dump(dict(version=1, worldM=[W, H], chunkM=1024, cells=128, gutter=1, cellM=8, planes=['dry', 'flood', 'ground', 'height'], ground={1: 'field', 2: 'village trees', 3: 'Barind field', 4: 'orchard', 5: 'grass', 6: 'sand', 7: 'town', 8: 'beel bed', 9: 'young orchard'}, heightStepM=.4, scale=dict(countryside='1 game m = 10 real m', places='about 1 game m = 3.3 real m at the centre'), corner=dict(lon=LON0, lat=LAT0), lens=dict(scale=SCALE, core=CORE, rmax=RMAX, mx=round(MX, 3), mz=MZ)), open(f'{OUT}/manifest.json', 'w'), indent=1)
pairs = [('rajshahi', 'baneshwar'), ('rajshahi', 'chapai'), ('chapai', 'kansat'), ('rajshahi', 'sapahar'), ('kansat', 'rohanpur'), ('baneshwar', 'puthia'), ('nachole', 'rohanpur'), ('sapahar', 'porsha'), ('rajshahi', 'godagari')]
print([(x, y, round(length[KEY[x], KEY[y]])) for x, y in pairs])
