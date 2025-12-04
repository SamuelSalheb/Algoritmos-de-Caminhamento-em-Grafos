
from collections import defaultdict, deque
import heapq
import networkx as nx
import matplotlib.pyplot as plt


class Graph:

    def __init__(self, directed=False):
        self.adj = defaultdict(list)
        self.directed = directed

    def add_edge(self, u, v, w=1):
        self.adj[u].append((v, w))
        if not self.directed:
            self.adj[v].append((u, w))

    def nodes(self):
        return list(self.adj.keys())

    def edges(self):
        res = []
        for u, nbrs in self.adj.items():
            for v, w in nbrs:
                res.append((u, v, w))
        return res



def bfs(graph, start):
    visited = set()
    q = deque([start])
    parent = {start: None}
    order = []

    visited.add(start)
    while q:
        u = q.popleft()
        order.append(u)
        for v, _ in graph.adj.get(u, []):
            if v not in visited:
                visited.add(v)
                parent[v] = u
                q.append(v)
    return order, parent



def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    parent = {start: None}
    order = []

    while stack:
        u = stack.pop()
        if u in visited:
            continue
        visited.add(u)
        order.append(u)

        for v, _ in reversed(graph.adj.get(u, [])):
            if v not in visited:
                parent[v] = u
                stack.append(v)
    return order, parent



def dfs_recursive(graph, start):
    visited = set()
    parent = {start: None}
    order = []

    def dfs(u):
        visited.add(u)
        order.append(u)
        for v, _ in graph.adj.get(u, []):
            if v not in visited:
                parent[v] = u
                dfs(v)

    dfs(start)
    return order, parent



def dijkstra(graph, source):
    dist = {node: float('inf') for node in graph.adj}
    parent = {node: None for node in graph.adj}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph.adj[u]:
            nd = d + w
            if nd < dist.get(v, float('inf')):
                dist[v] = nd
                parent[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, parent



def bellman_ford(graph, source):
    nodes = list(graph.adj.keys())
    dist = {node: float('inf') for node in nodes}
    parent = {node: None for node in nodes}
    dist[source] = 0

    V = len(nodes)

    for _ in range(V - 1):
        changed = False
        for u in nodes:
            for v, w in graph.adj[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u
                    changed = True
        if not changed:
            break

    has_negative_cycle = False
    for u in nodes:
        for v, w in graph.adj[u]:
            if dist[u] + w < dist[v]:
                has_negative_cycle = True

    return dist, parent, has_negative_cycle



def reconstruct_path(parent, target):
    if target not in parent:
        return None
    path = []
    cur = target
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return list(reversed(path))



G = Graph(directed=False)

brasil_grafo = {
    'AC': [('RO', 450.17), ('AM', 1148.06)],
    'AL': [('BA', 476.53), ('SE', 202), ('PE', 201.63)],
    'AP': [('PA', 329.18)],
    'AM': [('RR', 664.67), ('MT', 1452.55), ('PA', 1291.84), ('RO', 760.03), ('AC', 1148.06)],
    'BA': [('SE', 274.96), ('AL', 476.53), ('PE', 675.23), ('PI', 995.42), ('TO', 1112.17), ('MG', 966.20), ('GO', 1228.93), ('ES', 839.29)],
    'CE': [('PI', 497.24), ('PE', 626.89), ('PB', 552.04), ('RN', 433.02)],
    'DF': [('GO', 176.47), ('MG', 620.77)],
    'ES': [('MG', 380.62), ('RJ', 409.95), ('BA', 839.29)],
    'GO': [('DF', 176.47), ('MT', 738.22), ('MG', 668.25), ('BA', 1228.93), ('TO', 723.13), ('MS', 702.78)],
    'MA': [('PI', 329.96), ('TO', 966.31), ('PA', 481.39)],
    'MG': [('GO', 668.25), ('BA', 966.20), ('SP', 492.23), ('RJ', 340.64), ('ES', 380.62), ('DF', 620.77), ('MS', 1115.29)],
    'MS': [('MT', 563.43), ('GO', 702.78), ('SP', 891.48), ('MG', 1115.29), ('PR', 777.89)],
    'MT': [('GO', 738.22), ('MS', 563.43), ('RO', 1138.81), ('AM', 1452.55), ('PA', 1778.65), ('TO', 1029.84)],
    'PA': [('AP', 329.18), ('AM', 1291.84), ('TO', 977.88), ('MA', 481.39), ('MT', 1778.65), ('RR', 1434.53)],
    'PB': [('PE', 104.33), ('CE', 552.04), ('RN', 152.56)],
    'PE': [('PB', 104.33), ('AL', 201.63), ('BA', 675.23), ('CE', 626.89), ('PI', 934.20)],
    'PI': [('CE', 497.24), ('BA', 995.42), ('MA', 329.96), ('TO', 836.06), ('PE', 934.20)],
    'PR': [('SC', 250.66), ('SP', 338), ('MS', 777.89)],
    'RJ': [('MG', 340.64), ('SP', 360.38), ('ES', 409.95)],
    'RN': [('CE', 433.02), ('PB', 152.56)],
    'RO': [('AC', 450.17), ('MT', 1138.81), ('AM', 760.03)],
    'RR': [('AM', 664.67), ('PA', 1434.53)],
    'RS': [('SC', 375.02)],
    'SC': [('PR', 250.66), ('RS', 375.02)],
    'SE': [('AL', 202), ('BA', 274.96)],
    'SP': [('MG', 492.23), ('RJ', 360.38), ('PR', 338), ('MS', 891.48)],
    'TO': [('BA', 1112.17), ('MA', 966.31), ('PA', 977.88), ('PI', 836.06), ('GO', 723.13), ('MT', 1029.84)]
}

for u in brasil_grafo:
    for v, w in brasil_grafo[u]:
        G.add_edge(u, v, w)



start_node = 'SP'
print("BFS a partir do estado", start_node)
order_bfs, parent_bfs = bfs(G, start_node)
print("Ordem BFS:", order_bfs)
print("Caminho SP -> AM:", reconstruct_path(parent_bfs, 'AM'))

print("\nDFS iterativa a partir do estado", start_node)
order_dfs, parent_dfs = dfs_iterative(G, start_node)
print("Ordem DFS:", order_dfs)

print("\nDijkstra (distâncias em linha reta) de", start_node)
dist_dij, parent_dij = dijkstra(G, start_node)
for node in sorted(dist_dij.keys()):
    print(f"{node}: {dist_dij[node]}")
print("Caminho mínimo SP -> AM:", reconstruct_path(parent_dij, 'AM'))

print("\nBellman-Ford de", start_node)
dist_bf, parent_bf, neg_cycle = bellman_ford(G, start_node)
print("Tem ciclo negativo?", neg_cycle)
for node in sorted(dist_bf.keys()):
    print(f"{node}: {dist_bf[node]}")
