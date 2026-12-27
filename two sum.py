#given an array and a target find the the indices of two element whose sum equals the target 

arr=[2,7,11,15]
target=9
for i in range (len(arr)):
    for j in range(i+1, len(arr)):
        if arr[i]+arr[j]==target:
            print([i,j])
            break 