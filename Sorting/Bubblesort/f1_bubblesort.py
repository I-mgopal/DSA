#Bubble Sort
arr = [6,2,9,3,1]
n = len(arr)
for i in range(n):
    for j in range(n-1-i):
        if(arr[j] > arr[j+1]):
            arr[j], arr[j+1] = arr[j+1], arr[j]


for i in arr:
    print(i)
