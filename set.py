s = set()
s = {1, 2, 3}

s.add(4)
s.remove(4)         # KeyError if missing
s.discard(4)        # silent if missing
2 in s              # O(1)
len(s)

a | b               # union
a & b               # intersection
a - b               # difference
a ^ b               # symmetric difference 
# a ^ b  - either A or B, but NOT in both.s
