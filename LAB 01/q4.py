def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def digit_sum(n):
    n = abs(n)
    total = 0

    while n > 0:
        digit = n % 10
        total += digit
        n = n // 10

    return total


def classify(n, threshold=100):
    if n < threshold:
        return "small"
    else:
        return "large"


def summarise(*numbers):
    smallest = numbers[0]
    largest = numbers[0]
    total = 0
    count = 0

    for n in numbers:
        if n < smallest:
            smallest = n

        if n > largest:
            largest = n

        total += n
        count += 1

    average = total / count

    return {
        "smallest": smallest,
        "largest": largest,
        "average": average
    }


def describe(**details):
    for key, value in details.items():
        print(key, ":", value)

    return None


# Prime numbers
print("Prime Numbers:")

for n in range(1, 21):
    if is_prime(n):
        print(n, end=" ")

print()

# Digit sum
print("\nDigit Sum:", digit_sum(12345))

# Classify function calls
print("\nClassify Results:")

print(classify(50, 100))
print(classify(150))
print(classify(80, threshold=50))

# Summarise
print("\nNumber Summary:")
print(summarise(10, 20, 30, 40, 50))

# Describe
print("\nStudent Details:")
describe(name="Nadeem", age=28)