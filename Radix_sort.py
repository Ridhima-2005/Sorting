# WAP to sort an array using Radix Sort

# Function to do Counting Sort based on a specific digit
def counting_sort(arr, exp):
    n = len(arr)
    output = [0] * n  # Output array
    count = [0] * 10  # Count array (for digits 0-9)

    # Count occurrences of digits
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    # Update count[i] so it contains actual position of digit in output[]
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Build output array (stable sorting from right to left)
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1

    # Copy output back to original array
    for i in range(n):
        arr[i] = output[i]


# Main function for Radix Sort
def radix_sort(arr):
    # Find maximum number to know number of digits
    max_num = max(arr)

    # Apply counting sort for each digit
    exp = 1  # Exponent: 1s, 10s, 100s...
    while max_num // exp > 0:
        counting_sort(arr, exp)
        exp *= 10


# Example usage
nums = [170, 45, 75, 90, 802, 24, 2, 66]
print("Original Array:", nums)

radix_sort(nums)

print("Sorted Array:  ", nums)
