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