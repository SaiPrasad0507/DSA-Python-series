#find the minimum element in an array

arr=[12,45,23,67,34]

minimum=arr[0]
for i in range(1, len(arr)):
    if arr[i] < minimum:
        minimum = arr[i]
print(minimum)