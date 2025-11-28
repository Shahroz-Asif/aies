def XOR(a, b):
    return a ^ b

def AND(a, b):
    return a & b

def half_adder(a, b):
    sum_bit = XOR(a, b)
    carry_bit = AND(a, b)
    return sum_bit, carry_bit

inputs = [0, 1]
print("Half Adder:")
print("A\tB\tSum\tCarry")
for i in inputs:
    for j in inputs:
        s, c = half_adder(i, j)
        print(f"{i}\t{j}\t{s}\t{c}")
