# # # # # class Solution:
# # # # #     def reverseWords(self, s: str) -> str:
# # # # #         return " ".join(s.split()[::-1])


# # # # class Solution:
# # # #     def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
# # # #         """
# # # #         Do not return anything, modify nums1 in-place instead.
# # # #         """
# # # #         p1 = m - 1          # Last valid element in nums1
# # # #         p2 = n - 1          # Last element in nums2
# # # #         p = m + n - 1       # Last position in nums1

# # # #         while p2 >= 0:
# # # #             if p1 >= 0 and nums1[p1] > nums2[p2]:
# # # #                 nums1[p] = nums1[p1]
# # # #                 p1 -= 1
# # # #             else:
# # # #                 nums1[p] = nums2[p2]
# # # #                 p2 -= 1
# # # #             p -= 1



# # # class Solution:
# # #     def moveZeroes(self, nums: list[int]) -> None:
# # #         """
# # #         Do not return anything, modify nums in-place instead.
# # #         """
# # #         insert_pos = 0

# # #         for i in range(len(nums)):
# # #             if nums[i] != 0:
# # #                 if i != insert_pos:
# # #                     nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
# # #                 insert_pos += 1

# # # class Solution:
# # #     def maxArea(self, height: list[int]) -> int:
# # #         left, right = 0, len(height) - 1
# # #         max_area = 0

# # #         while left < right:
# # #             width = right - left
# # #             current_height = min(height[left], height[right])
# # #             max_area = max(max_area, width * current_height)

# # #             if height[left] < height[right]:
# # #                 left += 1
# # #             else:
# # #                 right -= 1

# # #         return max_area


# # class Solution:
# #     def threeSum(self, nums: list[int]) -> list[list[int]]:
# #         nums.sort()
# #         res: list[list[int]] = []
# #         n = len(nums)

# #         for i in range(n - 2):
# #             if nums[i] > 0:
# #                 break
# #             if i > 0 and nums[i] == nums[i - 1]:
# #                 continue

# #             left, right = i + 1, n - 1
# #             while left < right:
# #                 total = nums[i] + nums[left] + nums[right]
# #                 if total == 0:
# #                     res.append([nums[i], nums[left], nums[right]])
# #                     left += 1
# #                     right -= 1
# #                     while left < right and nums[left] == nums[left - 1]:
# #                         left += 1
# #                     while left < right and nums[right] == nums[right + 1]:
# #                         right -= 1
# #                 elif total < 0:
# #                     left += 1
# #                 else:
# #                     right -= 1

# #         return res


# class Solution:
#     def sortColors(self, nums: list[int]) -> None:
#         """
#         Do not return anything, modify nums in-place instead.
#         """
#         low, mid, high = 0, 0, len(nums) - 1

#         while mid <= high:
#             if nums[mid] == 0:
#                 nums[low], nums[mid] = nums[mid], nums[low]
#                 low += 1
#                 mid += 1
#             elif nums[mid] == 1:
#                 mid += 1
#             else:  # nums[mid] == 2
#                 nums[mid], nums[high] = nums[high], nums[mid]
#                 high -= 1


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(text: str) -> list[str]:
            stack: list[str] = []
            for ch in text:
                if ch == "#":
                    if stack:
                        stack.pop()
                else:
                    stack.append(ch)
            return stack

        return build(s) == build(t)