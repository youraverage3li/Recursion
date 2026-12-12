def collatz(n):
    if n == 1:
        return 0

    if n % 2 == 0:
        return collatz(n // 2) + 1
    else:
        return collatz(n * 3 + 1) + 1

print(collatz(42))
print(collatz(5))
print(collatz(15))
print(collatz(50))
print(collatz(1))
