def search_insert(arr,target):
    for i in range(len(arr)):
        if arr[i]>=target:
            return i
    return len(arr)
arr=[1,3,5,6]
print(search_insert(arr,2))