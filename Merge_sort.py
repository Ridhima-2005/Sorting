# WAP to sort an array in ascending oreder using Merge Sort :-

def merge_sort(array):
    if len(array)<=1:
        return array
    mid = len(array) // 2
    left_arr = array[:mid]
    right_arr = array[mid:]
    left = merge_sort(left_arr)
    right = merge_sort(right_arr)
    return merge_arrays(left,right)


def merge_arrays(left,right):
    result = []
    i,j = 0,0
    n,m = len(left),len(right)
    while i<n and j<m:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i<n:
        while i<n:
            result.append(left[i])
            i+=1
    if j<m:
        while j<m:
            result.append(right[j])
            j+=1
    return result

array = [3,1,2,4,1,5,2,6,4]
x = merge_sort(array)
print("Sorted Array is: ",x)