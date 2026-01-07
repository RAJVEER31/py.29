def kadane_algorithm(arr):
    max_current = max_global = arr[0]
    
    for i in range(1, len(arr)):
        max_current = max(arr[i], max_current + arr[i])
        
        if max_current > max_global:
            max_global = max_current
            
    return max_global

print("Enter the array elements separated by spaces:")
input_array = list(map(int, input().split()))
result = kadane_algorithm(input_array)
print("Maximum subarray sum is:", result)