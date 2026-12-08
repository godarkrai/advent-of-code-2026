from collections import Counter


with open( 'Input.txt' ) as f:
    input = f.read()

# obbvb
PATH = 'roygbv'

def sol( input ):
    current_pos = 0
    ans = 0
    for ch in input:
        steps = (PATH.index(ch) - current_pos) % len(PATH)
        ans += steps or len(PATH)
        current_pos = PATH.index(ch)
    return ans

print( 'part1:', sol(input))

# Part 2:
# Count the characters first and then put them like this r-v-b-g-y-o
# so for a string like rybryb - rrbbyy
counter = Counter(input)
new_input = ''.join(ch * counter[ch] for ch in 'rvbgyo')
print( 'part2:', sol(new_input))
