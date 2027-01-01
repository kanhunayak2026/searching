def find_min(arr):
    low=0
    high=len(arr)-1
    while low<high:
        mid=(low+high)//2
        if arr[mid]>arr[high]:
            low=mid+1
        else:
            high=mid
    return arr[low]
arr=[50,60,70,10,20,30,40]
print(find_min(arr))