def find_peak(arr):
    low=0
    high=len(arr)-1
    while low<high:
        mid=(low+high)//2
        if arr[mid]<arr[mid+1]:
            low=mid+1
        else:
            high=mid
    return low
arr=[1,3,5,8,4,2,6,5,7,6]
print(find_peak(arr))