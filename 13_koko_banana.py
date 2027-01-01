import math
def min_eating_speed(piles,h):
    for k in range(1,max(piles)+1):
        hour=0
        for pile in piles:
            hour+=math.ceil(pile/k)
        if hour<=h:
            return k
piles=[4,6]
h=3
print(min_eating_speed(piles,h))
"""Complexity
- Time: O(n × m), where n is the number of piles and m is the maximum pile size.
- Space: O(1)."""