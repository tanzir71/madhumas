"""Bake the Rajshahi mango belt.   python3 bake.py <raw data folder> <public/world folder>
Raw folder: wc.tif (ESA WorldCover 2021), gsw.tif (JRC occurrence), dem/12_x_y.png (terrain tiles), segment/water/land_use/division_area.parquet (Overture Maps).
Writes one gzip file per 1,024 m chunk: four planes of 130 x 130 bytes (one gutter cell on every side):
  0 dry   signed metres to the dry-season water edge, + 128. Above 128 is water.
  1 flood the same for the monsoon edge
  2 ground id, + 128 outside Bangladesh
  3 height above the water, 0.4 m steps
Ground ids: 1 field, 2 village trees, 3 Barind field, 4 orchard, 5 grass, 6 sand, 7 town, 8 beel bed, 9 young orchard"""
import sys, json, gzip, math, os
import numpy as np, cv2, rasterio, shapely, pyarrow.parquet as pq
from rasterio.windows import from_bounds
from scipy import ndimage as ndi
from lens import *
RAW, OUT = sys.argv[1], sys.argv[2]; CH = os.path.join(OUT, 'chunks'); os.makedirs(CH, exist_ok=True)
F = 4; fw, fh = W//F, H//F                     # fine grid, 4 m
gx = (np.arange(-8, fw+8)+.5)*F; gz = (np.arange(-8, fh+8)+.5)*F; PAD = 8
X, Z = np.meshgrid(gx, gz); LON, LAT = to_lonlat(X, Z); print('grid', X.shape)
box = [LON.min()-.02, LAT.min()-.02, LON.max()+.02, LAT.max()+.02]
def sample(path, interp):
    with rasterio.open(path) as r:
        w = from_bounds(*box, r.transform).round_offsets().round_lengths(); a = r.read(1, window=w, boundless=True, fill_value=0); t = r.window_transform(w)
    px = ((LON-t.c)/t.a-.5).astype(np.float32); py = ((LAT-t.f)/t.e-.5).astype(np.float32)
    return cv2.remap(a, px, py, interp, borderMode=cv2.BORDER_REPLICATE)
wc = sample(f'{RAW}/wc.tif', cv2.INTER_NEAREST)
with rasterio.open(f'{RAW}/gsw.tif') as r:
    w = from_bounds(*box, r.transform).round_offsets().round_lengths(); a = r.read(1, window=w, boundless=True, fill_value=0).astype(np.float32); a[a > 100] = 0; t = r.window_transform(w)
occ = cv2.remap(cv2.GaussianBlur(a, (0, 0), .7), ((LON-t.c)/t.a-.5).astype(np.float32), ((LAT-t.f)/t.e-.5).astype(np.float32), cv2.INTER_LINEAR)
# ---- height: the Barind tract stands a few metres over the floodplain
z = 12; n = 2**z; fs = [f for f in os.listdir(f'{RAW}/dem') if f.startswith('12_')]; xs = sorted({int(f.split('_')[1]) for f in fs}); ys = sorted({int(f.split('_')[2][:-4]) for f in fs})
mos = np.zeros((len(ys)*256, len(xs)*256), np.float32)
for f in fs:
    i, j = int(f.split('_')[1])-xs[0], int(f.split('_')[2][:-4])-ys[0]; q = cv2.imread(f'{RAW}/dem/{f}').astype(np.float32); mos[j*256:j*256+256, i*256:i*256+256] = q[..., 2]*256+q[..., 1]+q[..., 0]/256-32768
mos = np.clip(mos, 5, 60); dem = cv2.GaussianBlur(cv2.medianBlur(mos, 5), (0, 0), 6)
px = (((LON+180)/360*n-xs[0])*256-.5).astype(np.float32); py = (((1-np.arcsinh(np.tan(np.radians(LAT)))/math.pi)/2*n-ys[0])*256-.5).astype(np.float32)
dem = cv2.remap(dem, px, py, cv2.INTER_CUBIC); s = lambda t: np.clip(t, 0, 1)**2*(3-2*np.clip(t, 0, 1))
hgt = 1.2+6.5*s((dem-19)/14); print('dem at places', {p['key']: round(float(dem[int(c[1]/F)+PAD, int(c[0]/F)+PAD]), 1) for p, c in zip(P, C)})
# ---- vectors
def table(n, cols): q = pq.read_table(f'{RAW}/{n}.parquet', columns=cols+['geometry']); return shapely.from_wkb(q['geometry'].to_pylist()), {c: q[c].to_pylist() for c in cols}
def pts(line): c = np.asarray(line.coords); x, y = to_game(c[:, 0], c[:, 1], 40); return np.c_[x, y]
def pix(p): return np.round((p/F+PAD-.5)*16).astype(np.int32)
inside = shapely.box(*box)
def polys(g):
    g = g.intersection(inside) if not inside.contains(g) else g
    return [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and not q.is_empty]
def lines(g):
    g = g.intersection(inside) if not inside.contains(g) else g
    return [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'LineString' and len(q.coords) > 1]
blank = lambda: np.zeros(X.shape, np.uint8)
near = np.full(X.shape, 1e9, np.float32); kind = np.zeros(X.shape, np.int16)
for i, (cx, cz) in enumerate(C): d = np.hypot(X-cx, Z-cz)/R[i]; m = d < near; near[m] = d[m]; kind[m] = i
gw, aw = table('water', ['subtype', 'names']); wpoly, river, stream = blank(), blank(), blank(); named = {}; nd = 0
for g, s_, nm in zip(gw, aw['subtype'], aw['names']):
    if not g.intersects(inside): continue
    if g.geom_type in ('Polygon', 'MultiPolygon'):
        if s_ == 'human_made': continue
        if s_ == 'pond':      # big ponds and dighis only, and only where the map opens up round a place
            a_ = g.area*MX*MZ; c_ = g.centroid; cx, cz = [float(v[0]) for v in to_game(c_.x, c_.y, 30)]
            if a_ < 9000 or min(np.hypot(C[:, 0]-cx, C[:, 1]-cz)/R) > .85: continue
            nd += 1
        for q in polys(g): cv2.fillPoly(wpoly, [pix(pts(shapely.segmentize(q.exterior, .001)))], 255, shift=4)
    elif s_ in ('river', 'stream', 'canal'):
        for q in lines(g):
            p = pts(shapely.segmentize(q, .001)); cv2.polylines(river if s_ == 'river' else stream, [pix(p)], False, 255, 1, shift=4)
            k = (nm or {}).get('primary')
            if k and s_ == 'river': named.setdefault(k, []).append(p)
print('dighis kept', nd)
gd, ad = table('division_area', ['subtype', 'country']); bd = blank()
land = [g for g, s_, c in zip(gd, ad['subtype'], ad['country']) if s_ == 'country' and c == 'BD']; BD = max(land, key=lambda g: g.area)
for q in polys(BD.intersection(inside)): cv2.fillPoly(bd, [pix(pts(shapely.segmentize(q.exterior, .002)))], 255, shift=4)
gl, al = table('land_use', ['subtype', 'class']); orch = blank(); no = 0
for g, c in zip(gl, al['class']):
    if c == 'orchard':
        for q in polys(g): cv2.fillPoly(orch, [pix(pts(shapely.segmentize(q.exterior, .001)))], 255, shift=4); no += 1
print('orchard polygons from the map', no)
# ---- water at two levels. Rivers get a least width, so the banks read as rivers
dist = lambda m: cv2.distanceTransform((m == 0).astype(np.uint8), cv2.DIST_L2, 5)*F
dr, ds = dist(river), dist(stream)
lake = (wpoly > 0) & (dist(wpoly == 0) < 60)
dry = (occ > 62) | ((wc == 80) & (occ > 30)) | (lake & ((occ > 20) | (dr < 60))) | (wpoly > 0) & (dr > 200)
flood = (occ > 16) | dry | (wc == 90) | (wpoly > 0)
dry &= hgt < 3.2; flood &= hgt < 3.6
def clean(m, k): m = m.astype(np.uint8); m = ndi.binary_opening(m, iterations=1); lab, c = ndi.label(m); s_ = np.bincount(lab.ravel()); s_[0] = 0; return (s_ > k)[lab]
dry = clean(dry, 160) | (dr < 9) | ((ds < 2.5) & (near < 1)) | (wpoly > 0); flood = clean(flood, 300) | dry | (dr < 14) | ((ds < 4) & (near < 1))
sd = lambda m: cv2.GaussianBlur((cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5)-cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5)).astype(np.float32)*F, (0, 0), 1.1)
Sd, Sf = sd(dry), sd(flood); Sf = np.maximum(Sf, Sd+1.5)
# ---- ground
def nz(s_, seed):      # smooth noise, 0 to 1
    r = np.random.default_rng(seed).random((int(X.shape[0]*F/s_)+3, int(X.shape[1]*F/s_)+3)).astype(np.float32); return cv2.remap(r, ((X-X.min())/s_).astype(np.float32), ((Z-Z.min())/s_).astype(np.float32), cv2.INTER_CUBIC)
barind = (dem > 23.5) & (wc != 80)
B = np.full(X.shape, 1, np.uint8); B[barind & ((wc == 40) | (wc == 30) | (wc == 20) | (wc == 60))] = 3
B[(wc == 20) | (wc == 30)] = np.where(barind[(wc == 20) | (wc == 30)], 3, 5); B[wc == 60] = np.where(barind[wc == 60], 3, 6); B[(occ > 12) & (wc != 10) & (wc != 50)] = 8
built = (wc == 50).astype(np.uint8); dbuilt = cv2.distanceTransform(1-built, cv2.DIST_L2, 5)*F
tree = (wc == 10); B[tree] = 2
# Old orchards: tree cover in the mango belts away from houses. The map draws almost none, so the belts decide
belt = {'shibganj': 1.0, 'kansat': 1.0, 'sona_masjid': .9, 'bholahat': .95, 'rohanpur': .8, 'chapai': .7, 'puthia': .95, 'baneshwar': .95, 'charghat': .95, 'bagha': .85, 'godagari': .75, 'mohanpur': .6, 'rajshahi': .45, 'natore': .35, 'amnura': .7, 'nachole': .55, 'tanore': .5, 'niamatpur': .55, 'porsha': .6, 'sapahar': .7, 'naogaon': .25}
reach = np.array([belt.get(p['key'], .3) for p in P])[kind]*np.clip(1.3-.12*near, .3, 1)
n1 = nz(140, 3)*.6+nz(55, 4)*.4; loose = np.minimum(near, 2.5)/2.5+(nz(260, 12)-.5)*.5
old = tree & (dbuilt > 6) & (n1 > .74-.5*reach) & (Sf < -6)
B[old | ((orch > 0) & (Sf < -4))] = 4
# Young high-density orchards: Amrapali and its kin on Barind fields round the Barind places
yb = {'porsha': .8, 'sapahar': .85, 'niamatpur': .7, 'nachole': .65, 'tanore': .45, 'godagari': .4, 'amnura': .35, 'mohanpur': .3}
yr = np.array([yb.get(p['key'], 0) for p in P])[kind]; young = (B == 3) & (nz(110, 21) > .74-.36*yr) & (near < 1.8) & (Sf < -8)
B[young] = 9
B[wc == 50] = 7
B[bd == 0] = np.where(B[bd == 0] == 9, 1, B[bd == 0])
h = hgt*np.clip((-Sf)/26, 0, 1)**.8; h = cv2.GaussianBlur(h, (0, 0), 1.0)
# ---- write
np.savez_compressed(f'{RAW}/fine.npz', Sd=Sd.astype(np.float16), Sf=Sf.astype(np.float16), B=B, h=h.astype(np.float16), bd=bd, dem=dem.astype(np.float16))
pick = lambda a: cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA if a.dtype != np.uint8 else cv2.INTER_NEAREST)
cd, cf, cb, chh, cbd = pick(Sd), pick(Sf), pick(B), pick(h.astype(np.float32)), pick(bd); off = PAD//2; total = 0; N = 128
q8 = lambda a: np.clip(np.round(a)+128, 0, 255).astype(np.uint8)
for j in range(H//1024):
    for i in range(W//1024):
        s_ = (slice(off+j*N-1, off+j*N+N+1), slice(off+i*N-1, off+i*N+N+1)); b = cb[s_] | np.where(cbd[s_] > 0, 0, 128).astype(np.uint8)
        raw_ = np.concatenate([q8(cd[s_]).ravel(), q8(cf[s_]).ravel(), b.ravel(), np.clip(np.round(chh[s_]/.4), 0, 255).astype(np.uint8).ravel()]); d = gzip.compress(raw_.tobytes(), 9, mtime=0); total += len(d); open(f'{CH}/{i}_{j}.gz', 'wb').write(d)
print('chunks', (W//1024)*(H//1024), round(total/1e6, 2), 'MB')
named = {k: [shapely.simplify(shapely.LineString(p), 6) for p in v if len(p) > 1] for k, v in named.items()}
json.dump({k: [np.round(np.asarray(l.coords)).astype(int).tolist() for l in v] for k, v in named.items()}, open(f'{RAW}/named_rivers.json', 'w'), ensure_ascii=False)
ids = {1: 'field', 2: 'village trees', 3: 'Barind field', 4: 'orchard', 5: 'grass', 6: 'sand', 7: 'town', 8: 'beel bed', 9: 'young orchard'}; inb = cbd[off:-off, off:-off] > 0
print({ids[k]: round(float((cb[off:-off, off:-off][inb] == k).mean()), 3) for k in ids}); print('dry water', round(float((cd > 0).mean()), 3), 'flood water', round(float((cf > 0).mean()), 3))
