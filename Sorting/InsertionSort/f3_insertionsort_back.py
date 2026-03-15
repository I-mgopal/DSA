#Insertion sort but backword
arr = [5,3,8,2,1]
n = len(arr)

for i in range(n-2,-1,-1):
    j = i+1
    key = arr[i]
    while(j<n  and arr[j] > key):
        arr[j-1] = arr[j]
        j = j+1
    arr[j] = key

for i in arr:
    print(i)
