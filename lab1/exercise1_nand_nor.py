def AND(a, b):
    return a & b

def OR(a, b):
    return a | b

def NOT(a):
    return 1 - a

def NAND(a, b):
    return NOT(AND(a, b))

def NOR(a, b):
    return NOT(OR(a, b))

inputs = [0, 1]
print("NAND Gate:")
for i in inputs:
    for j in inputs:
        print(f"NAND({i},{j}) = {NAND(i,j)}")

print("\nNOR Gate:")
for i in inputs:
    for j in inputs:
        print(f"NOR({i},{j}) = {NOR(i,j)}")
