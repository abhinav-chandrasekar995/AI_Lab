# Implementation of 8-Puzzle using A* Search
# Heuristic: Manhattan Distance

class Environment:
    def __init__(self):

        self.initialState = [1, 2, 3,
                             4, 0, 6,
                             7, 5, 8]

        self.goalState = [1, 2, 3,
                          4, 5, 6,
                          7, 8, 0]


class AStarAgent:
    def __init__(self, environment):

        self.environment = environment

        print("Initial State:")
        self.printState(environment.initialState)

        self.aStar()

    def aStar(self):

        initial = self.environment.initialState
        goal = self.environment.goalState

        openList = []

        g = 0
        h = self.calculateHeuristic(initial)
        f = g + h

        openList.append((f, g, initial, [initial]))

        visited = set()

        while openList:

            # Select state with minimum f value
            openList.sort(key=lambda x: x[0])

            f, g, state, path = openList.pop(0)

            stateTuple = tuple(state)

            if stateTuple in visited:
                continue

            visited.add(stateTuple)

            # Check goal state
            if state == goal:

                print("Goal State Reached!")
                print("Cost:", g)

                print("\nSolution Path:")

                for s in path:
                    self.printState(s)

                return

            # Find blank tile
            blankPosition = state.index(0)

            row = blankPosition // 3
            col = blankPosition % 3

            moves = [
                (-1, 0),  # Up
                (1, 0),   # Down
                (0, -1),  # Left
                (0, 1)    # Right
            ]

            # Generate successors
            for dr, dc in moves:

                newRow = row + dr
                newCol = col + dc

                if 0 <= newRow < 3 and 0 <= newCol < 3:

                    newPosition = newRow * 3 + newCol

                    newState = state.copy()

                    newState[blankPosition], newState[newPosition] = \
                        newState[newPosition], newState[blankPosition]

                    newStateTuple = tuple(newState)

                    if newStateTuple not in visited:

                        newG = g + 1
                        newH = self.calculateHeuristic(newState)
                        newF = newG + newH

                        newPath = path + [newState]

                        openList.append(
                            (newF, newG, newState, newPath)
                        )

        print("No solution found.")

    # Heuristic: Manhattan Distance
    def calculateHeuristic(self, state):

        distance = 0

        for i in range(9):

            if state[i] != 0:

                currentRow = i // 3
                currentCol = i % 3

                goalPosition = \
                    self.environment.goalState.index(state[i])

                goalRow = goalPosition // 3
                goalCol = goalPosition % 3

                distance += abs(currentRow - goalRow) + \
                            abs(currentCol - goalCol)

        return distance

    def printState(self, state):

        print(state[0], state[1], state[2])
        print(state[3], state[4], state[5])
        print(state[6], state[7], state[8])
        print()


theEnvironment = Environment()

print("===== A* using Manhattan Distance =====")

theAgent = AStarAgent(theEnvironment)
