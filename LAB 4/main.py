import itertools

# all items: letter -> (size in cells, survival points)
ITEMS = {
    "r": (3, 25),   # rifle
    "p": (2, 15),   # pistol
    "a": (2, 15),   # ammo
    "m": (2, 20),   # medkit
    "i": (1, 5),    # inhaler
    "k": (1, 15),   # knife
    "x": (3, 20),   # axe
    "t": (1, 25),   # talisman
    "f": (1, 15),   # flask
    "d": (1, 10),   # antidote
    "s": (2, 20),   # supplies (food)
    "c": (2, 20),   # crossbow
}

item = ITEMS.get["a"]  # (2, 15)

START_POINTS = 15   # for my variant 7
ROWS = 2            #  and for inventory 2x4
COLS = 4
CAPACITY = ROWS * COLS   # 8 cells


def calc_score(chosen):
    """Final score: start + points taken - points left behind."""
    total = sum(points for size, points in ITEMS.values())
    taken = sum(ITEMS[letter][1] for letter in chosen)
    left = total - taken
    return START_POINTS + taken - left


def solve_knapsack(capacity):
    """Dynamic programming: return the list of chosen item letters."""
    letters = list(ITEMS.keys())
    n = len(letters)

    # table[i][w] = best points using the first i items with bag size w
    #  each row is a NEW list (not [[0] * (capacity + 1)] * (n + 1))
    table = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        size, points = ITEMS[letters[i - 1]]
        for w in range(capacity + 1):
            if size <= w:
                # best of: skip the item OR take it
                without_item = table[i - 1][w]
                with_item = points + table[i - 1][w - size]
                table[i][w] = max(without_item, with_item)
            else:
                # item doesn't fit -> same as without it
                table[i][w] = table[i - 1][w]

    
    # backtracking (обратный ход): find which items were taken
    chosen = []
    w = capacity
    for i in range(n, 0, -1):
        if table[i][w] != table[i - 1][w]:
            letter = letters[i - 1]
            chosen.append(letter)
            w = w - ITEMS[letter][0]   # free the cells of this item
    chosen.reverse()
    return chosen


def print_inventory(chosen, rows, cols):
    """Print the backpack as a grid: one cell = one item letter."""
    # each item takes as many cells as its size: "r" -> r, r, r
    cells = []
    for letter in chosen:
        size = ITEMS[letter][0]
        for _ in range(size):
            cells.append(letter)

    # empty cells (if any) are shown as "-"
    while len(cells) < rows * cols:
        cells.append("-")

    for row in range(rows):
        line = cells[row * cols:(row + 1) * cols]
        print(",".join("[" + cell + "]" for cell in line))


def run(rows, cols):
    """Solve for one inventory size and print the result."""
    chosen = solve_knapsack(rows * cols)
    score = calc_score(chosen)
    print("Инвентарь " + str(rows) + "x" + str(cols) + ":")
    print_inventory(chosen, rows, cols)
    print("Итоговые очки выживания:", score)
    if score > 0:
        print("Очки положительные - Том выживает.")
    else:
        print("Решения нет: очки не положительные.")
    print()


def all_positive_combinations(capacity):
    """Bonus: brute force - every combination with a positive score."""
    letters = list(ITEMS.keys())
    result = []
    # try every group size: 1 item, 2 items, ... all items
    for count in range(1, len(letters) + 1):
        for combo in itertools.combinations(letters, count):
            size = sum(ITEMS[letter][0] for letter in combo)
            if size <= capacity and calc_score(combo) > 0:
                result.append(combo)
    return result


# main task: 2x4 = 8 cells
run(ROWS, COLS)

# bonus 1: 7 cells
print("Допзадание 1: инвентарь на 7 ячеек")
run(1, 7)

# bonus 2: all combinations with a positive score (8 cells)
print("Допзадание 2: все комбинации с положительными очками")
combos = all_positive_combinations(CAPACITY)
for combo in combos:
    print(" ".join(combo), "->", calc_score(combo))
print("Всего комбинаций:", len(combos))
