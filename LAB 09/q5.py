"""
Three States: Browsing (B) , Adding to Cart (C) , Purchasing (P)

Transition Matrix
Current State	Browsing	Cart	Purchasing
Browsing	     0.5	     0.4	0.1
Cart	         0.2	     0.3	0.5
Purchasing	     0.4	     0.3	0.3

Matrix:
0.5  0.4  0.1 
0.2  0.3  0.5 
0.4  0.3  0.3 

"""


import random

states = ["Browsing", "Cart", "Purchasing"]

transition = [
    [0.5, 0.4, 0.1],
    [0.2, 0.3, 0.5],
    [0.4, 0.3, 0.3]
]

current = 0
purchases = 0

print("Initial State: Browsing")

for i in range(1, 11):

    current = random.choices(
        [0, 1, 2],
        weights=transition[current]
    )[0]

    print("Interaction", i, ":", states[current])

    if current == 2:
        purchases += 1

print("\nTotal Purchases:", purchases)

if purchases >= 2:
    print("At least 2 purchases made.")
else:
    print("Less than 2 purchases made.")

dp = {(0, 0): 1.0}

for step in range(10):

    new_dp = {}

    for (state, count), probability in dp.items():

        for next_state in range(3):

            new_count = count

            if next_state == 2:
                new_count += 1

            key = (next_state, new_count)

            new_dp[key] = (
                new_dp.get(key, 0) +
                probability * transition[state][next_state]
            )

    dp = new_dp

answer = sum(
    probability
    for (state, count), probability in dp.items()
    if count >= 2
)

print("\nProbability of at least 2 purchases:")
print(round(answer, 6))

print("Percentage:", round(answer * 100, 2), "%")


# P(At least 2 purchases) = 0.8096