# 產生各張地圖的海岸線：python3 tools/mapland.py <放 land-50m.geojson、land-110m.geojson 的資料夾>
# 資料：Natural Earth（公有領域），取自 npm 套件 world-atlas。結果寫到 src/mapland.json，平常建置不必重跑。
import sys, os, json, math
from shapely.geometry import shape, box
from shapely.ops import unary_union
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT + '/src'); import maps_src as S
G = sys.argv[1]
def proj(bb):
    w, s, e, n = bb; c = math.cos(math.radians((s + n) / 2)); k = 600.0 / ((e - w) * c)
    return (lambda lon, lat: ((lon - w) * c * k, (n - lat) * k)), 600, (n - s) * k
out = {}
cache = {}
for m in S.M:
    res = m.get('land', '50m')
    if res not in cache:
        raw = shape(json.load(open(G + '/land-%s.geojson' % res))['features'][0]['geometry'])
        # 跨越 180° 經線的小島會變成橫貫全圖的細條，先拿掉
        cache[res] = unary_union([q.buffer(0) for q in raw.geoms if not (q.bounds[2] - q.bounds[0] > 300 and q.bounds[3] - q.bounds[1] < 5)])
    w, s, e, n = m['bb']; f, W, H = proj(m['bb'])
    g = cache[res].intersection(box(w - 0.5, s - 0.5, e + 0.5, n + 0.5))
    tol = (e - w) / 600.0 * 0.6
    g = g.simplify(tol, preserve_topology=True)
    polys = [g] if g.geom_type == 'Polygon' else [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
    d = []
    for p in polys:
        if p.area < tol * tol * 6: continue
        for ring in [p.exterior] + list(p.interiors):
            pts = ['%.1f,%.1f' % f(x, y) for x, y in ring.coords]
            d.append('M' + 'L'.join(pts) + 'Z')
    out[m['id']] = ''.join(d)
    print(m['id'], len(out[m['id']]))
json.dump(out, open(ROOT + '/src/mapland.json', 'w'), separators=(',', ':'))
