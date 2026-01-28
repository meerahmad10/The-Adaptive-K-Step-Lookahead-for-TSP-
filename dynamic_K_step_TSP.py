

import itertools

def calculate_path_cost(current, path, dist_matrix):
    # Calculates the total distance of a specific sequence of cities.
    cost = 0
    prev = current
    for node in path:
        cost += dist_matrix[prev][node]
        prev = node
    return cost

def get_best_move(current_city, unvisited, k, dist_matrix):
    # Lookahead Logic: Evaluates all permutations of the next K cities.
    # Returns the first city of the best-performing future sequence.
    
    # Adjust K if there are fewer cities left than the lookahead depth
    lookahead_depth = min(k, len(unvisited))
    
    # Generate all possible paths for the next K steps
    possible_sequences = list(itertools.permutations(unvisited, lookahead_depth))
    
    # Find the sequence with the lowest total cost
    best_sequence = min(
        possible_sequences,
        key=lambda seq: calculate_path_cost(current_city, seq, dist_matrix)
    )
    
    # We only take the FIRST step of that best future path
    return best_sequence[0]

def adaptive_k_step_tsp(dist_matrix, k=3):
    """Main function to solve TSP using Adaptive K-Step Lookahead."""
    num_cities = len(dist_matrix)
    current_city = 0
    path = [current_city]
    unvisited = list(range(1, num_cities))
    total_tour_cost = 0

    while unvisited:
        # Use the lookahead function to decide the next city
        next_city = get_best_move(current_city, unvisited, k, dist_matrix)
        # Move to that city
        total_tour_cost += dist_matrix[current_city][next_city]
        path.append(next_city)
        unvisited.remove(next_city)
        current_city = next_city

    # Complete the circuit: Return to the start city
    total_tour_cost += dist_matrix[current_city][path[0]]
    path.append(path[0])
    
    return path, total_tour_cost

example_matrix = [
    [0,  2,  10, 15],
    [2,  0,  50, 50],
    [10, 50, 0,   5],
    [15, 50, 5,   0]
]
k =1
best_path, total_dist = adaptive_k_step_tsp(example_matrix, k)

print(f"Optimal Path (k = {k}): {best_path}")
print(f"Total Distance: {total_dist}")