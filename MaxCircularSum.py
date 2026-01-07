#Write a program to find the maximum contiguous circular sum.
def kadane_algorithm(arr):
    max_current = max_global = arr[0]
    
    for i in range(1, len(arr)):
        max_current = max(arr[i], max_current + arr[i])
        
        if max_current > max_global:
            max_global = max_current
            
    return max_global
def max_circular_sum(arr):
    max_kadane = kadane_algorithm(arr)
    
    total_sum = sum(arr)
    for i in range(len(arr)):
        arr[i] = -arr[i]
        
    max_inverse_kadane = kadane_algorithm(arr)
    
    max_circular = total_sum + max_inverse_kadane
    
    if max_circular == 0:
        return max_kadane
    return max(max_kadane, max_circular)
print("Enter the array elements separated by spaces:")
input_array = list(map(int, input().split()))
result = max_circular_sum(input_array)
print("Maximum circular subarray sum is:", result)
