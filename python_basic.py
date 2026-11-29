
n = 42
s = str(n)
s = f"{n}"
s = "{}".format(n)
print(s)
print(type(s))

name = "Alice"
age = 20
print("Name: {name}, Age: {age}".format(name=name, age=age))

# --------------------------------------------------------------------------------------------------

# "is" and "is not" are the identity operators and both are used to 
# check if two values are located on the same part of the memory. 
a = 10
b = 20
c = a

print(a is not b)
print(a is c)

# "in" and "not in" are the membership operators that are used
# to test whether a value or variable is in a sequence.
# --------------------------------------------------------------------------------------------------
n1 = 5
n2 = 5

a = [1, 2, 3]
b = [1, 2, 3]
c = a

s1 = "hello world"
s2 = "hello world"

print(n1 is n2)     # integers
print(a is b)        # lists
print(a is c)        # reference
print(s1 is s2)      # strings

# n1 is n2: True because small integers are cached by Python.
# a is b: False because even though the lists look the same, they are stored at different memory locations.
# a is c: True because c directly refers to a.
# s1 is s2: True because Python reuses identical string objects.

# --------------------------------------------------------------------------------------------------

# Difference Between == and is
# The equality operator (==) is used to compare value of two variables,
# whereas identity operator (is) is used to compare memory location of two variables.

# Mutable objects (list, dict, set) always create new objects, so "is" operator between identical-looking containers always returns False.
# Immutable objects (str, tuple, small integers) may reuse memory, so "is" can sometimes return True depending on Python's implementation.
# --------------------------------------------------------------------------------------------------

print(a is b)   # identity check
print(a == b)   # value check

# --------------------------------------------------------------------------------------------------
a = [1, 2, 3]
b = ['x', 'y', 'z']
list(zip(a, b))            # [(1,'x'), (2,'y'), (3,'z')]

for x, y in zip(a, b):
    ...

# unzip (transpose)
pairs = [(1, 'a'), (2, 'b')]
nums, chars = zip(*pairs)   # (1,2), ('a','b')

# --------------------------------------------------------------------------------------------------
# Built-in with keys
max(nums)                              # largest value
max(nums, key=abs)                     # largest by abs
max(words, key=len)                    # longest word
min(points, key=lambda p: p[0]**2 + p[1]**2)

sum(nums)                              # total
sum(nums, start=0)                     # with initial
abs(-5)                                # 5
any(x > 10 for x in nums)              # True if any
all(x > 0 for x in nums)               # True if all
# --------------------------------------------------------------------------------------------------

words = ["bb", "a", "ccc"]
print(sorted(words, key=len))
print(sorted(words, key=lambda w: (-len(w), w)))
# key=len sorts by string length in ascending order.
# key=lambda w: (-len(w), w) sorts by descending length, then alphabetically for equal lengths
# output =
# ['a', 'bb', 'ccc']
# ['ccc', 'bb', 'a']

# --------------------------------------------------------------------------------------------------
# Commom dsa patterns
mp[x] = mp.get(x, 0) + 1

st = []

st.append(10)
st.append(20)

st[-1]       # Peek
st.pop()     # Pop
len(st) == 0 # Empty check

# --------------------------------------------------------------------------------------------------

dq = deque()

dq.append(10)      # Add rear
dq.appendleft(5)   # Add front

dq.pop()           # Remove rear
dq.popleft()       # Remove front

# --------------------------------------------------------------------------------------------------


import heapq

pq = []

heapq.heappush(pq, 30)
heapq.heappush(pq, 10)
heapq.heappush(pq, 20)

heapq.heappop(pq)  # 10
pq[0]              # 20

# --------------------------------------------------------------------------------------------------

# Efficient string building
# BAD — O(n²) because strings are immutable
res = ""
for c in s:
    res += c.upper()

# GOOD — O(n), join once
parts = []
for c in s:
    parts.append(c.upper())
res = "".join(parts)

# --------------------------------------------------------------------------------------------------
# ALIAS — same object
a = [1, 2, 3]
b = a
b[0] = 99
print(a)        # [99, 2, 3]

# SHALLOW COPY — new outer list, shared inner objects
a = [[1, 2], [3, 4]]
b = a.copy()        # or a[:] or list(a)
b[0][0] = 99
print(a)            # [[99, 2], [3, 4]]  ← inner list shared!

# DEEP COPY — fully independent
import copy
b = copy.deepcopy(a)
b[0][0] = 99
print(a)            # [[1, 2], [3, 4]]  ← unchanged

# --------------------------------------------------------------------------------------------------

# Why: removing shifts indices; the iterator skips elements.
# Fix:

nums = [x for x in nums if x % 2 != 0]
# or iterate over a copy
for x in nums[:]:
    ...