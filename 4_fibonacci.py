n = int(input("How many Fibonacci terms do you want? "))

if n <= 0:
    print("Please enter a positive integer.")
else:
    a, b = 0, 1
    sequence = []
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    print("Fibonacci sequence:", sequence)
