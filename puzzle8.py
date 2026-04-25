# puzzle8.py

# Estado objetivo do jogo
GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def is_goal(state):
    return state == GOAL_STATE

def get_successors(state):
    # Gera os proximos estados possiveis
    empty_idx = state.index(0)
    row_empty = empty_idx // 3
    col_empty = empty_idx % 3

    successors = []
    
    # (linha, coluna, direcao)
    moves = [
        (-1, 0, 'Cima'),
        (1, 0, 'Baixo'),
        (0, -1, 'Esquerda'),
        (0, 1, 'Direita')
    ]
    
    for r_delta, c_delta, action_name in moves:
        new_row = row_empty + r_delta
        new_col = col_empty + c_delta
        
        # Valida limites do tabuleiro 3x3
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_idx = new_row * 3 + new_col
            
            # Troca o zero e a peca
            new_state_list = list(state)
            new_state_list[empty_idx], new_state_list[new_idx] = new_state_list[new_idx], new_state_list[empty_idx]
            
            successors.append((action_name, tuple(new_state_list), 1))
            
    return successors

def print_board(state):
    string = ""
    for i in range(0, 9, 3):
        row = state[i:i+3]
        string += " ".join(str(x) if x != 0 else '_' for x in row) + "\n"
    return string
