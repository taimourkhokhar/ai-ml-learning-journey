# Input: s = "abcd", t = "abcde"
# Output: "e"

s ="abcd"
t="abcde"
# s=set(s)
# t=set(t)
# res="".join(t.difference(s))
# print(res)

# ls=[]
# for i in s:
#     ls.append(i)
# for i in t:
#     if i not in ls:
#         print(i)
#     else:
#         print("")
# slen=len(s)
# tlen=len(t)
# minimum=min(slen,tlen)
# print(t[minimum:])



# Input: nums = [3,0,1]

# Output: 2

# nums=[3,0,1]
# len1=len(nums)
# for i in range(0,len1+1):
#     if i not in nums:
#         print(i)


from typing import List


def numIdenticalPairs(nums: List[int]) -> int:
    count = 0
    n = len(nums)

    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] == nums[j]:
                count += 1

    return count