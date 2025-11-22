# WAP to sort a list in ascending order using Selection Sort

'''
Without function

nums = [5,7,8,4,1,6,9,2]
n = len(nums)
l = n-1
for i in range(0,l):
    min_index = i
    for j in range(i+1,n):
        if nums[min_index]>nums[j]:
            min_index = j
    nums[i], nums[min_index] = nums[min_index], nums[i]      # swapping the elements
print("Sorted list is: ",nums)

'''

# With function

def selection_sort(nums):
    n = len(nums)
    for i in range(0,n):
        min_index = i
        for j in range(i+1,n):
            if nums[min_index]>nums[j]:
                min_index = j
        nums[i], nums[min_index] = nums[min_index], nums[i]      # swapping the elements
    print("Sorted list is: ",nums)
    
selection_sort([5,7,8,4,1,6,9,2])