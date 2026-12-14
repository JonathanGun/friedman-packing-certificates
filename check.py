"""Check every certificate in certificates/ with interval arithmetic (mpmath.iv).

A certificate gives a container and n pieces by decimal numbers, read as exact. Pieces are regular N-gons of side 1
(vertex k of a piece at angle `angle` + pi/2 + 2 pi k / N from its centre) or circles of radius 1/2. A polygon container is a
regular M-gon of the given side, vertex k at angle `first_vertex_angle` + 2 pi k / M from its centre; a circle container has
the given radius. The check passes when, with every quantity enclosed in an interval:
  - every piece lies inside the container (touching allowed), and
  - no two pieces overlap (touching allowed): two polygons have a separating edge normal, two circles are 1 apart or more.
So the container side (or radius) in the certificate is a proven upper bound for that problem.

usage: python check.py [certificate.json ...]   (default: all of certificates/)   needs: pip install mpmath
"""
import glob, json, sys
from mpmath import iv

iv.prec = 160
PI = iv.pi


def num(s):
    return iv.mpf(s)  # a decimal string, enclosed exactly


def le(a, b):
    """a <= b for certain."""
    return (a - b).b <= 0


def regular(cx, cy, R, a0, k):
    return [(cx + R * iv.cos(a0 + 2 * PI * j / k), cy + R * iv.sin(a0 + 2 * PI * j / k)) for j in range(k)]


def check(c):
    N, M = c['N'], c['M']
    K = c['container']; cx, cy = num(K['cx']), num(K['cy'])
    pcs = []
    for p in c['pieces']:
        x, y = num(p['x']), num(p['y'])
        V = regular(x, y, 1 / (2 * iv.sin(PI / N)), num(p['angle']) + PI / 2, N) if N else None
        pcs.append((x, y, V))
    rad = 1 / (2 * iv.sin(PI / N)) if N else iv.mpf('0.5')  # circumradius of a piece

    # 1. containment
    if M == 0:
        r = num(K['radius'])
        for i, (x, y, V) in enumerate(pcs):
            if N == 0:
                if not (le(iv.mpf('0.5'), r) and le((x - cx) ** 2 + (y - cy) ** 2, (r - iv.mpf('0.5')) ** 2)): return f'piece {i + 1} outside'
            elif not all(le((vx - cx) ** 2 + (vy - cy) ** 2, r ** 2) for vx, vy in V): return f'piece {i + 1} outside'
    else:
        s, a0 = num(K['side']), num(K['first_vertex_angle'])
        ap = s / (2 * iv.tan(PI / M))
        normals = [(iv.cos(a0 + PI / M + 2 * PI * j / M), iv.sin(a0 + PI / M + 2 * PI * j / M)) for j in range(M)]
        for i, (x, y, V) in enumerate(pcs):
            pts, pad = ([(x, y)], iv.mpf('0.5')) if N == 0 else (V, 0)
            for ux, uy in normals:
                if not all(le((px - cx) * ux + (py - cy) * uy + pad, ap) for px, py in pts): return f'piece {i + 1} outside'

    # 2. no overlaps
    for i in range(len(pcs)):
        for j in range(i + 1, len(pcs)):
            (xi, yi, A), (xj, yj, B) = pcs[i], pcs[j]
            d2 = (xi - xj) ** 2 + (yi - yj) ** 2
            if le((2 * rad) ** 2, d2): continue  # circumcircles apart
            if N == 0:
                if not le(iv.mpf(1), d2): return f'pieces {i + 1} and {j + 1} overlap'
                continue
            ok = False
            for P in (A, B):
                for k in range(N):
                    (ax, ay), (bx, by) = P[k], P[(k + 1) % N]
                    nx, ny = by - ay, ax - bx  # an edge normal
                    pa = [vx * nx + vy * ny for vx, vy in A]; pb = [vx * nx + vy * ny for vx, vy in B]
                    if all(le(u, w) for u in pa for w in pb) or all(le(w, u) for u in pa for w in pb): ok = True; break
                if ok: break
            if not ok: return f'pieces {i + 1} and {j + 1}: no separating edge found'
    return None


if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob('certificates/*/*.json'))
    bad = 0
    for f in files:
        c = json.load(open(f)); err = check(c)
        size = c['container'].get('side') or c['container'].get('radius')
        print(f"{f}: {'OK' if err is None else 'FAIL: ' + err}  ({c['problem']}, n={c['n']}, {'side' if c['M'] else 'radius'} {size})")
        bad += err is not None
    print(f'{len(files) - bad} of {len(files)} certificates pass')
    sys.exit(1 if bad else 0)
