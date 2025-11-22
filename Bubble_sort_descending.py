# WAP to sort a list in descending order using Bubble Sort

# Without checking whether loop is already sorted or not


nums = [5,1,6,8,9,2,4]
n = len(nums)
for i in range(n):
    for j in range(0,n-i-1):
        if nums[j]<nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]
print("Sorted list in descending order is: ",nums)