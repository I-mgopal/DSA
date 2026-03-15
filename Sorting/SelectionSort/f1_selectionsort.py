# Selection sort 
arr = [6,2,9,3,1]
n = len(arr)
for i in range(0,n-1):
    min_index = i
    for j in range(i+1,n):
        if(arr[j] < arr[min_index]):
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]


for i in arr:
    print(i)