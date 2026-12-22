# nums =[-100000,-100000]
# new=[]
# for i in nums:
#     if i<0:
#         nm=-1*i
#         new.append(nm)
#     else:
#         new.append(i)

# print(new)

# minimum=min(new)
# print("Minimum value in the new list is:", minimum)

# def my_generator():
#   yield 1
#   yield 2
#   yield 3

# for value in my_generator():
#   print(value)

# def count_up_to(n):
#   count = 1
#   while count <= n:
#     yield count
#     count += 1

# for num in count_up_to(5):
#   print(num)

# def large_sequence(n):
#   for i in range(n):
#     yield i

# # This doesn't create a million numbers in memory
# gen = large_sequence(1000000)
# print(next(gen))
# print(next(gen))
# print(next(gen))

# def simple_gen():
#   yield "Emil"
#   yield "Tobias"
#   yield "Linus"

# gen = simple_gen()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# class Solution:
#     def removeDuplicates(self, nums: list[int]) -> int:
#         if not nums:
#             return 0

#         k = 1

#         for i in range(1, len(nums)):
#             if nums[i] != nums[k - 1]:
#                 nums[k] = nums[i]
#                 k += 1

#         return k


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True





class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        left = 0
        max_length = 0

        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1

            char_set.add(s[right])

            max_length = max(max_length, right - left + 1)

        return max_length
