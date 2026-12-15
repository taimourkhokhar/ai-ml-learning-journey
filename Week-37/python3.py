# Input: numbers = [2,7,11,15], target = 9
# Output: [1,2]
# Explanation: The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2. We return [1, 2
numbers = [2,3,4]
target=6
#we can simply do by two pointer approach
left=0
right=len(numbers)-1
while right>left:
    if numbers[left]+numbers[right]>target:
        right-=1
    elif numbers[left]+numbers[right]<target:
        left+=1
    else:
        print(numbers.index(numbers[left]),numbers.index(numbers[right]))
        break