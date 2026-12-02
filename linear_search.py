def linear(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            print("found at index",i)
            break
    else:
        print("not found")
arr=[1,2,3,4,5,7,0]
tar=0
linear(arr,tar)
