# class MyHashMap:

#     def __init__(self):
#         self.entries: list[list[int]] = []

#     def put(self, key: int, value: int) -> None:
#         for pair in self.entries:
#             if pair[0] == key:
#                 pair[1] = value
#                 return
#         self.entries.append([key, value])

#     def get(self, key: int) -> int:
#         for k, v in self.entries:
#             if k == key:
#                 return v
#         return -1

#     def remove(self, key: int) -> None:
#         for i, pair in enumerate(self.entries):
#             if pair[0] == key:
#                 self.entries.pop(i)
#                 return



class MyHashSet:

    def __init__(self):
        self.size = 1009
        self.buckets = [[] for _ in range(self.size)]

    def _hash(self, key: int) -> int:
        return key % self.size

    def add(self, key: int) -> None:
        idx = self._hash(key)
        if key not in self.buckets[idx]:
            self.buckets[idx].append(key)

    def remove(self, key: int) -> None:
        idx = self._hash(key)
        if key in self.buckets[idx]:
            self.buckets[idx].remove(key)

    def contains(self, key: int) -> bool:
        idx = self._hash(key)
        return key in self.buckets[idx]