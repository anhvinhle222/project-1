import networkx as nx, matplotlib.pyplot as plt, pandas as pd
from itertools import islice
from gn import girvan_newman, best_partition
from metrics import *

G = nx.read_gml("data/polbooks.gml")
nodes = list(G.nodes())
true_map = {"l": 0, "n": 1, "c": 2}
y_true = [true_map[G.nodes[v]["value"]] for v in nodes]
true_comms = [{v for v in nodes if G.nodes[v]["value"] == k} for k in "lnc"]

hist = girvan_newman(G)
k_my, comms_my, Q_my = best_partition(hist)
y_my = labels_from_comms(G, comms_my)

best_nx, q_nx_best, ks_nx, qs_nx = None, -1, [], []
for comms in islice(nx.community.girvan_newman(G), 20):
    q = nx.community.modularity(G, comms)
    ks_nx.append(len(comms)); qs_nx.append(q)
    if q > q_nx_best: q_nx_best, best_nx = q, comms
y_nx = labels_from_comms(G, best_nx)

df = pd.DataFrame([
  ["code",        k_my,           Q_my,                 nmi(y_true,y_my), ari(y_true,y_my)],
  ["networkx",          len(best_nx),   q_nx_best,            nmi(y_true,y_nx), ari(y_true,y_nx)],
  ["ground truth",         3,              modularity(G,true_comms), 1.0, 1.0],
], columns=["Phương pháp","Số CĐ","Q","NMI","ARI"])
print(df.round(4).to_string(index=False))
