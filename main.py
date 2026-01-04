import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# --- ЗАВДАННЯ 1: Створення та візуалізація графа ---

G = nx.Graph()

stations = [
    "Хрещатик", "Майдан Незалежності", "Театральна", "Золоті Ворота",
    "Палац Спорту", "Площа Українських Героїв", "Кловська", "Університет", "Арсенальна"
]
G.add_nodes_from(stations)

edges_with_weights = [
    ("Хрещатик", "Майдан Незалежності", 2),
    ("Хрещатик", "Театральна", 2),
    ("Хрещатик", "Арсенальна", 3),
    ("Майдан Незалежності", "Поштова Площа", 3),
    ("Театральна", "Золоті Ворота", 1),
    ("Театральна", "Університет", 2),
    ("Золоті Ворота", "Палац Спорту", 3),
    ("Палац Спорту", "Площа Українських Героїв", 1),
    ("Палац Спорту", "Кловська", 2),
    ("Площа Українських Героїв", "Майдан Незалежності", 3),
    ("Кловська", "Арсенальна", 4)
]

G.add_weighted_edges_from(edges_with_weights)


plt.figure(figsize=(10, 8))
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="lightblue", font_size=10, font_weight="bold")
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Транспортна мережа центру Києва")
plt.show()

print(f"Кількість вершин (станцій): {G.number_of_nodes()}")
print(f"Кількість ребер (зв'язків): {G.number_of_edges()}")
print("-" * 40)

# --- ЗАВДАННЯ 2: Реалізація алгоритмів DFS і BFS ---

# Реалізація пошуку в глибину (DFS) за допомогою стеку
def dfs_path(graph, start, goal):
    stack = [(start, [start])]
    visited = set()
    while stack:
        (vertex, path) = stack.pop()
        if vertex not in visited:
            if vertex == goal:
                return path
            visited.add(vertex)
            for neighbor in graph[vertex]:
                stack.append((neighbor, path + [neighbor]))
    return None

# Реалізація пошуку в ширину (BFS) за допомогою черги
def bfs_path(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set()
    while queue:
        (vertex, path) = queue.popleft()
        if vertex not in visited:
            if vertex == goal:
                return path
            visited.add(vertex)
            for neighbor in graph[vertex]:
                queue.append((neighbor, path + [neighbor]))
    return None

start_node = "Університет"
end_node = "Кловська"

print(f"\nШукаємо шлях від '{start_node}' до '{end_node}':")

dfs_result = dfs_path(G, start_node, end_node)
print(f"Шлях DFS (власна реалізація): {dfs_result}")

bfs_result = bfs_path(G, start_node, end_node)
print(f"Шлях BFS (власна реалізація): {bfs_result}")

print("-" * 40)

# --- ЗАВДАННЯ 3: Алгоритм Дейкстри ---
shortest_path = nx.dijkstra_path(G, source=start_node, target=end_node, weight='weight')
shortest_path_length = nx.dijkstra_path_length(G, source=start_node, target=end_node, weight='weight')

print(f"\nНайкоротший шлях за Дейкстрою: {shortest_path}")
print(f"Довжина шляху (вага): {shortest_path_length}")