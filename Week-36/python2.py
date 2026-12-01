# from typing import List


# class Solution:
#   def containsDuplicate(self, nums: List[int]) -> bool:
#     seen = set()
#     for x in nums:
#       if x in seen:
#         return True
#       seen.add(x)
#     return False


# class Solution:
#   def containsDuplicate(self, nums: List[int]) -> bool:
#     numer=[]
#     for i in nums:
#         if i not in numer:
#             numer.append(i)
#     if len(nums)!=len(numer):
#         return True
#     else:
#         return False


# Input: nums = [2,7,11,15], target = 9

# Output: [0,1]

# nums=[2,7,11,15]
# left=0
# target=9
# right=len(nums)-1
# while right>left:
#     if nums[left]+nums[right]>target:
#         right-=1
#     elif nums[left]+nums[right]<target:
#         left+=1
#     else:
#         print(left,right)
#         break


# class Solution:
#     def twoSum(self, nums: list[int], target: int) -> list[int]:
#         pairs = sorted((num, i) for i, num in enumerate(nums))
#         left, right = 0, len(pairs) - 1

#         while left < right:
#             curr_sum = pairs[left][0] + pairs[right][0]
#             if curr_sum > target:
#                 right -= 1
#             elif curr_sum < target:
#                 left += 1
#             else:
#                 return [pairs[left][1], pairs[right][1]]

#         return []