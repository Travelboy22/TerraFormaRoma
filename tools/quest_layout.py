# TerraFormaRoma, by Travelboy22.
# Automatic quest layouts, so dependency lines don't cross or run under other quests.
#   'auto'   layered (Sugiyama-style): every quest one column right of its latest same-chapter dependency,
#            rows ordered by repeated barycenter sweeps (long links get placeholder slots), then a check
#            that no straight line passes under a quest it doesn't belong to.
#   'radial' one centre quest (the first) with the others on a circle around it.
#   'grid'   quests in rows of `columns`; quests named in `final` sit centred below the grid.
# Cross-chapter dependencies are ignored here: FTB Quests draws no line for them.
import math

X_STEP = 2.5
Y_STEP = 2.0


def _internal_deps(q, keys):
    return [d for d in q.get('deps', []) if '.' not in d and d in keys]


def _layers(quests):
    keys = {q['key'] for q in quests}
    by = {q['key']: q for q in quests}
    layer = {}

    def depth(k, seen=()):
        if k in layer:
            return layer[k]
        ds = _internal_deps(by[k], keys)
        layer[k] = 0 if not ds else 1 + max(depth(d, seen + (k,)) for d in ds)
        return layer[k]
    for q in quests:
        depth(q['key'])
    return layer


def _crosses(order, edges, li):
    pos_a = {n: i for i, n in enumerate(order[li])}
    pos_b = {n: i for i, n in enumerate(order[li + 1])}
    es = [(pos_a[a], pos_b[b]) for a, b in edges if a in pos_a and b in pos_b]
    return sum(1 for i in range(len(es)) for j in range(i + 1, len(es))
               if (es[i][0] - es[j][0]) * (es[i][1] - es[j][1]) < 0)


def _segments(quests, pos):
    keys = {q['key'] for q in quests}
    return [(d, q['key']) for q in quests for d in _internal_deps(q, keys)]


def _score(quests, pos, lines=None):
    """Crossing lines and lines passing under a quest (closer than 0.6 to its centre), weighted."""
    lines = lines or _segments(quests, pos)

    def o(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    cross = 0
    for i in range(len(lines)):
        a, b = lines[i]
        for j in range(i + 1, len(lines)):
            c, d = lines[j]
            if len({a, b, c, d}) < 4:
                continue
            p1, p2, p3, p4 = pos[a], pos[b], pos[c], pos[d]
            if o(p1, p2, p3) * o(p1, p2, p4) < 0 and o(p3, p4, p1) * o(p3, p4, p2) < 0:
                cross += 1
    under = 0
    for a, b in lines:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        L2 = (x2 - x1) ** 2 + (y2 - y1) ** 2 or 1
        for k, (x, y) in pos.items():
            if k in (a, b):
                continue
            t = ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / L2
            if 0 < t < 1:
                px, py = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
                if (px - x) ** 2 + (py - y) ** 2 < 0.36:
                    under += 1
    return cross, under


def _refine(quests, pos):
    lines = _segments(quests, pos)

    def cost():
        c, u = _score(quests, pos, lines)
        # vertical drop per line, plus extra for lines spanning several columns (long diagonals)
        length = sum(abs(pos[a][1] - pos[b][1]) / Y_STEP * (1 + 0.5 * (abs(pos[b][0] - pos[a][0]) / X_STEP - 1))
                     for a, b in lines)
        return c * 10 + u * 12 + length * 1.0
    best = cost()
    for _ in range(10):
        improved = False
        for q in quests:
            k = q['key']
            x, y = pos[k]
            lo = max([pos[a][0] for a, b in lines if b == k], default=-1e9)   # stay right of dependencies
            hi = min([pos[b][0] for a, b in lines if a == k], default=1e9)    # and left of dependents
            for dx in (0, 1, -1, 2):
                nx = x + dx * X_STEP
                if not (lo < nx < hi) or nx < 0:
                    continue
                used = {pos[m][1] for m in pos if m != k and pos[m][0] == nx}
                for dy in (0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6, 7, -7):
                    ny = y + dy * Y_STEP
                    if (dx, dy) == (0, 0) or ny in used:
                        continue
                    ox, oy = pos[k]
                    pos[k] = (nx, ny)
                    c = cost()
                    if c < best - 1e-9:
                        best, improved = c, True
                    else:
                        pos[k] = (ox, oy)
            x, y = pos[k]
        if not improved:
            break
    return _score(quests, pos, lines)


def _auto_once(quests):
    keys = {q['key'] for q in quests}
    layer = _layers(quests)
    nlayers = max(layer.values()) + 1
    # Edges between adjacent layers; long links get one placeholder per skipped layer.
    edges, dummy = [], 0
    nodes_in = {i: [] for i in range(nlayers)}
    for q in quests:                       # keep file order as the initial order
        nodes_in[layer[q['key']]].append(q['key'])
    for q in quests:
        for d in _internal_deps(q, keys):
            prev = d
            for li in range(layer[d] + 1, layer[q['key']]):
                dummy += 1
                name = f'~{dummy}'
                nodes_in[li].append(name)
                edges.append((prev, name))
                prev = name
            edges.append((prev, q['key']))
    order = [nodes_in[i] for i in range(nlayers)]
    ups = {}
    downs = {}
    for a, b in edges:
        downs.setdefault(a, []).append(b)
        ups.setdefault(b, []).append(a)

    def sweep(down):
        rng = range(1, nlayers) if down else range(nlayers - 2, -1, -1)
        for li in rng:
            ref = order[li - 1] if down else order[li + 1]
            rpos = {n: i for i, n in enumerate(ref)}
            nb = ups if down else downs
            cur = {n: i for i, n in enumerate(order[li])}

            def bary(n):
                ps = [rpos[m] for m in nb.get(n, []) if m in rpos]
                return sum(ps) / len(ps) if ps else cur[n]
            order[li] = sorted(order[li], key=lambda n: (bary(n), cur[n]))

    best = [list(o) for o in order]
    best_c = sum(_crosses(order, edges, i) for i in range(nlayers - 1))
    for it in range(24):
        sweep(it % 2 == 0)
        c = sum(_crosses(order, edges, i) for i in range(nlayers - 1))
        if c < best_c:
            best, best_c = [list(o) for o in order], c
    order = best

    # Rows: centre every column, then pull each quest towards the row of its dependencies where free.
    pos = {}
    for li, col in enumerate(order):
        n = len(col)
        for i, k in enumerate(col):
            pos[k] = (li * X_STEP, (i - (n - 1) / 2) * Y_STEP)
    for _ in range(3):
        for li in range(1, nlayers):
            col = order[li]
            taken = []
            for k in col:
                ys = [pos[m][1] for m in ups.get(k, []) if m in pos]
                want = round((sum(ys) / len(ys)) / Y_STEP) * Y_STEP if ys else pos[k][1]
                y = want
                # keep column order: never above the previous quest in this column
                if taken:
                    y = max(y, taken[-1] + Y_STEP)
                taken.append(y)
                pos[k] = (li * X_STEP, y)
            # re-centre the column around the mean of what it wanted, to stay compact
    # A straight line must not run under a quest it doesn't belong to: nudge such quests down a row.
    real = {q['key'] for q in quests}
    for _ in range(4):
        moved = False
        lines = []
        for q in quests:
            for d in _internal_deps(q, keys):
                lines.append((d, q['key']))
        for a, b in lines:
            (x1, y1), (x2, y2) = pos[a], pos[b]
            for k in real:
                if k in (a, b):
                    continue
                x, y = pos[k]
                if not (min(x1, x2) < x < max(x1, x2)):
                    continue
                ly = y1 + (y2 - y1) * (x - x1) / (x2 - x1)
                if abs(ly - y) < 0.75:
                    col = [m for m in real if pos[m][0] == x and pos[m][1] >= y]
                    for m in col:
                        pos[m] = (pos[m][0], pos[m][1] + Y_STEP)
                    moved = True
        if not moved:
            break
    pos = {k: pos[k] for k in real}
    cross, under = _refine(quests, pos)
    miny = min(pos[k][1] for k in real)
    for q in quests:
        x, y = pos[q['key']]
        q['x'], q['y'] = round(x, 2), round(y - miny, 2)
    return cross + under


def auto(quests, tries=40):
    """Run the layered layout from several starting orders (file order first) and keep the best."""
    import random
    rnd = random.Random(7)
    best, best_xy = None, None
    order = list(quests)
    for t in range(tries):
        trial = order if t == 0 else rnd.sample(order, len(order))
        left = _auto_once(trial)
        span = max(q['y'] for q in quests)
        score = (left, span)
        if best is None or score < best:
            best, best_xy = score, {q['key']: (q['x'], q['y']) for q in quests}
        if left == 0 and t >= 3:
            break
    for q in quests:
        q['x'], q['y'] = best_xy[q['key']]
    return best[0]


def radial(quests):
    centre, rest = quests[0], quests[1:]
    centre['x'], centre['y'] = 0.0, 0.0
    r = max(3.0, len(rest) * 1.6 / (2 * math.pi))
    for i, q in enumerate(rest):
        a = -math.pi / 2 + 2 * math.pi * i / len(rest)
        q['x'], q['y'] = round(r * math.cos(a), 2), round(r * math.sin(a), 2)


def grid(quests, columns, final=()):
    cells = [q for q in quests if q['key'] not in final]
    finals = [q for q in quests if q['key'] in final]
    for i, q in enumerate(cells):
        q['x'], q['y'] = (i % columns) * 2.0, (i // columns) * 2.0
    rows = (len(cells) + columns - 1) // columns
    for j, q in enumerate(finals):
        q['x'], q['y'] = (columns - 1) * 1.0 + (j - (len(finals) - 1) / 2) * 3.0, rows * 2.0 + 1.5


def apply(chapter):
    kind = chapter.get('layout')
    qs = chapter['quests']
    if kind == 'auto':
        return auto(qs)
    if kind == 'radial':
        radial(qs)
    elif kind == 'grid':
        grid(qs, chapter.get('columns', 10), chapter.get('final', ()))
    return 0
