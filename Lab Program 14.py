# Program 14: Write a program to implement Floyd's algorithm and find the lengths of
#             the shortest paths from every pair of vertices in a weighted graph.

INF = 999

# Print the solution matrix
def printSolution(V, D):
    print("The following matrix shows the shortest distances between every pair of vertices")
    for i in range(V):
        for j in range(V):
            if D[i][j] == INF:
                print("%7s" % "INF", end="")
            else:
                print("%3d" % D[i][j], end=" ")
        print()

# Implementing Floyd Warshall Algorithm
def floyd(V, C):
    D = [[0] * V for _ in range(V)]

    for i in range(V):
        for j in range(V):
            D[i][j] = C[i][j]

    for k in range(V):
        for i in range(V):
            for j in range(V):
                if D[i][j] > (D[i][k] + D[k][j]):
                    D[i][j] = D[i][k] + D[k][j]

    printSolution(V, D)

# Main Code
V = int(input("Enter the number of vertices: "))

# Allocate memory for the cost matrix
C = [[0] * V for _ in range(V)]

print("Enter the cost matrix row by row (space-separated):")
print("[Enter 999 for Infinity]")
print("[Enter 0 for cost (i,i)]")

for i in range(V):
    C[i] = list(map(int, input().split()))

floyd(V, C)
