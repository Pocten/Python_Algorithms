class Vertex:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.minDistance = float('inf')
        self.previousVertex = None
        self.delete = 0
        self.edges = []
        self.path = []


class Edge:
    def __init__(self, source, target, weight):
        self.source = source
        self.target = target
        self.weight = weight


class Dijkstra:
    def __init__(self):
        self.count = 0
        self.edgesToVertexes = []
        self.vertexes = []
        self.unvisitedVertexes = list()
        self.visitedVertexes = []
        self.start = False

    def getMinimum(self, visited):
        candidates = [item for item in self.vertexes if item.id not in visited]
        return min(candidates, key=lambda item: item.minDistance)

    def computePath(self, sourceId):
        self.resetDijkstra()  # nothing may stay from an earlier start
        self.start = sourceId
        self.getVertex(sourceId).minDistance = 0
        visited = set()

        while len(visited) != len(self.vertexes):
            start = self.getMinimum(visited)

            for edge in start.edges:
                end = self.getVertex(edge.target)
                way = start.minDistance + edge.weight
                if way < end.minDistance:
                    end.previousVertex = start
                    end.minDistance = way
            visited.add(start.id)

    def getShortestPathTo(self, targetId):
        tmp = self.getVertex(targetId)
        if tmp is None or tmp.minDistance == float('inf'):
            return []  # there is no way there
        way = [tmp]
        while tmp.previousVertex is not None:
            tmp = tmp.previousVertex
            way.insert(0, tmp)
        return way

    def getVertex(self, vertex_id):
        vertex = None
        for item in self.vertexes:
            if item.id == vertex_id:
                vertex = item
                break
        return vertex

    def createGraph(self, vertexes, edgesToVertexes):
        self.vertexes = vertexes
        self.edgesToVertexes = edgesToVertexes
        for vert1 in vertexes:
            vert1.edges = [edge for edge in edgesToVertexes if edge.source == vert1.id]

    def resetDijkstra(self):
        self.count = 0
        for currentVertex in self.vertexes:
            currentVertex.delete = 0
            currentVertex.minDistance = float('inf')
            currentVertex.previousVertex = None

    def getVertexes(self):
        return self.vertexes

