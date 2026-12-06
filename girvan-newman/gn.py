from collections import deque, defaultdict
from metrics import modularity

def edge_betweenness(adj):
    eb = defaultdict(float)
    for s in adj:
        S, P = [], {v: [] for v in adj}
        sigma = dict.fromkeys(adj, 0)
        sigma[s] = 1
        dist = dict.fromkeys(adj, -1)
        dist[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            S.append(v)
            for w in adj[v]:
                if dist[w] < 0:
                    dist[w] = dist[v] + 1 
                    q.append(w)
                if dist[w] == dist[v] + 1:
                    sigma[w] += sigma[v]
                    P[w].append(v)
        delta = dict.fromkeys(adj, 0.0)
        while S:
            w = S.pop()
            for v in P[w]:
                c = sigma[v] / sigma[w] * (1 + delta[w])
                eb[tuple(sorted((v, w)))] += c
                delta[v] += c
    return {e: b / 2 for e, b in eb.items()}

def components(adj):
    seen, comps = set(), []
    for s in adj:
        if s in seen: continue
        comp, stack = {s}, [s]; seen.add(s)
        while stack:
            v = stack.pop()
            for w in adj[v]:
                if w not in seen:
                    seen.add(w); comp.add(w); stack.append(w)
        comps.append(comp)
    return comps

def girvan_newman(G):
    adj = {u: set(G[u]) for u in G}
    n_prev = len(components(adj))
    history = []
    while any(adj[u] for u in adj):
        eb = edge_betweenness(adj)
        u, v = max(eb, key=eb.get)
        adj[u].discard(v); adj[v].discard(u)
        comps = components(adj)
        if len(comps) > n_prev:
            n_prev = len(comps)
            history.append((len(comps), comps, modularity(G, comps)))
    return history

def best_partition(history):
    return max(history, key=lambda h: h[2])
