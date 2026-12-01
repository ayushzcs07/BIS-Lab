import random

# Robot Path Planning using Genetic Algorithm

random.seed(21)

ROWS, COLS = 8, 8
START = (0, 0)
GOAL = (7, 7)

# Obstacles in the grid
OBSTACLES = {
    (2,1), (2,2), (2,3), (2,4),
    (4,3), (4,4), (4,5), (5,5)
}

# Moves: Right, Down, Left, Up
MOVES = [
    (0,1,'R'),
    (1,0,'D'),
    (0,-1,'L'),
    (-1,0,'U')
]

POP = 60
GEN = 120
LENGTH = 20

# Simulate robot movement
def simulate(chromosome):
    pos = START
    path = [pos]
    hits = 0

    for gene in chromosome:
        dr, dc, _ = MOVES[gene]
        nxt = (pos[0] + dr, pos[1] + dc)

        if (0 <= nxt[0] < ROWS and
            0 <= nxt[1] < COLS and
            nxt not in OBSTACLES):

            pos = nxt
        else:
            hits += 1

        path.append(pos)

        if pos == GOAL:
            break

    return pos, path, hits

# Fitness function
def fitness(chromosome):
    pos, path, hits = simulate(chromosome)

    distance = abs(pos[0] - GOAL[0]) + abs(pos[1] - GOAL[1])

    if pos == GOAL:
        reward = 1000
    else:
        reward = 0

    return reward - 10 * distance - 3 * hits - len(path) * 0.05

# Initialize population
population = [
    [random.randrange(4) for _ in range(LENGTH)]
    for _ in range(POP)
]

# Genetic Algorithm
for generation in range(GEN):

    population.sort(key=fitness, reverse=True)

    # Preserve best 5 chromosomes
    new_population = population[:5]

    # Selection
    def select_parent():
        candidates = random.sample(population, 4)
        return max(candidates, key=fitness)

    while len(new_population) < POP:

        parent1 = select_parent()
        parent2 = select_parent()

        # Recombination / crossover
        point = random.randrange(1, LENGTH)
        child = parent1[:point] + parent2[point:]

        # Mutation
        if random.random() < 0.25:
            index = random.randrange(LENGTH)
            child[index] = random.randrange(4)

        # Transposition (swap two genes)
        if random.random() < 0.15:
            i, j = random.sample(range(LENGTH), 2)
            child[i], child[j] = child[j], child[i]

        new_population.append(child)

    population = new_population

# Best chromosome
best = max(population, key=fitness)
pos, path, hits = simulate(best)

# Output
print("Robot Path Planning - Genetic Algorithm")
print("Best Fitness:", round(fitness(best), 2))
print("Goal Reached:", pos == GOAL)
print("Path:", path)
print("Moves:", len(path) - 1, "Collision Attempts:", hits)
