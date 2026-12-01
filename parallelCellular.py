import random

# Parallel Cellular Algorithm for Stock Analysis

random.seed(10)

# Sample returns of 3 stocks over 6 days
returns = [
    [0.012, -0.004, 0.009, 0.015, -0.006, 0.010],
    [0.006, 0.011, -0.008, 0.007, 0.013, -0.003],
    [-0.005, 0.014, 0.004, -0.010, 0.008, 0.016]
]

names = ["Stock A", "Stock B", "Stock C"]

# Normalize weights
def normalize(w):
    w = [max(0.01, x) for x in w]
    total = sum(w)
    return [x / total for x in w]

# Fitness function: return - risk
def fitness(w):
    daily = [
        sum(w[j] * returns[j][d] for j in range(3))
        for d in range(6)
    ]

    avg = sum(daily) / 6
    risk = (sum((x - avg) ** 2 for x in daily) / 6) ** 0.5

    return avg - 0.5 * risk

# Initialize population in cells
rows, cols = 4, 4

cells = [
    [normalize([random.random() for _ in range(3)])
     for _ in range(cols)]
    for _ in range(rows)
]

# Parallel Cellular Algorithm
for iteration in range(20):

    new_cells = [row[:] for row in cells]

    for r in range(rows):
        for c in range(cols):

            # Select parents from neighbouring cells
            neighbors = [
                cells[r][c],
                cells[(r-1) % rows][c],
                cells[(r+1) % rows][c],
                cells[r][(c-1) % cols],
                cells[r][(c+1) % cols]
            ]

            parent1 = max(neighbors, key=fitness)
            parent2 = random.choice(neighbors)

            # Crossover
            alpha = random.random()
            child = [
                alpha * parent1[k] + (1-alpha) * parent2[k]
                + random.uniform(-0.08, 0.08)
                for k in range(3)
            ]

            # Mutation and normalization
            child = normalize(child)

            # Replace old individual if better
            if fitness(child) > fitness(cells[r][c]):
                new_cells[r][c] = child

    cells = new_cells

# Find best portfolio
best = max(
    (cells[r][c] for r in range(rows) for c in range(cols)),
    key=fitness
)

# Calculate financial metrics
daily = [
    sum(best[j] * returns[j][d] for j in range(3))
    for d in range(6)
]

avg = sum(daily) / 6
risk = (sum((x - avg) ** 2 for x in daily) / 6) ** 0.5

# Output
print("Stock Market Analysis - Parallel Cellular Algorithm")
print("Best Portfolio Weights:")

for name, weight in zip(names, best):
    print(f" {name}: {weight:.3f}")

print(f"Average Daily Return: {avg*100:.3f}%")
print(f"Risk (Std Dev): {risk*100:.3f}%")
print(f"Fitness: {fitness(best):.5f}")
