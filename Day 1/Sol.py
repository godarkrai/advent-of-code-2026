with open( 'Input.txt' ) as f:
    input = list(map( int, f.read().splitlines() ))

from collections import defaultdict
import heapq

counter = defaultdict(int)
heap = []
LIMIT = 3
for num in input:
    counter[num] += 1

for num, count in counter.items():
    # -counter[num] for part 2
    heapq.heappush( heap, (counter[num], num))
    if len(heap) > LIMIT:
        heapq.heappop( heap )

ans = 1
for count, num in heap:
    ans *= num
print( ans )

