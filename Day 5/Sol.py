with open( 'Input.txt' ) as f:
    input = f.read().replace("[", "").replace("]", "").split()

def oct( cur_number ):
    return int(format(cur_number, 'o'))

def bksp( cur_number ):
    return cur_number // 10

def mul( cur_number, multiply_by ):
    return cur_number * multiply_by

def replace( cur_number, source, target ):
    return int(str(cur_number).replace(source, target))

def divide( cur_number, divisor ):
    return cur_number // divisor

def append( cur_number, new_number ):
    return int(str(cur_number) + new_number)

def backtrack( instructions ):
    sequences = []
    chosen = []

    def visit():
        sequences.append( chosen.copy() )
        if len(chosen) == 3:
            return
        for inst in instructions:
            chosen.append(inst)
            visit()
            chosen.pop()
    visit()
    return sequences

def apply_instruction( cur_number, inst ):
    if inst == 'oct':
        cur_number = oct( cur_number )
    elif inst == 'bksp':
        cur_number = bksp( cur_number )
    elif inst.isdigit():
        cur_number = append( cur_number, inst )
    elif inst.startswith('*'):
        cur_number = mul( cur_number, int(inst[1:]) )
    elif inst.startswith('/'):
        cur_number = divide( cur_number, int(inst[1:]) )
    elif '->' in inst:
        source, target = inst.split('->', 1)
        cur_number = replace( cur_number, source, target )
    else:
        raise ValueError(f'Unknown instruction: {inst}')
    return cur_number

possible_numbers = set()
for sequence in backtrack( input ):
    cur_number = 0
    for inst in sequence:
        cur_number = apply_instruction( cur_number, inst )
    possible_numbers.add( cur_number )
print(sum(possible_numbers))


possible_numbers = {0}
pending = [0]

while pending:
    cur_number = pending.pop()
    for inst in input:
        next_number = apply_instruction(cur_number, inst)
        if next_number > 9999 or next_number in possible_numbers:
            continue
        possible_numbers.add(next_number)
        pending.append(next_number)

print(sum(possible_numbers))