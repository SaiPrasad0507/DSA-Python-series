# find the largest element in an array without using maximum()
arr=[12,45,23,67,34]

maximum=arr[0]

for i in range(1, len(arr)):
    if arr[i] > maximum:
maximum = arr[i]

print(maximum)