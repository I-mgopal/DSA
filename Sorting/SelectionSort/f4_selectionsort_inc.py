# Selection sort inc but moving the large to right
arr = [6,2,9,3,1]
n = len(arr)
for i in range(n-1,0,-1):
    max_index = i
    for j in range(0,i):
        if(arr[j] > arr[max_index]):
            max_index = j
    arr[i],arr[max_index] = arr[max_index], arr[i]


for i in arr:
    print(i)