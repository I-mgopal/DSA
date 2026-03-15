#Insertion sort but descending order
arr = [5,3,8,2,1]
n = len(arr)

for i in range(1,n):
    j = i-1
    key = arr[i]
    while(j>=0  and arr[j] < key):
        arr[j+1] = arr[j]
        j = j-1
    arr[j+1] = key

for i in arr:
    print(i)
