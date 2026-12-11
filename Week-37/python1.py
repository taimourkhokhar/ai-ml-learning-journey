# # Input: arr = [1,2,2,1,1,3]
# # Output: true

# from collections import Counter


# def has_unique_occurrences(arr):
#     dic = dict(Counter(arr))
#     unique = []

#     for key, val in dic.items():
#         if val in unique:
#             return False
#         unique.append(val)

#     return True


# arr = [1, 2, 2, 1, 1, 3]
# print(dict(Counter(arr)))          # {1: 3, 2: 2, 3: 1}
# # print(has_unique_occurrences(arr))  # True



from collections import Counter


class Solution:
    def findLHS(self, nums: list[int]) -> int:
        freq = Counter(nums)
        best = 0

        for x, count in freq.items():
            if x + 1 in freq:
                best = max(best, count + freq[x + 1])

        return best