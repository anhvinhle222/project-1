from math import log, comb
from collections import Counter

def modularity(G, comms):
    m = G.number_of_edges(); Q = 0.0
    for c in comms:
        c = set(c)
        L = sum(1 for u, v in G.edges() if u in c and v in c)
        d = sum(G.degree(v) for v in c)
        Q += L / m - (d / (2 * m)) ** 2
    return Q

def labels_from_comms(G, comms):
    lab = {}
    for i, c in enumerate(comms):
        for v in c: lab[v] = i
    return [lab[v] for v in G.nodes()]

def nmi(a, b):
    n = len(a)
    ca, cb, cab = Counter(a), Counter(b), Counter(zip(a, b))
    mi = sum(x / n * log(n * x / (ca[i] * cb[j])) for (i, j), x in cab.items())
    ha = -sum(c / n * log(c / n) for c in ca.values())
    hb = -sum(c / n * log(c / n) for c in cb.values())
    return 1.0 if ha + hb == 0 else mi / ((ha + hb) / 2)

def ari(a, b):
    n = len(a)
    cab = Counter(zip(a, b))
    sij = sum(comb(x, 2) for x in cab.values())
    sa = sum(comb(x, 2) for x in Counter(a).values())
    sb = sum(comb(x, 2) for x in Counter(b).values())
    exp = sa * sb / comb(n, 2)
    mx = (sa + sb) / 2
    return (sij - exp) / (mx - exp)
