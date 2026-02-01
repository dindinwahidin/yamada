a = 0
b = 1

print(a)
print(b)

for i in range(8):
    c = a + b
    print(c)
    a = b
    b = c

for i in range (1, 6):
    for j in range(i):
        print("*", end="")
    print()

    