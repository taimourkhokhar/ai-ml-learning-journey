# # Input: nums1 = [1,2,2,1], nums2 = [2,2]
# # Output: [2]
# nums1=[1,2,2,1]
# nums2=[2,2]
# nums1=set(nums1)
# nums2=set(nums2)
# output=nums1.intersection(nums2)
# result=list(output)
# print(result)


# Input: nums = [3,2,3]
# Output: 3

nums=[3,2,3]
ele={}
count=0
for i in nums:
    if i in ele:
        ele[i]+=1
    else:
        ele[i]=1
print(ele)
best_key = None
max_val = 0

for key, val in ele.items():
    if val > max_val:
        max_val = val
        best_key = key

print(best_key)