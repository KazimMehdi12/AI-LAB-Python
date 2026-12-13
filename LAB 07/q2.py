"""
Variables: X={D1,D2,D3,D4}

Domains: D={1,2,3}
Where:
1 = Morning , 2 = Afternoon , 3 = Evening

Constraints:
1. D1 and D2 cannot have the same time slot.
2. D3 must be scheduled before D4.
D3<D4
3. D2 cannot be scheduled in the morning.
"""

from itertools import product

slots = [1, 2, 3]

for d in product(slots, repeat=4):

    D1, D2, D3, D4 = d

    if D1 == D2:
        continue

    if D3 >= D4:
        continue

    if D2 == 1:
        continue

    print("D1:", D1)
    print("D2:", D2)
    print("D3:", D3)
    print("D4:", D4)
    break