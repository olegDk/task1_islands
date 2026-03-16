import sys
from collections import deque


def count_islands(matrix, m, n):
    visited = [[False] * n for _ in range(m)]
    count = 0

    for i in range(m):
        for j in range(n):
            if matrix[i][j] == 1 and not visited[i][j]:
                count += 1
                queue = deque([(i, j)])
                visited[i][j] = True
                while queue:
                    r, c = queue.popleft()
                    for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc] and matrix[nr][nc] == 1:
                            visited[nr][nc] = True
                            queue.append((nr, nc))
    return count


def main():
    data = sys.stdin.read().split()
    idx = 0
    m, n = int(data[idx]), int(data[idx + 1])
    idx += 2

    matrix = []
    for i in range(m):
        row = [int(data[idx + j]) for j in range(n)]
        matrix.append(row)
        idx += n

    print(count_islands(matrix, m, n))


if __name__ == "__main__":
    main()
