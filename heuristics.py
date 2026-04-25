# heuristics.py

def h1_uniform_cost(state):
    # 1. Custo Uniforme (sem heuristica)
    return 0

def h2_non_admissible(state):
    # 2. Heuristica Nao Admissivel
    # Multiplica Manhattan para forcar uma busca rapida mas subotima
    return h4_manhattan_distance(state) * 3

def h3_misplaced_tiles(state):
    # 3. Admissivel Simples (Pecas fora do lugar)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    misplaced = 0
    for i in range(9):
        # Ignora a contagem da casa vazia (0)
        if state[i] != 0 and state[i] != goal[i]:
            misplaced += 1
    return misplaced

def h4_manhattan_distance(state):
    # 4. Admissivel Precisa (Distancia de Manhattan)
    distance = 0
    for i in range(9):
        val = state[i]
        if val != 0:
            curr_row, curr_col = i // 3, i % 3
            goal_idx = val - 1
            goal_row, goal_col = goal_idx // 3, goal_idx % 3
            
            distance += abs(curr_row - goal_row) + abs(curr_col - goal_col)
    return distance
