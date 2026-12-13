# Function 1: Print triangle
def triangle(n):

    print("\nNUMBER TRIANGLE")

    for i in range(1, n + 1):

        for j in range(1, i + 1):
            print(j, end=" ")

        print()


# Function 2: Multiplication tables using *args
def multiplication_table(*numbers):

    for num in numbers:

        print("\nTable of", num)

        for i in range(1, 11):
            print(num, "x", i, "=", num * i)


# Function 3: Fibonacci series
def fibonacci(limit):

    series = []

    a = 0
    b = 1

    while a < limit:

        series.append(a)

        a, b = b, a + b

    return series


# Function 4: Collatz sequence
def collatz(n):

    steps = 0

    while n != 1:

        if n % 2 == 0:
            n = n // 2

        else:
            n = 3 * n + 1

        steps += 1

    return steps


# DRIVER SECTION

triangle(5)

multiplication_table(2, 5, 7)

print("\nFibonacci Series:")
print(fibonacci(100))

print("\nCollatz Steps:")
print(collatz(27))