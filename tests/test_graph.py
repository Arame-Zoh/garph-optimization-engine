from graph.graph import Graph


def test_add_vertex():
    g = Graph()
    g.add_vertex("A")

    assert "A" in g.adjacency_list


def test_add_undirected_edge():
    g = Graph()
    g.add_edge("A", "B", 5)

    assert g.adjacency_list["A"]["B"] == 5
    assert g.adjacency_list["B"]["A"] == 5


def test_add_directed_edge():
    g = Graph(directed=True)
    g.add_edge("A", "B", 5)

    assert "B" in g.adjacency_list["A"]
    assert "A" not in g.adjacency_list["B"]


def test_remove_edge():
    g = Graph()
    g.add_edge("A", "B", 5)
    g.remove_edge("A", "B")

    assert "B" not in g.adjacency_list["A"]
    assert "A" not in g.adjacency_list["B"]


def test_remove_vertex():
    g = Graph()
    g.add_edge("A", "B", 5)
    g.remove_vertex("A")

    assert "A" not in g.adjacency_list
    assert "A" not in g.adjacency_list["B"]


def test_negative_edge_weight():
    g = Graph()
    g.add_edge("A", "B", -5)

    assert g.adjacency_list["A"]["B"] == -5
    assert g.adjacency_list["B"]["A"] == -5


def test_duplicate_edge_updates_weight():
    g = Graph()
    g.add_edge("A", "B", 5)
    g.add_edge("A", "B", 10)

    assert g.adjacency_list["A"]["B"] == 10
    assert g.adjacency_list["B"]["A"] == 10


def test_self_loop():
    g = Graph()
    g.add_edge("A", "A", 5)

    assert g.adjacency_list["A"]["A"] == 5


def test_remove_nonexistent_vertex():
    g = Graph()
    g.add_vertex("A")

    g.remove_vertex("B")

    assert "A" in g.adjacency_list


def test_nonexistent_vertex_neighbors():
    g = Graph()

    assert g.get_neighbors("Z") == {}
