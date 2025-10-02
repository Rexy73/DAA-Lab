MAX = 100
visited = [0] * MAX
queue = [0] * MAX

def BFS(v):
    visited[v] = 1
    queue[0] = v
    front = 0
    rear = 0
    while front <= rear:
        v = queue[front]
        print(f" {v}", end="")
        front += 1
        for i in range(1, n + 1):
            if cost[v][i] == 1 and visited[i] == 0:
                visited[i] = 1
                rear += 1
                queue[rear] = i

if __name__ == "__main__":
    print("Enter the number of vertices in the graph: ")
    n = int(input())
    cost = [[0] * (n + 1) for _ in range(n + 1)]
    print("Enter the cost matrix of the graph:")
    for i in range(1, n + 1):
        row_input = list(map(int, input().split()))
        for j in range(n):
            cost[i][j+1] = row_input[j]
    for i in range(1,n+1):
        visited[i] = 0
    print("Enter the starting vertex:")
    v = int(input())
    print("BFS traversal of the graph is: ", end="")
    BFS(v)
