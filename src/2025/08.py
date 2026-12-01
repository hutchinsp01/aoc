import itertools
import networkx

from ..utils.runner import run


def part_a(input_str, connections=1000):
    lines = input_str.splitlines()
    num = 1
    
    coords = []
    for line in lines:
        x,y,z = line.split(',')
        coords.append((int(x), int(y), int(z)))

    conns = []
    for (x1,y1,z1), (x2,y2,z2) in itertools.combinations(coords, 2):
        dist = ((x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2)**0.5
        conns.append((dist, (x1,y1,z1), (x2,y2,z2)))

    conns.sort()
    conns = conns[:connections]

    graph = networkx.Graph()
    graph.add_edges_from([(p1, p2) for _, p1, p2 in conns])
    components = list(networkx.connected_components(graph))

    components.sort(key=lambda x: -len(x))
    for x in components[:3]:
        num *= len(x)

    return num


def part_b(input_str):
    lines = input_str.splitlines()
    coords = []
    for line in lines:
        x,y,z = line.split(',')
        coords.append((int(x), int(y), int(z)))

    conns = []
    for (x1,y1,z1), (x2,y2,z2) in itertools.combinations(coords, 2):
        dist = ((x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2)**0.5
        conns.append((dist, (x1,y1,z1), (x2,y2,z2)))

    conns.sort()
    graph = networkx.Graph()
    graph.add_nodes_from(coords)
    while True:
        _, p1, p2 = conns.pop(0)
        graph.add_edge(p1, p2)
        if networkx.is_connected(graph):
            return p1[0] * p2[0]


run(2025, 8, part_a, part_b, test_part_a=lambda s: part_a(s, connections=10))
