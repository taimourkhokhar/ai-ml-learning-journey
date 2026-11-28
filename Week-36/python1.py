# class Solution:
#     def maxSubArray(self, nums: list[int]) -> int:
#         current_sum = max_sum = nums[0]
        
#         for num in nums[1:]:
#             # Either extend the existing subarray or start fresh at the current element
#             current_sum = max(num, current_sum + num)
#             max_sum = max(max_sum, current_sum)
            
#         return max_sum


# nums = [-2,1,-3,4,-1,2,1,-5,4]
# print(nums[1:])


# nums=[1,2,3,4]
# right=1
# # print(right)
# # print(sum(nums[:2]))
# while right<len(nums):
               
#          nums[right]=      sum(nums[0:right+1])
    
#          right+=1

# print(nums)


# nums = [1, 2, 3, 4]
# right = 1

# while right < len(nums):
#   nums[right] = sum(nums[0 : right + 1])
#   right += 1

# print(nums)  # [1, 3, 6, 10]

nums = [1, 2, 3, 4]

for right in range(1, len(nums)):
  nums[right] += nums[right - 1]

print(nums)  # [1, 3, 6, 10]