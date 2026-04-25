# main.py

import json
import puzzle8
import heuristics
from search import a_star_search

def save_data(filename, metrics):
    # Salva o resultado final requisitado pelo documento PDF
    data = {
        "fronteira_lista_de_abertos": metrics["final_frontier"],
        "visitados": metrics["explored_set"]
    }
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
        
def print_results(name, metrics):
    print(f"=== {name} ===")
    if metrics["solution_found"]:
        print(f"a) Nodos visitados    : {metrics['visited_nodes']}")
        print(f"b) Tamanho do caminho : {metrics['path_length']}")
        print(f"c) Tempo (s)          : {metrics['execution_time']:.5f}")
        print(f"d) Tam. max fronteira : {metrics['max_frontier_size']}")
    else:
        print("Nenhuma solucao encontrada.")
    print("-" * 40)

def main():
    print("Trabalho Pratico 1 - 8-Puzzle A*\n")
    
    # 0 = espaco vazio
    initial_state = (1, 8, 2, 0, 4, 3, 7, 6, 5) 
    
    print("Tabuleiro inicial:")
    print(puzzle8.print_board(initial_state))

    approaches = [
        ("1. Custo Uniforme", heuristics.h1_uniform_cost, "output_1_uniform_cost.json"),
        ("2. A* Nao Admissivel", heuristics.h2_non_admissible, "output_2_non_admissible.json"),
        ("3. A* Simples (Misplaced)", heuristics.h3_misplaced_tiles, "output_3_misplaced.json"),
        ("4. A* Precisa (Manhattan)", heuristics.h4_manhattan_distance, "output_4_manhattan.json")
    ]
    
    for name, heuristic_func, filename in approaches:
        print(f"Executando: {name} ...")
        metrics = a_star_search(initial_state, heuristic_func)
        save_data(filename, metrics)
        print_results(name, metrics)

if __name__ == "__main__":
    main()
