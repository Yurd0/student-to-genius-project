# Блок 4. Задания 28–35. База знаний, сортировки, графы, инвентарь

TOPICS = ["Алгоритмы", "Структуры данных", "Python", "SQL", "Линейная алгебра",
          "Математический анализ", "Статистика", "Дискретная математика",
          "Компьютерные сети", "Операционные системы", "Базы данных",
          "Web-разработка", "Git", "Английский", "Дизайн", "UX",
          "Машинное обучение", "Анализ данных", "Тестирование", "Алгоритмика"]
knowledge = {topic: random.randint(0, 100) for topic in TOPICS}
print("База знаний:")
for topic, level in knowledge.items():
    print(f"  {topic}: {level}")

def find_gaps(base, threshold=50):
    return sorted(topic for topic, level in base.items() if level < threshold)

print("\nПробелы (<50):", find_gaps(knowledge))

def bubble_sort(base):
    items = list(base.items())
    n = len(items)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if items[j][1] > items[j + 1][1]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items

print("\nТри самых слабых навыка (пузырьковая сортировка):", bubble_sort(knowledge)[:3])

def binary_search(sorted_topics, target):
    lo, hi = 0, len(sorted_topics) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_topics[mid] == target:
            return mid
        if sorted_topics[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

alphabet = sorted(knowledge)
print("Двоичный поиск темы «Git», индекс:", binary_search(alphabet, "Git"))

REQUIRES = {
    "Основы Python": [], "Линейная алгебра": [],
    "Дискретная математика": [], "Английский": [],
    "Алгоритмы": ["Основы Python", "Дискретная математика"],
    "Статистика": ["Линейная алгебра", "Дискретная математика"],
    "Анализ данных": ["Основы Python", "Статистика"],
    "Машинное обучение": ["Анализ данных", "Линейная алгебра"],
    "Стать Гением": ["Машинное обучение", "Алгоритмы", "Английский"],
}

def build_graph(requires):
    graph = {node: [] for node in requires}
    for topic, deps in requires.items():
        for dep in deps:
            graph[dep].append(topic)
    return graph

graph = build_graph(REQUIRES)

LAYERS = {"Основы Python": 0, "Линейная алгебра": 0, "Дискретная математика": 0,
          "Английский": 0, "Алгоритмы": 1, "Статистика": 1,
          "Анализ данных": 2, "Машинное обучение": 3, "Стать Гением": 4}

def draw_graph(graph):
    pos, used = {}, {}
    for node, layer in LAYERS.items():
        idx = used.get(layer, 0)
        used[layer] = idx + 1
        pos[node] = (layer, -idx)
    fig, ax = plt.subplots(figsize=(11, 5))
    for node, (x, y) in pos.items():
        ax.text(x, y, node, ha="center", va="center",
                bbox=dict(boxstyle="round", facecolor="white", edgecolor="black"))
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            (x1, y1), (x2, y2) = pos[node], pos[neighbor]
            ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                        arrowprops=dict(arrowstyle="->", color="0.4"))
    ax.set_xlim(-0.7, 4.7)
    ax.set_ylim(-2.5, 0.7)
    ax.axis("off")
    ax.set_title("Граф зависимостей навыков")
    plt.show()

draw_graph(graph)

def dijkstra(graph, start):
    dist = {node: float("inf") for node in graph}
    prev = {node: None for node in graph}
    dist[start] = 0
    unvisited = set(graph)
    while unvisited:
        node = min(unvisited, key=lambda n: dist[n])
        if dist[node] == float("inf"):
            break
        unvisited.remove(node)
        for neighbor in graph[node]:
            if dist[node] + 1 < dist[neighbor]:
                dist[neighbor] = dist[node] + 1
                prev[neighbor] = node
    return dist, prev

def restore_path(prev, start, goal):
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path if path and path[0] == start else []

dist, prev = dijkstra(graph, "Основы Python")
print("Шагов до цель «Стать Гением»:", dist["Стать Гением"])
print("Кратчайший путь:", " -> ".join(restore_path(prev, "Основы Python", "Стать Гением")))

class Tool:
    def __init__(self, name, cells, bonus=None):
        self.name, self.cells, self.bonus = name, cells, bonus or {}
    def __repr__(self):
        return f"<{self.name}: {self.cells} яч.>"

class Inventory:
    def __init__(self, capacity=12):
        self.capacity, self.items = capacity, []

    def used(self):
        return sum(t.cells for t in self.items)

    def add(self, tool):
        if self.used() + tool.cells > self.capacity:
            print("В инвентаре нет места")
            return False
        self.items.append(tool)
        return True

    def remove(self, name):
        for tool in self.items:
            if tool.name == name:
                self.items.remove(tool)
                return True
        return False

    def use(self, name, student):
        for tool in self.items:
            if tool.name == name:
                for key, value in tool.bonus.items():
                    student[key] = student.get(key, 0) + value
                print(f"Использовано: {name} (+{tool.bonus})")
                return True
        print("Такого предмета нет")
        return False

bag = Inventory()
bag.add(Tool("Ноутбук", 4, {"интеллект": 1}))
bag.add(Tool("Книга", 2, {"интеллект": 2}))
bag.add(Tool("Доступ в интернет", 3, {"креативность": 1}))
print("\nИнвентарь:", bag.items, "| занято", bag.used(), "из", bag.capacity)
bag.use("Книга", student)
bag.remove("Книга")
print("После использования:", bag.items)

def draw_inventory(inventory, cols=4, rows=3):
    fig, ax = plt.subplots(figsize=(5, 4))
    for col in range(cols):
        for row in range(rows):
            ax.add_patch(plt.Rectangle((col, row), 1, 1, fill=False, edgecolor="black"))
    cell = 0
    for tool in inventory.items:
        for _ in range(tool.cells):
            r, c = divmod(cell, cols)
            ax.add_patch(plt.Rectangle((c, rows - r - 1), 1, 1, facecolor="0.7", edgecolor="black"))
            cell += 1
    ax.set_xlim(0, cols)
    ax.set_ylim(0, rows)
    ax.axis("off")
    ax.set_title("Сетка инвентаря")
    plt.show()

draw_inventory(bag)
