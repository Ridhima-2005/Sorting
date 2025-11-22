# WAP to sort a list in descending order

# With Function

def selection_sort(nums):
    n = len(nums)
    for i in range(0,n):
        max_index = i
        for j in range(i+1,n):
            if nums[max_index]<nums[j]:
                max_index = j
        nums[i], nums[max_index] = nums[max_index], nums[i]      # swapping the elements
    print("Sorted list is: ",nums)
    
selection_sort([5,7,8,4,1,6,9,2])