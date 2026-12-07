import util

Key = tuple[int, int]
EdgeList = set[tuple[int, int]]
NeighborList = dict[int, set[int]]


def key(a: int, b: int) -> Key:
    return (a, b) if a <= b else (b, a)


def parse_edges(src: str) -> EdgeList:
    res: EdgeList = set()
    lines = src.strip().splitlines()
    for line in lines:
        a_str, rest = line.split("-")
        a = int(a_str)
        for b in rest.split(","):
            res.add(key(a, int(b)))

    return res


def edges_to_neighbors(edges: EdgeList) -> NeighborList:
    res: NeighborList = {}
    for a, b in edges:
        neighbors_a: set[int] | None = res.get(a, None)
        if neighbors_a is None:
            neighbors_a = set()
            res[a] = neighbors_a
        neighbors_a.add(b)

        neighbors_b: set[int] | None = res.get(b, None)
        if neighbors_b is None:
            neighbors_b = set()
            res[b] = neighbors_b
        neighbors_b.add(a)

    return res


def trim_perimeter(neighbors: NeighborList):
    to_remove: set[int] = set()
    for k, n in neighbors.items():
        if len(n) < 4:
            to_remove.add(k)

    for k in to_remove:
        del neighbors[k]

    for k in neighbors:
        neighbors[k] = neighbors[k] - to_remove


def find_center(edges: EdgeList) -> int:
    neighbors = edges_to_neighbors(edges)

    while len(neighbors) > 1:
        trim_perimeter(neighbors)

    return next(iter(neighbors))


input_ = util.input_str()
# input_ = """
# 7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3
# """
edges = parse_edges(input_)
res = find_center(edges)
print(res)
