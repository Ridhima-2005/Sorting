# WAP to sort a list in ascending order using Bubble Sort

# Without checking whether loop is already sorted or not


nums = [5,1,6,8,9,2,4]
n = len(nums)
for i in range(n):
    for j in range(0,n-i-1):
        if nums[j]>nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]
print("Sorted list in ascending order is: ",nums)


# With checking if list is sorted or not

"""

nums = [1,2,4,5,9,10,12,14]
n = len(nums)
for i in range(n-2,-1,-1):
    is_swap = False
    for j in range(0,i+1):
        if nums[j]>nums[j+1]:
            nums[j],nums[j+1]=nums[j+1],nums[j]
            is_swap = True
    if is_swap == False:
        print("List is already sorted: ",nums)
        break
else:
    print("Sorted list in ascending order is: ",nums)

"""