arr = [5,3,8,2,1]
n = len(arr)

for i in range(1,n):
    j = i-1
    key = arr[i]
    while(j>=0  and arr[j] > key):
        arr[j+1] = arr[j]
        j = j-1
    arr[j+1] = key

for i in arr:
    print(i)


#Another way
arr1 = [1,9,6,7,8,2]
n = len(arr1)

for i in range(1, n):
    for j in range(i, 0, -1):
        if arr1[j-1] > arr1[j]:
            arr1[j-1], arr1[j] = arr1[j], arr1[j-1]

print(arr1)
