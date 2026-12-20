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

# Optimal solution using extra space

arr = [9, 4, -2, -1, 5, 0, -5, -3, 2]

n = len(arr)
result = [0] * n
pos_index = 0
neg_index = 1

for i in range(0, n):
    if arr[i] >= 0:
        result[pos_index] = arr[i]
        pos_index += 2
    else:
        result[neg_index] = arr[i]
        neg_index += 2

print(result)




# 6. Minimum distance in array


def min_dist(arr, x, y):
    n = len(arr)
    ans = n
    xi = -1
    yi = -1

    for i in range(0,n):
        if arr[i] == x:
            xi = i
            if yi != -1:
                ans = min(ans, abs(yi - xi))

        elif arr[i] == y:
            yi = i
            if xi != -1:
                ans = min(ans, abs(yi - xi))
    return ans


arr = [1, 2, 3, 2]
x = 1
y = 2

result = min_dist(arr,x,y)
print(result)

# Optimal Solution:

def min_distance(arr, x, y):
    prev_index = -1
    min_distance = float('inf')

    for i, val in enumerate(arr):
        if val == x or val == y:
            if prev_index != -1 and arr[prev_index] != val:
                min_distance = min(min_distance, i - prev_index)

            prev_index = i

    return -1 if min_distance == float('inf') else min_distance


arr = [1, 2, 3, 2]
x = 2
y = 1

result = min_distance(arr,x,y)
print(result)


# 7.  Third Largest

def thirdlargest( arr):
    # code here
    if len(arr) < 3:
        return -1
    largest = 0
    second_largest = float("-inf")
    third_largest = float("-inf")

    for item in arr:
        if item > largest:
            third_largest = second_largest
            second_largest = largest
            largest = item
        elif second_largest < item <= largest:
            third_largest = second_largest
            second_largest = item
        elif third_largest < item <= second_largest:
            third_largest = item

    return third_largest

arr = [2, 4, 1, 3, 5]
result = thirdlargest(arr)
print(result)


# 8. Segregate 0s and 1s
# Solution: Dutch national flag algorithm

def segregate0and1(arr):
    # code here
    low = 0
    mid = 0
    high = len(arr) - 1
    i = 0
    while low < high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            arr[high], arr[mid] = arr[mid], arr[high]
            high -= 1
        else:
            pass
    return arr

arr = [0, 1, 0, 1, 0, 0, 1, 1, 1, 0]

result = segregate0and1(arr)
print(result)


# 9. First and Second Smallests

def minAnd2ndMin(arr):
    # code here
    smallest = float("inf")
    second_smallest = float("inf")

    for item in arr:
        if item < smallest:
            second_smallest = smallest
            smallest = item
        elif item > smallest and item < second_smallest:
            second_smallest = item

    if smallest == float("inf") or second_smallest == float("inf"):
        return [-1]

    return [smallest, second_smallest]

arr = [2, 4, 3, 5, 6]
result = minAnd2ndMin(arr)
print(result)

# 10. Convert To Zig-Zag

def zigZag( arr: list[int]) -> None:
    """ code here """
    i = 0
    n = len(arr) - 1

    while i < n:
        if i % 2 == 0 and arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]

        elif i % 2 == 1 and arr[i] < arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
        i += 1
    return arr
arr = [4, 3, 7, 8, 6, 2, 1]
result = zigZag(arr)
print("Convert array to Zig Zag fashion: ", result)

# Another solution

def zigzag(arr):
    n = len(arr)
    i = 1

    while i < n:
        if arr[i] < arr[i-1]:
            arr[i], arr[i - 1] = arr[i - 1], arr[i]
        if arr[i] < arr[i+1]:
            arr[i], arr[i+1] = arr[i+1], arr[i]
        i += 2

    return arr

arr = [4, 3, 7, 8, 6, 2, 1]
result = zigZag(arr)
print("Convert array to Zig Zag fashion: ", result)



