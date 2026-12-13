"""
A Markov Model predicts the next state based on the current state.
Three weather states: Sunny (S) , Cloudy (C) , Rainy (R)

Transition Matrix: 
Current State	Sunny	Cloudy	Rainy
Sunny   	    0.7 	0.2 	0.1
Cloudy	        0.3 	0.4 	0.3
Rainy	        0.2 	0.3 	0.5

Matrix representation:
0.7  0.2  0.1
0.3  0.4  0.3 
0.2  0.3  0.5 

"""


import random

states = ["Sunny", "Cloudy", "Rainy"]

transition = [
    [0.7, 0.2, 0.1],
    [0.3, 0.4, 0.3],
    [0.2, 0.3, 0.5]
]

current = 0
rainy_count = 0

print("Day 1: Sunny")

for day in range(2, 11):

    current = random.choices(
        [0, 1, 2],
        weights=transition[current]
    )[0]

    weather = states[current]
    print("Day", day, ":", weather)

    if weather == "Rainy":
        rainy_count += 1

print("\nRainy Days:", rainy_count)

if rainy_count >= 3:
    print("At least 3 rainy days occurred.")
else:
    print("Less than 3 rainy days occurred.")

dp = {(0, 0): 1.0}

for day in range(2, 11):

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
    if count >= 3
)

print("\nExact Probability of at least 3 rainy days:")
print(round(answer, 6))
print("Percentage:", round(answer * 100, 2), "%")


# P(At least 3 rainy days) = 0.353