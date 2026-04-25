# search.py

import heapq
import time
import puzzle8

class Node:
    def __init__(self, state, parent=None, action=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.g = g
        self.h = h
        self.f = g + h
        
    def __lt__(self, other):
        return self.f < other.f

def a_star_search(initial_state, heuristic_fn):
    start_time = time.time()
    
    start_node = Node(initial_state, g=0, h=heuristic_fn(initial_state))
    
    frontier = []
    heapq.heappush(frontier, start_node)
    
    # Mapeia estados rapidamente
    frontier_dict = {initial_state: start_node}
    explored = set()
    
    max_frontier_size = 1
    visited_nodes_count = 0
    solution_node = None

    while frontier:
        if len(frontier_dict) > max_frontier_size:
            max_frontier_size = len(frontier_dict)
            
        current_node = heapq.heappop(frontier)
        
        # Ignora se ja foi expandido melhor
        if current_node.state in explored:
            continue
            
        if current_node.state in frontier_dict:
            del frontier_dict[current_node.state]
            
        visited_nodes_count += 1
        
        if puzzle8.is_goal(current_node.state):
            solution_node = current_node
            break
            
        explored.add(current_node.state)
        
        for action, child_state, step_cost in puzzle8.get_successors(current_node.state):
            child_g = current_node.g + step_cost
            
            if child_state in explored:
                continue
                
            child_node = Node(child_state, current_node, action, child_g, heuristic_fn(child_state))
            
            # Atualiza se encontrou um caminho melhor
            if child_state in frontier_dict:
                existing_node = frontier_dict[child_state]
                if child_g < existing_node.g:
                    frontier_dict[child_state] = child_node
                    heapq.heappush(frontier, child_node)
            else:
                frontier_dict[child_state] = child_node
                heapq.heappush(frontier, child_node)
                
    execution_time = time.time() - start_time
    final_frontier = list(frontier_dict.keys())
    
    if solution_node:
        path = []
        node = solution_node
        while node.parent is not None:
            path.append((node.action, node.state))
            node = node.parent
        path.reverse()
        
        return {
            "solution_found": True,
            "visited_nodes": visited_nodes_count,
            "path_length": len(path),
            "execution_time": execution_time,
            "max_frontier_size": max_frontier_size,
            "path": path,
            "final_frontier": final_frontier,
            "explored_set": list(explored)
        }
    else:
        return {
            "solution_found": False,
            "visited_nodes": visited_nodes_count,
            "execution_time": execution_time,
            "max_frontier_size": max_frontier_size,
            "final_frontier": final_frontier,
            "explored_set": list(explored)
        }
