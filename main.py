from os import environ, listdir, makedirs, chmod
from heapq import heappop, heappush, heapify
from itertools import islice

inp = environ.get("MAKEFUN_INPUT_DIR", "/input")
out = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
makedirs(out, exist_ok=True)
pop = heappop
push = heappush

for name in listdir(inp):
    if not name.endswith(".in"):
        continue
    with open(inp + "/" + name, "rb") as f:
        it = map(int, f.read().split())
    lines = []
    for _ in range(next(it)):
        n = next(it); m = next(it); s = next(it)
        heap = list(islice(it, s))
        dist = [1 << 62] * (n + 1)
        for h in heap:
            dist[h] = 0
        heapify(heap)
        triples = zip(islice(it, m), islice(it, m), islice(it, m))
        if m < n + n:
            adj = [None] * (n + 1)
            for u, v, w in triples:
                lst = adj[u]
                if lst is None:
                    adj[u] = [(w, v)]
                else:
                    lst.append((w, v))
        else:
            adj = [[] for _ in range(n + 1)]
            for u, v, w in triples:
                adj[u].append((w, v))
        cnt = 0; total = 0
        while heap:
            p = pop(heap)
            u = p & 8191
            d = p >> 13
            if d != dist[u]:
                continue
            cnt += 1; total += d
            lst = adj[u]
            if lst:
                for w, v in lst:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        lines.append(f"{cnt} {total}")
    opath = out + "/" + name[:-3] + ".out"
    with open(opath, "w") as f:
        f.write("\n".join(lines) + "\n")
    chmod(opath, 0o644)
