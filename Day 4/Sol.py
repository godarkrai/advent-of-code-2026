def min_period(row):
    for k in range(1, len(row)+1):
        slots = {} # stores which character is placed in which slot
        for i, ch in enumerate(row):
            if ch == '?':
                continue
            slot = i % k
            if slot in slots and slots[slot] != ch:
                break
            slots[slot] = ch
        else:
            return k
    return k


ans = 0
ans_part1 = 0
with open("Input.txt") as f:
    input = ''
    for line in f:
        row = line.strip()
        part1 = min_period( row )
        ans_part1 += part1
        input += row
    ans = min_period( input )
print( ans_part1 )
print( ans )