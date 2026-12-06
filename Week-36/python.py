# # Input: prices = [7,1,5,3,6,4]
# # Output: 5

# prices=[1,4,2]


# left=0
# right=len(prices)-1
# max_price=0
# while right>left:
#     diff=prices[right]-prices[left]
#     if diff>max_price:
#         max_price=diff
#     left+=1
#     right-=1
# print(max_price)
# class Solution:
#     def maxSubArray(self, nums: list[int]) -> int:
#         current_sum = max_sum = nums[0]
        
#         for num in nums[1:]:
#             # Either extend the existing subarray or start fresh at the current element
#             current_sum = max(num, current_sum + num)
#             max_sum = max(max_sum, current_sum)
            
#         return max_sum


# Input: pattern = "abba", s = "dog cat cat dog"


# pattern="abba"
# s="dog cat cat fish"
# dic={}
# rs=len(pattern)/2
# pt=int(rs)
# for i,j in zip(pattern[:pt],s.split()[:pt]):
#     dic[i]=j


# # for key,val in dic.items():
# #     if val==dic[-1:2]:
# #         print("Yes")
# #     else:
# #         print("false")



# pattern="aba"

# s="cat cat cat dog"

# set1=set(pattern)
# set2=set(s.split())
# print(set1)
# print(set2)
# if len(set1)!=len(set2):
#     print("false")
# else:
#     print("true")


def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(pattern) != len(words):
            return False

        char_to_word = {}
        word_to_char = {}

        for ch, word in zip(pattern, words):#aba, cat cat cat dog
            if ch in char_to_word and char_to_word[ch] != word: # firsc check a in char its false then 
                return False
            if word in word_to_char and word_to_char[word] != ch:
                return False

            char_to_word[ch] = word
            word_to_char[word] = ch

        return True

