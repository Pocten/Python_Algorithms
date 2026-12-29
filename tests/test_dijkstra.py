import random

from load import load

module = load("Dijkstra", "dijkstra")


def solver(count, edges):
    result = module.Dijkstra()
    result.createGraph([module.Vertex(i, f"v{i}") for i in range(count)], [module.Edge(*e) for e in edges])
    return result


def distances(graph):
    return [v.minDistance for v in graph.getVertexes()]


def test_small_graph():
    g = solver(4, [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 5)])
    g.computePath(0)
    assert distances(g) == [0, 3, 1, 8]
    assert [v.id for v in g.getShortestPathTo(3)] == [0, 2, 1, 3]
    assert g.getVertexes()[1].previousVertex is g.getVertexes()[2]
    assert g.getVertexes()[0].previousVertex is None


def test_unreachable_vertex():
    g = solver(3, [(1, 2, 1)])
    g.computePath(0)
    assert distances(g) == [0, float("inf"), float("inf")]
    assert g.getShortestPathTo(2) == []
    assert g.getVertexes()[2].previousVertex is None


def test_second_start_and_reset():
    g = solver(3, [(0, 1, 1), (1, 2, 1), (2, 0, 1)])
    g.computePath(0)
    g.computePath(1)
    assert distances(g) == [2, 0, 1]
    g.resetDijkstra()
    assert distances(g) == [float("inf")] * 3


def test_against_bellman_ford():
    for _ in range(200):
        count = random.randint(1, 12)
        edges = [(random.randrange(count), random.randrange(count), random.randint(0, 20)) for _ in range(random.randint(0, 30))]
        g = solver(count, edges)
        g.computePath(0)
        expected = [0] + [float("inf")] * (count - 1)
        for _ in range(count):
            for a, b, w in edges:
                expected[b] = min(expected[b], expected[a] + w)
        assert distances(g) == expected
        for target in range(count):
            path = [v.id for v in g.getShortestPathTo(target)]
            if expected[target] == float("inf"):
                assert path == []
            else:
                assert path[0] == 0 and path[-1] == target
