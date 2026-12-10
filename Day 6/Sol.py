with open( 'Input.txt' ) as f:
    input = f.read().splitlines()

# Part 1: Find the mid point: BFS from edge points
# Step 1: Make the graph
from collections import defaultdict, deque
from math import isqrt

graph = defaultdict(list)
for line in input:
    a, rest = line.split('-')
    for r in rest.split(','):
        graph[a].append(r)
        graph[r].append(a)

queue = deque(v for v in graph if len(graph[v]) < 4 )
seen = set(queue)
while queue:
    vertex = queue.popleft()
    for n in graph[vertex]:
        if n not in seen:
            seen.add(n)
            queue.append(n)

print( "part1:", vertex) # 1365

def calculate_distances(graph, start_point):
    dist = {start_point: 0}
    queue = deque([start_point])
    while queue:
        light = queue.popleft()
        for n in graph[light]:
            if n not in dist:
                dist[n] = dist[light] + 1
                queue.append(n)
    return dist

# Part 2: Traverse from the corner points and make local co-ordinates of all other points
def make_local(graph):
    n = isqrt(len(graph))
    corners = [v for v in graph if len(graph[v]) == 2]

    # first corner point
    A = corners[0]
    distA = calculate_distances(graph, A)

    B = next(v for v in corners if distA[v] == n-1 ) # on the same side A to the right
    distB = calculate_distances(graph, B)

    local = {}
    for light in graph:
        dA = distA[light] # distance of light from A
        dB = distB[light] # distance of light from B
        '''
        suppose if a point is 30 distance from origin then 30 = x+y (x horizontal and y vertical)
        and the same point if 40 distance from the right corner then 40 = 40-x+y (40=n-1) our square is 41x41
        dA = x+y
        dB = n-1-x+y
        x = dA-y
        dB = n-1-(dA-y)+y
        dB = n-1-dA+y+y
        dB = n-1-dA+2y
        2y = dB+dA+1-n
        y = (dA+dB+1-n)//2
        dA = x+((dA+dB+1-n)//2)
        2dA = 2x+dA+dB+1-n
        2x = 2dA-dA-dB-1+n
        x = (dA-dB-1+n)//2
        '''
        x = (dA-dB+(n-1))//2
        y = (dA+dB-(n-1))//2
        local[light] = (x,y)
    return local

local = make_local(graph)
target = {
    '1': (47,30),
    '2': (29,59),
    '3': (56,35)
}
# Try swapping/flipping to board to match the actual target coordinates
orientations = [
    (False, 1, -1),
    (False, 1, 1),
    (False, -1, -1),
    (False, -1, 1),
    (True, 1, -1),
    (True, 1, 1),
    (True, -1, -1),
    (True, -1, 1)
]

def orient( swap, sign_x, sign_y,x,y ):
    if swap:
        x,y=y,x
    return x*sign_x, y*sign_y

target_point = (-1,-1)
for swap, sign_x, sign_y in orientations:
    point1 = orient(swap, sign_x, sign_y, local['1'][0], local['1'][1])
    # calculate how far is it from actual point then add the same difference into 2 and 3
    shift_x = target['1'][0]-point1[0]
    shift_y = target['1'][1]-point1[1]

    actual_point1 = (point1[0]+shift_x, point1[1]+shift_y)
    if actual_point1 != target['1']:
        continue

    # do the same for 2 and 3
    point2 = orient(swap, sign_x, sign_y, local['2'][0], local['2'][1])
    actual_point2 = (point2[0]+shift_x, point2[1]+shift_y)
    if actual_point2 != target['2']:
        continue

    point3 = orient(swap, sign_x, sign_y, local['3'][0], local['3'][1])
    actual_point3 = (point3[0]+shift_x, point3[1]+shift_y)
    if actual_point3 != target['3']:
        continue

    target = orient( swap, sign_x, sign_y, local['2026'][0], local['2026'][1])
    target_point = (target[0]+shift_x, target[1]+shift_y)
    break
print(target_point) # 35,51
