def merge(arr, left, right):
    i=j=k=0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] =  left[i]
            i+=1
           
        else:
            arr[k] =  right[j]
            j+=1
        k+=1

    while i < len(left):
        arr[k] = left[i]
        i+=1
        k+=1

    while j < len(right):
        arr[k] = right[j]
        j+=1
        k+=1


def merge_sort(arr1):
    if len(arr1) <= 1:
        return arr1
    mid = len(arr1)//2
    left = merge_sort(arr1[:mid])
    right = merge_sort(arr1[mid:])
    merge(arr1, left, right)
    return arr1



arr1=[1,9,6,7,8,2,3]
print(merge_sort(arr1))