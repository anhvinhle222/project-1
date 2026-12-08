import os, random, time
import networkx as nx
import numpy as np
import pandas as pd
from gn import girvan_newman, best_partition
from metrics import modularity, labels_from_comms, nmi, ari

def run_gn(G, y_true=None):
    t0 = time.time()
    hist = girvan_newman(G)
    dt = time.time() - t0
    k, comms, Q = best_partition(hist)
    y = labels_from_comms(G, comms)
    return dict(k=k, Q=Q, NMI=nmi(y_true, y) if y_true else np.nan,
                ARI=ari(y_true, y) if y_true else np.nan, time_s=dt), hist, comms

def exp_mixing(seeds=3, sizes=(25,)*4, pin=0.3, pouts=(0.01, 0.03, 0.05, 0.08, 0.12, 0.2)):
    y = [i for i, s in enumerate(sizes) for _ in range(s)]
    rows = []
    for pout in pouts:
        for sd in range(seeds):
            G = nx.stochastic_block_model(list(sizes), [[pin if i == j else pout for j in range(len(sizes))] for i in range(len(sizes))], seed=sd)
            G = nx.Graph(G)
            r, _, _ = run_gn(G, y)
            rows.append(dict(p_out=pout, seed=sd, m=G.number_of_edges(), **r))
    df = pd.DataFrame(rows)
    return df.groupby("p_out")[["m", "k", "Q", "NMI", "ARI", "time_s"]].mean().reset_index()

def exp_random(n=100, p=0.06, seeds=5):
    rows = []
    for sd in range(seeds):
        G = nx.gnp_random_graph(n, p, seed=sd)
        G = G.subgraph(max(nx.connected_components(G), key=len)).copy()
        r, _, _ = run_gn(G)
        rows.append(dict(seed=sd, n=G.number_of_nodes(), m=G.number_of_edges(), k=r["k"], Q=r["Q"]))
    return pd.DataFrame(rows)

def ring_of_cliques(nc, cs):
    G = nx.Graph(); y = []
    for c in range(nc):
        nodes = [c * cs + i for i in range(cs)]
        G.add_edges_from((a, b) for i, a in enumerate(nodes) for b in nodes[i + 1:])
        y += [c] * cs
    for c in range(nc):
        G.add_edge(c * cs, ((c + 1) % nc) * cs + 1)
    return G, y

def exp_ring(configs=((8, 5), (16, 5), (24, 5), (30, 5))):
    rows = []
    for nc, cs in configs:
        G, y = ring_of_cliques(nc, cs)
        r, _, _ = run_gn(G, y)
        rows.append(dict(n_cliques=nc, clique_size=cs, n=G.number_of_nodes(), m=G.number_of_edges(), k_true=nc, **r))
    return pd.DataFrame(rows)

def exp_ties(G, y_map, runs=20):
    rows = []
    nodes = list(G.nodes())
    for sd in range(runs):
        rnd = random.Random(sd); order = nodes[:]; rnd.shuffle(order)
        H = nx.Graph(); H.add_nodes_from(order)
        edges = list(G.edges()); rnd.shuffle(edges); H.add_edges_from(edges)
        y = [y_map[v] for v in H.nodes()]
        r, _, _ = run_gn(H, y)
        rows.append(dict(seed=sd, k=r["k"], Q=round(r["Q"], 4), NMI=round(r["NMI"], 4)))
    return pd.DataFrame(rows)

def exp_scaling(ns=(40, 80, 120, 160), avg_deg=6):
    rows = []
    for n in ns:
        G = nx.connected_watts_strogatz_graph(n, avg_deg, 0.1, seed=1)
        r, _, _ = run_gn(G)
        rows.append(dict(n=n, m=G.number_of_edges(), time_s=r["time_s"]))
    return pd.DataFrame(rows)
