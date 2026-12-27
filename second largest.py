# find the second largest distinct element without sorting array 

arr=[10,25,40,35,40,15]

largest = float('-inf')
second = float('-inf')

for num in arr:
    if num>largest:
        second=largest
        largest=num
    elif num > second and num != largest :
        second== float('-inf')
        print("no second largest element")
    else:
        print(second)
        
        