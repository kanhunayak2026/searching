import math
def koko_eating_speed(piles,h):
    low=1
    high=max(piles)
    result=high
    while low<=high:
        mid=(low+high)//2
        hours=0
        for pile in piles:
            hours+=math.ceil(pile/mid)
        if hours<=h:
            result=mid
            high=mid-1
        else:
            low=mid+1
    return result
piles=[4,6]
h=3
print(koko_eating_speed(piles,h))