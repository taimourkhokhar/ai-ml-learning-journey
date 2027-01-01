# class Solution:
#     def isSubsequence(self, s: str, t: str) -> bool:
#         i = j = 0
#         len_s, len_t = len(s), len(t)

#         while i < len_s and j < len_t:
#             if s[i] == t[j]:
#                 i += 1
#             j += 1

#         return i == len_s
def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False



    class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []