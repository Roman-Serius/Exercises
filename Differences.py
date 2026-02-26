

def find_differences(arr):
    out = []
    a,b = 0,0
    arr.append(0)
    for num in range(len(arr)-1):
        a,b=arr[num],arr[num+1]
        out.append(b-a)
    out[-1]=0
    print(out)
    return out

list=[1,2,4,14]
find_differences(list)
    