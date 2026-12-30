from graph.graph import Graph

g = Graph()

g.add_edge("A", "B", 5)
g.add_edge("A", "C", 3)

print(g)
print("Neighbors of A:", g.get_neighbors("A"))