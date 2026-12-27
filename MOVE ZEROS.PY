#MOVES ALL ZEROS  TO THE END WITHOUT CHANGING THE RELATIVE ORDER OF NON ZERO ELEMENT 

arr=[0,1,0,3,12]
position=0
for i in range(len(arr)):
    if arr[i] == 0:
        arr[position],arr[i]=arr[i],arr[position]
        position+=1
        
        print(arr)
        
