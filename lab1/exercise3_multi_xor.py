def multi_xor(*args):
    result = 0
    for arg in args:
        result ^= arg
    return result

test_cases = [
    [0, 0, 0],
    [0, 0, 1],
    [0, 1, 0],
    [0, 1, 1],
    [1, 0, 0],
    [1, 0, 1],
    [1, 1, 0],
    [1, 1, 1]
]

print("Multi-Input XOR (Odd Parity):")
for inputs in test_cases:
    result = multi_xor(*inputs)
    print(f"XOR{tuple(inputs)} = {result}")
