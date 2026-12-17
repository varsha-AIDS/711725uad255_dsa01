from collections import deque

def num_islands(grid):
    count = 0
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == "1":
                count += 1

                queue = deque()
                queue.append((r, c))

                # Sink the starting cell
                grid[r][c] = "0"

                while queue:
                    row, col = queue.popleft()

                    directions = [
                        (1, 0),
                        (-1, 0),
                        (0, 1),
                        (0, -1)
                    ]

                    for dr, dc in directions:
                        nr = row + dr
                        nc = col + dc

                        if (0 <= nr < rows and
                            0 <= nc < cols and
                            grid[nr][nc] == "1"):

                            grid[nr][nc] = "0"
                            queue.append((nr, nc))

    return count


grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]

print(num_islands(grid))