"""
Variables:Each student represents a variable:
X={Ali,Sara,Ahmed,Zoya,Bilal,Hina}

Domains: D={1,2,3,4,5,6}

Constraints:
1. Every student must have a different seat.
AllDifferent(Ali,Sara,Ahmed,Zoya,Bilal,Hina)
2. Sara must sit next to Zoya.
|Sara-Zoya|=1
3. Ali cannot sit next to Ahmed.
|Ali-Ahmed| not equal to 1
4. Bilal must sit in an even-numbered seat.
Bilal belongs to {2,4,6}
5. Hina cannot sit in seat 1.
Hina not equal to 1
"""


from itertools import permutations

students = ["Ali", "Sara", "Ahmed", "Zoya", "Bilal", "Hina"]
seats = [1, 2, 3, 4, 5, 6]

for p in permutations(seats):

    s = dict(zip(students, p))

    if abs(s["Sara"] - s["Zoya"]) != 1:
        continue

    if abs(s["Ali"] - s["Ahmed"]) == 1:
        continue

    if s["Bilal"] not in [2, 4, 6]:
        continue

    if s["Hina"] == 1:
        continue

    print(s)
    break