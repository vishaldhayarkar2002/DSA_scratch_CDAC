d = {}
d = {"a": 1, "b": 2}

d["a"]              # 1
d["c"]              # KeyError
d.get("c")          # None
d.get("c", 0)       # 0

d["c"] = 3          # insert / update
del d["a"]          # remove
"a" in d            # O(1)
len(d)              # size

d.keys()            # view of keys
d.values()          # view of values
d.items()           # view of (key, value) pairs

for k, v in d.items():
    ...