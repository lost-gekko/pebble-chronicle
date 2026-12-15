import heapq
walls = {(2, 0), (2, 1), (2, 2), (2, 3)}
start, goal = (0, 0), (4, 3)
pq = [(0, 0, start, [start])]
seen = set()
path = []
while pq:
    _, g, p, tr = heapq.heappop(pq)
    if p == goal:
        path = tr; break
    if p in seen: continue
    seen.add(p)
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        np = (p[0]+dx, p[1]+dy)
        if 0 <= np[0] <= 5 and 0 <= np[1] <= 5 and np not in walls:
            h = abs(goal[0]-np[0]) + abs(goal[1]-np[1])
            heapq.heappush(pq, (g+1+h, g+1, np, tr+[np]))
print(f'A* found shortest detour ({len(path)-1} steps):', path)
