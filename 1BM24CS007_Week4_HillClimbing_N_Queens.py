# Implementation of Hill Climbing Search for N-Queens

import random


# Calculate the number of attacking queen pairs
def get_conflicts(state):

    conflicts = 0
    n = len(state)

    for i in range(n):
        for j in range(i + 1, n):

            # Check row and diagonal conflicts
            if state[i] == state[j] or \
               abs(state[i] - state[j]) == j - i:

                conflicts += 1

    return conflicts


# Hill Climbing Search
def hill_climbing(current_state):

    n = len(current_state)

    current_conflicts = get_conflicts(current_state)

    while current_conflicts > 0:

        print("\nCurrent State:", current_state)
        print("Current Cost:", current_conflicts)

        best_neighbor = current_state.copy()
        best_conflicts = current_conflicts

        # Generate all possible neighbors
        for col in range(n):
            for row in range(n):

                if current_state[col] == row:
                    continue

                neighbor = current_state.copy()
                neighbor[col] = row

                neighbor_conflicts = get_conflicts(neighbor)

                print("Neighbor:", neighbor,
                      "Cost:", neighbor_conflicts)

                # Select neighbor with minimum cost
                if neighbor_conflicts < best_conflicts:

                    best_conflicts = neighbor_conflicts
                    best_neighbor = neighbor

        # Check for local minimum
        if best_conflicts >= current_conflicts:

            print("Local minimum reached!")
            return None

        # Move to the best neighbor
        current_state = best_neighbor
        current_conflicts = best_conflicts

        print("Selected State:", current_state)
        print("Selected Cost:", current_conflicts)

    return current_state


# Display the chessboard
def print_board(state):

    n = len(state)

    for row in range(n):
        for col in range(n):

            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# Main Program
N = 4

initial_state = [0, 0, 0, 0]

print("Initial State:", initial_state)
print("Initial Cost:", get_conflicts(initial_state))

solution = hill_climbing(initial_state)

# Random restart if stuck
while solution is None:

    print("\nRandom Restart")

    initial_state = [random.randint(0, N - 1)
                     for i in range(N)]

    solution = hill_climbing(initial_state)

print("\nGoal State Reached!")
print("Final State:", solution)
print("Final Cost:", get_conflicts(solution))

print("\nFinal Chessboard:")
print_board(solution)
