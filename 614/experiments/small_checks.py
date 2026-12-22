"""Erdos #614.  Brute-force checks of auxiliary claims used in NOTA_614.md.
(a) every graph on 5 vertices with min degree >= 2 contains C5, K_{2,3} or the bowtie (two triangles sharing a vertex)
(b) every bipartite graph on 7 vertices with min degree >= 2 contains C4
(c) every bipartite graph on 5 vertices with min degree >= 2 contains C4 (so C4-free bipartite graphs are F_5-free
    except for odd members, which bipartite graphs lack)"""
import itertools, networkx as nx
from networkx.algorithms import isomorphism as iso

def graphs(n):
    P = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(P)):
        G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(P[i] for i in range(len(P)) if mask >> i & 1)
        yield G

def contains(G, H):
    return iso.GraphMatcher(G, H).subgraph_is_monomorphic()

C4, C5 = nx.cycle_graph(4), nx.cycle_graph(5)
K23 = nx.complete_bipartite_graph(2, 3)
bow = nx.Graph([(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)])
bad = [G for G in graphs(5) if min(dict(G.degree).values()) >= 2 and not any(contains(G, H) for H in (C5, K23, bow))]
print("(a) 5-vertex min-deg-2 graphs avoiding C5,K23,bowtie:", len(bad))
for n in (5, 7):
    bad = [G for G in graphs(n) if min(dict(G.degree).values()) >= 2 and nx.is_bipartite(G) and not contains(G, C4)]
    print(f"({'c' if n == 5 else 'b'}) bipartite {n}-vertex min-deg-2 graphs without C4:", len(bad))
