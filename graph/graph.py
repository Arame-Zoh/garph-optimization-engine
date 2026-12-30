
class Graph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adjacency_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = {}

    def add_edge(self, source, destination, weight=1):
        self.add_vertex(source)
        self.add_vertex(destination)

        self.adjacency_list[source][destination] = weight

        if not self.directed:
            self.adjacency_list[destination][source] = weight

    def get_neighbors(self, vertex):
        return self.adjacency_list.get(vertex, {})

    def remove_edge(self, source, destination):
        if source in self.adjacency_list:
            self.adjacency_list[source].pop(destination, None)

        if not self.directed and destination in self.adjacency_list:
            self.adjacency_list[destination].pop(source, None)

    def remove_vertex(self, vertex):
        if vertex not in self.adjacency_list:
            return

        del self.adjacency_list[vertex]

        for neighbors in self.adjacency_list.values():
            neighbors.pop(vertex, None)

    def __str__(self):
        return str(self.adjacency_list)
