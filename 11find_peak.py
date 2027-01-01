def find_peek(arr):
    n=len(arr)
    for i in range(n):
        if(i==0 or arr[i]>arr[i-1]) and (i==n-1 or arr[i]>arr[i+1]):
            return i
    return -1
arr = [10, 3, 55, 8, 4, 2]
print(find_peek(arr))