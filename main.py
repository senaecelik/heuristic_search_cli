import heapq
import sys
import time
from collections import deque


# --- Grid okuma ve yardımcı fonksiyonlar ---


def read_grid(file_path):
    """Grid dosyasını okuyup iki boyutlu liste olarak döndürür."""
    with open(file_path, "r") as file:
        lines = file.readlines()

    grid = []
    for line in lines:
        grid.append(list(line.strip()))

    return grid


def print_grid(grid):
    """Grid'i olduğu gibi terminale yazdırır."""
    for row in grid:
        print("".join(row))


def print_grid_with_path(grid, path):
    """Bulunan yolu * karakteri ile grid üzerinde gösterir."""
    path_set = set(path)

    for row_index in range(len(grid)):
        row_output = ""

        for col_index in range(len(grid[row_index])):
            position = (row_index, col_index)
            cell = grid[row_index][col_index]

            # S ve G hücrelerini değiştirmeden bırak, aradaki yolu * ile göster
            if position in path_set and cell != "S" and cell != "G":
                row_output += "*"
            else:
                row_output += cell

        print(row_output)


def find_position(grid, symbol):
    """Grid içinde S veya G gibi bir sembolün konumunu bulur."""
    for row_index in range(len(grid)):
        for col_index in range(len(grid[row_index])):
            if grid[row_index][col_index] == symbol:
                return (row_index, col_index)

    return None


def is_inside_grid(grid, position):
    """Konumun grid sınırları içinde olup olmadığını kontrol eder."""
    row, col = position
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def is_walkable(grid, position):
    """Hücrenin yürünebilir olup olmadığını kontrol eder (# engeldir)."""
    row, col = position
    return grid[row][col] != "#"


def get_neighbors(grid, position):
    """Bir konumun dört yöndeki komşularını döndürür."""
    row, col = position

    possible_neighbors = [
        (row - 1, col),  # yukarı
        (row + 1, col),  # aşağı
        (row, col - 1),  # sol
        (row, col + 1),  # sağ
    ]

    valid_neighbors = []
    for neighbor in possible_neighbors:
        if is_inside_grid(grid, neighbor) and is_walkable(grid, neighbor):
            valid_neighbors.append(neighbor)

    return valid_neighbors


def reconstruct_path(came_from, start, goal):
    """came_from sözlüğünden başlangıçtan hedefe giden yolu oluşturur."""
    path = []
    current = goal

    while current != start:
        path.append(current)
        current = came_from[current]

    path.append(start)
    path.reverse()
    return path


# --- A* için g(n), h(n), f(n) fonksiyonları ---


def calculate_gn(current_cost):
    """
    g(n): Başlangıçtan mevcut düğüme kadar olan gerçek yol maliyeti.
    Her adım 1 maliyet olduğu için bir sonraki düğümün g değeri +1 artar.
    """
    return current_cost + 1


def calculate_hn(current_position, goal_position):
    """
    h(n): Mevcut düğümden hedefe olan tahmini maliyet (Manhattan mesafesi).
    Manhattan = |satır farkı| + |sütun farkı|
    """
    row_diff = abs(current_position[0] - goal_position[0])
    col_diff = abs(current_position[1] - goal_position[1])
    return row_diff + col_diff


def calculate_fn(gn, hn):
    """
    f(n): Toplam tahmini maliyet.
    f(n) = g(n) + h(n)
    """
    return gn + hn


# --- Arama algoritmaları ---


def bfs(grid, start, goal):
    """Genişlik öncelikli arama (BFS) ile en kısa yolu bulur."""
    start_time = time.perf_counter()

    queue = deque([start])
    visited = {start}
    came_from = {}
    expanded_nodes = 0

    while queue:
        current = queue.popleft()
        expanded_nodes += 1

        if current == goal:
            elapsed_time_ms = (time.perf_counter() - start_time) * 1000
            path = reconstruct_path(came_from, start, goal)
            return {
                "algorithm": "BFS",
                "path": path,
                "path_cost": len(path) - 1,
                "expanded_nodes": expanded_nodes,
                "elapsed_time_ms": elapsed_time_ms,
                "success": True,
            }

        for neighbor in get_neighbors(grid, current):
            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)

    elapsed_time_ms = (time.perf_counter() - start_time) * 1000
    return {
        "algorithm": "BFS",
        "path": [],
        "path_cost": -1,
        "expanded_nodes": expanded_nodes,
        "elapsed_time_ms": elapsed_time_ms,
        "success": False,
    }


def astar(grid, start, goal):
    """
    A* algoritması ile yol bulur.
    f(n) = g(n) + h(n) formülüne göre en umut verici düğümü seçer.
    """
    start_time = time.perf_counter()

    # Öncelik kuyruğu: (f_skoru, g_skoru, konum)
    open_list = []

    start_gn = 0
    start_hn = calculate_hn(start, goal)
    start_fn = calculate_fn(start_gn, start_hn)
    heapq.heappush(open_list, (start_fn, start_gn, start))

    came_from = {}
    g_score = {start: 0}  # Her düğümün g(n) değerini saklar
    expanded_nodes = 0
    closed_set = set()  # İşlenmiş düğümler

    while open_list:
        current_fn, current_gn, current = heapq.heappop(open_list)

        if current in closed_set:
            continue

        expanded_nodes += 1
        closed_set.add(current)

        if current == goal:
            elapsed_time_ms = (time.perf_counter() - start_time) * 1000
            path = reconstruct_path(came_from, start, goal)
            return {
                "algorithm": "A*",
                "path": path,
                "path_cost": len(path) - 1,
                "expanded_nodes": expanded_nodes,
                "elapsed_time_ms": elapsed_time_ms,
                "success": True,
            }

        for neighbor in get_neighbors(grid, current):
            if neighbor in closed_set:
                continue

            # g(n): başlangıçtan komşu düğüme kadar olan gerçek maliyet
            new_gn = calculate_gn(current_gn)

            # Daha iyi bir yol bulunmadıysa bu komşuyu atla
            if neighbor in g_score and new_gn >= g_score[neighbor]:
                continue

            g_score[neighbor] = new_gn
            came_from[neighbor] = current

            # h(n): komşu düğümden hedefe tahmini maliyet (Manhattan)
            new_hn = calculate_hn(neighbor, goal)

            # f(n) = g(n) + h(n)
            new_fn = calculate_fn(new_gn, new_hn)
            heapq.heappush(open_list, (new_fn, new_gn, neighbor))

    elapsed_time_ms = (time.perf_counter() - start_time) * 1000
    return {
        "algorithm": "A*",
        "path": [],
        "path_cost": -1,
        "expanded_nodes": expanded_nodes,
        "elapsed_time_ms": elapsed_time_ms,
        "success": False,
    }


# --- Sonuç yazdırma ve karşılaştırma ---


def print_result(grid, result):
    """Tek bir algoritma sonucunu terminale yazdırır."""
    print("Orijinal grid:")
    print_grid(grid)
    print()

    print("Algoritma:", result["algorithm"])
    print("Başarılı mı?:", result["success"])
    print("Yol maliyeti:", result["path_cost"])
    print("Genişletilen düğüm sayısı:", result["expanded_nodes"])
    print("Çalışma süresi:", round(result["elapsed_time_ms"], 4), "ms")
    print("Bulunan yol:", result["path"])

    print()
    print("Grid üzerinde bulunan yol:")
    if result["success"]:
        print_grid_with_path(grid, result["path"])
    else:
        print("Yol bulunamadı.")


def print_compare_table(results):
    """BFS ve A* sonuçlarını tablo halinde yazdırır."""
    headers = ["Algoritma", "Başarı", "Maliyet", "Genişletilen", "Süre (ms)"]
    rows = []

    for result in results:
        rows.append([
            result["algorithm"],
            "Evet" if result["success"] else "Hayır",
            str(result["path_cost"]),
            str(result["expanded_nodes"]),
            str(round(result["elapsed_time_ms"], 4)),
        ])

    # Sütun genişliklerini hesapla
    col_widths = []
    for col_index in range(len(headers)):
        max_width = len(headers[col_index])
        for row in rows:
            max_width = max(max_width, len(row[col_index]))
        col_widths.append(max_width)

    def format_row(columns):
        return " | ".join(col.ljust(col_widths[i]) for i, col in enumerate(columns))

    separator = "-+-".join("-" * width for width in col_widths)

    print(format_row(headers))
    print(separator)
    for row in rows:
        print(format_row(row))


def print_usage():
    """Kullanım bilgisini yazdırır."""
    print("Kullanım:")
    print("  python3 main.py bfs <grid_dosyası>")
    print("  python3 main.py astar <grid_dosyası>")
    print("  python3 main.py compare <grid_dosyası>")


def main():
    """Komut satırı argümanlarını okuyup uygun algoritmayı çalıştırır."""
    if len(sys.argv) != 3:
        print_usage()
        sys.exit(1)

    command = sys.argv[1].lower()
    grid_path = sys.argv[2]

    grid = read_grid(grid_path)
    start = find_position(grid, "S")
    goal = find_position(grid, "G")

    if start is None or goal is None:
        print("Hata: Grid dosyasında S (başlangıç) ve G (hedef) bulunmalıdır.")
        sys.exit(1)

    if command == "bfs":
        result = bfs(grid, start, goal)
        print_result(grid, result)

    elif command == "astar":
        result = astar(grid, start, goal)
        print_result(grid, result)

    elif command == "compare":
        results = [bfs(grid, start, goal), astar(grid, start, goal)]
        print(f"Karşılaştırma sonuçları: {grid_path}")
        print()
        print_compare_table(results)

    else:
        print(f"Hata: Bilinmeyen komut '{command}'.")
        print_usage()
        sys.exit(1)


if __name__ == "__main__":
    main()
