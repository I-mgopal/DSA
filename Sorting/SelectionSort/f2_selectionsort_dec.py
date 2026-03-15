# Selection sort des
arr = [6,2,9,3,1]
n = len(arr)
for i in range(0,n-1):
    max_index = i
    for j in range(i+1,n):
        if(arr[j] > arr[max_index]):
            max_index = j
    arr[i],arr[max_index] = arr[max_index], arr[i]


for i in arr:
    print(i)