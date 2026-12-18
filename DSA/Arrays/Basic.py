# 1. Array Leaders


def array_leaders(arr):
    maxi = 0
    n = len(arr)
    result = []
    for i in range(n-1, -1, -1):
        if arr[i] > maxi:
            result.append(arr[i])
            maxi = arr[i]
    return result[::-1]


arr = [16, 17, 4, 3, 5, 2]
print("Array Leaders: ", array_leaders(arr))


# 2. Duplicates in Limited Range Array

def find_duplicates(arr):
    # code here
    result = []
    seen = set()
    for item in arr:
        if item in seen:
            result.append(item)
        seen.add(item)

    return result

arr = [2, 3, 1, 2, 3]
print("Duplicates in limited range array ", find_duplicates(arr))

# 3. Move All Zeroes to End


def push_zeros_to_end(arr):
    n = len(arr)
    position = 0
    for i in range(0,n):
        if arr[i] != 0:
            arr[position] = arr[i]
            position += 1
    while position < n:
        arr[position] = 0
        position += 1

    return arr

arr = [1, 2, 0, 4, 3, 0, 5, 0]
print(f"Final array after pushing zeros to end: {push_zeros_to_end(arr)}")


# 4. Reverse Array

def reverse_array(arr):
    # code here
    n = len(arr)
    left = 0
    right = n - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr

arr = [1, 4, 3, 2, 6, 5]
print(f"Reversed Array {reverse_array(arr)}")

# Another solution using recursion


def reverse_array_recursion(arr, l, r):
    if l >= r:
        return
    arr[l], arr[r] = arr[r], arr[l]
    reverse_array_recursion(arr, l+1, r-1)

arr = [1, 4, 3, 2, 6, 5]
l = 0
r = len(arr)-1
reverse_array_recursion(arr, l, r)
print(f"Reversed Array {arr}")


# 5. Alternate Positive Negetive

def rearrange(arr):
    positive_array = []
    negetive_array = []
    for item in arr:
        if item < 0:
            negetive_array.append(item)
        else:
            positive_array.append(item)
    n = len(negetive_array)
    m = len(positive_array)
    i = 0
    for i in range(0,m-1):
        arr[2 * i] = positive_array[i]
        arr[(2 * i) + 1] = negetive_array[i]

    return arr

arr = [9, 4, -2, -1, 5, 0, -5, -3, 2]
result = rearrange(arr)
print(result)
