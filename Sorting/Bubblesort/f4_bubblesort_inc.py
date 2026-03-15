#Bubble sort inc order but taking the smallest number to the first
arr = [6,2,9,3,1]
n = len(arr)
count = 0
for i in range(n-1,0,-1):
    for j in range(n-1,n-1-i,-1):
        if(arr[j] < arr[j-1]):
            arr[j], arr[j-1] = arr[j-1], arr[j]


for i in arr:
    print(i)