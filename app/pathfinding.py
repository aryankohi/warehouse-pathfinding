import heapq

def dijkstra(grid, start, end):
    rows, cols = len(grid), len(grid[0])
    directions = [(0,1),(1,0),(0,-1),(-1,0)]
    
    pq = [(0, start)]
    distances = {start: 0}
    previous = {}

    while pq:
        cost, current = heapq.heappop(pq)

        if current == end:
            break

        for dx, dy in directions:
            nx, ny = current[0] + dx, current[1] + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                new_cost = cost + 1
                neighbor = (nx, ny)
                if neighbor not in distances or new_cost < distances[neighbor]:
                    distances[neighbor] = new_cost
                    previous[neighbor] = current
                    heapq.heappush(pq, (new_cost, neighbor))

    # Reconstruct path
    path = []
    cur = end
    while cur != start:
        path.append(cur)
        cur = previous.get(cur)
        if cur is None:
            return [], float("inf")
    path.append(start)
    path.reverse()

    return path, distances.get(end, float("inf"))
