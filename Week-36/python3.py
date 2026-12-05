# # # Input: nums1 = [1,2,2,1], nums2 = [2,2]
# # # Output: [2]
# # nums1=[1,2,2,1]
# # nums2=[2,2]
# # nums1=set(nums1)
# # nums2=set(nums2)
# # output=nums1.intersection(nums2)
# # result=list(output)
# # print(result)


# # Input: nums = [3,2,3]
# # Output: 3

# nums=[3,2,3]
# ele={}
# count=0
# for i in nums:
#     if i in ele:
#         ele[i]+=1
#     else:
#         ele[i]=1
# print(ele)
# best_key = None
# max_val = 0

# for key, val in ele.items():
#     if val > max_val:
#         max_val = val
#         best_key = key

# print(best_key)

#  n=19
#  ans=n//10
#  ans1=n%10
#  item=[]
#  item.append(ans)
#  item.append(ans1)
#  print(item)
#  left=0
#  sum_num=0
#  for i in item:
#   item[left]=i*i
#   left+=1
#  print(item)
  

# class Solution:

#   def isHappy(self, n: int) -> bool:
#     seen = set()

#     while n != 1 and n not in seen:
#       seen.add(n)

#       item = []
#       temp = n
#       while temp > 0:
#         digit = temp % 10
#         item.append(digit * digit)
#         temp = temp // 10

#       sum_num = 0
#       for sq in item:
#         sum_num += sq

#       n = sum_num

#     return n == 1