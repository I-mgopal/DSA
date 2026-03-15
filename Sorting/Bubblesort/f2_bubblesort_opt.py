#Bubble Sort optimal
arr = [6,2,9,3,1]
arr = [1,2,3,4,5]
n = len(arr)

swap = False
for i in range(n):
    for j in range(n-1-i):
        if(arr[j] > arr[j+1]):
            swap = True
            arr[j], arr[j+1] = arr[j+1], arr[j]
    if(swap == False):
        break


for i in arr:
    print(i)
