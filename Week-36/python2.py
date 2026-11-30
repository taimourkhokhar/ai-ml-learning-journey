# from typing import List


# class Solution:
#   def containsDuplicate(self, nums: List[int]) -> bool:
#     seen = set()
#     for x in nums:
#       if x in seen:
#         return True
#       seen.add(x)
#     return False


class Solution:
  def containsDuplicate(self, nums: List[int]) -> bool:
    numer=[]
    for i in nums:
        if i not in numer:
            numer.append(i)
    if len(nums)!=len(numer):
        return True
    else:
        return False