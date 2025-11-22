# WAP to sort an array in ascending oreder using Quick Sort :- 
# (This makes in-place changes and hence do not return anything)

nums = [4,1,7,6,3,2,8]
#high = n-1

def partition (nums,low,high):
    pivot = nums[low]
    i = low
    j = high
    while i<j:
        while nums[i] <= pivot and i < high:
            i+=1
        while nums[j] > pivot and j > low:
            j-=1
        if i<j:
            nums[i],nums[j] = nums[j],nums[i]
    nums[low],nums[j] = nums[j],nums[low]
    return j

def quick_sort(nums,low,high):
    if low < high:
        part_idx = partition(nums,low,high)
        quick_sort(nums,low,part_idx-1)
        quick_sort(nums,part_idx+1,high)

n = len(nums)
quick_sort(nums,0,n-1)

print("Sorted array is: ",nums)