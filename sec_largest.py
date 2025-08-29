import random
arr=[random.randint(1,10) for i in range(10)]
max=arr[0]
sec=float("-inf")
for i in range(len(arr)):
    if max<arr[i]:
        max=arr[i]
    elif sec<arr[i] and arr[i]!=max:
        sec=arr[i]
print(arr)        
print(max)
print(sec)                        

