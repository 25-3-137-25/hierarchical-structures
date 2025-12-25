adj_list = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F']
}


def list_to_path(tree):
    paths = {}

    def go(node, path):
        paths[node] = path.copy()
        for i in tree.get(node, []):
            path.append(i)
            go(i, path)
            path.pop()

    go('A', ['A'])
    return paths


def path_to_list(paths):
    tree = {}
    for node, path in paths.items():
        tree[node] = []

    for node, path in paths.items():
        if len(path) > 1:
            parent = path[-2]
            tree[parent].append(node)

    original_nodes = set(adj_list.keys())
    return {k: v for k, v in tree.items() if k in original_nodes}


